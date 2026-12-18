"""
@ Valorisation Recherche HSCM, Societe en Commandite – 2026
See the file LICENCE for full license details.

    write_flat_hdf5 writes one HDF5 file per recording, each channel a 1-D dataset at the root, with the
    dtype, chunks and compression of the profile.

    Not written yet (Phase 1d).
"""


def write_flat_hdf5(path, channels, attrs, profile):
    """ Writes the channels of one recording (Phase 1d). """
    raise NotImplementedError("write_flat_hdf5 is not written yet (Phase 1d).")
