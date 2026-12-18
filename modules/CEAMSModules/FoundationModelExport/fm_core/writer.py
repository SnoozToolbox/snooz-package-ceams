"""
@ Valorisation Recherche HSCM, Societe en Commandite – 2026
See the file LICENCE for full license details.

    write_flat_hdf5 writes one HDF5 file per recording, each channel a 1-D dataset at the root, with the
    dtype, chunks and compression of the profile.

    The file is first written under a temporary name (constants.PARTIAL_SUFFIX) and renamed at the end, so a
    file cut by a crash or a full disk never has the name of an output file.
"""
import os

import h5py
import numpy as np

from .constants import PARTIAL_SUFFIX


class WriteError(ValueError):
    """ Channels that cannot be written as a flat file. """


def write_flat_hdf5(path, channels, attrs, profile):
    """ Writes the channels of one recording.

    Parameters
    ----------
        path: str
            The output file. A file with this name is replaced.
        channels: list of (name, values, dataset_attrs)
            name: str, the name of the dataset (no "/", each name once).
            values: 1-D numpy array of floats, the same length for every channel. The values are converted to
            the dtype of the profile by h5py, as the converter of the model does.
            dataset_attrs: dict, attributes of the dataset (provenance, never read by the model).
        attrs: dict
            Attributes of the file (provenance, never read by the model).
        profile: TargetProfile

    Raises
    ------
        WriteError
            If the channels cannot be written as a flat file.
        OSError
            If the file cannot be written.
    """
    if not channels:
        raise WriteError("There is no channel to write.")
    names = [name for name, _, _ in channels]
    bad = [name for name in names if not isinstance(name, str) or name in ("", ".") or "/" in name]
    if bad:
        raise WriteError(f"These names cannot be dataset names: {', '.join(map(repr, bad))}.")
    repeated = sorted({name for name in names if names.count(name) > 1})
    if repeated:
        raise WriteError(f"These names are given twice: {', '.join(repeated)}.")
    lengths = set()
    for name, values, _ in channels:
        if np.ndim(values) != 1:
            raise WriteError(f"The values of {name} are not 1-D.")
        lengths.add(len(values))
    if len(lengths) != 1:
        raise WriteError(f"The channels do not have the same length ({', '.join(map(str, sorted(lengths)))} samples).")
    length = lengths.pop()
    chunks = None
    if profile.chunks is not None:
        chunks = tuple(min(size, length) for size in profile.chunks)

    partial = path + PARTIAL_SUFFIX
    try:
        with h5py.File(partial, "w") as file:
            for key, value in attrs.items():
                file.attrs[key] = value
            for name, values, dataset_attrs in channels:
                dataset = file.create_dataset(name, data=values, dtype=profile.dtype, chunks=chunks,
                                              compression=profile.compression)
                for key, value in dataset_attrs.items():
                    dataset.attrs[key] = value
        os.replace(partial, path)
    finally:
        if os.path.exists(partial):
            os.remove(partial)
