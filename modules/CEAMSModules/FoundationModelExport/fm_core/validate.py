"""
@ Valorisation Recherche HSCM, Societe en Commandite – 2026
See the file LICENCE for full license details.

    validate_flat_hdf5 reopens a written HDF5 file and checks what every flat HDF5 target needs: 1-D
    datasets at the root, of the same length, with the dtype of the profile, no NaN or Inf, each channel
    standardized. The rules of one model (which names it reads, how it counts windows) are in its profile.
"""
import h5py
import numpy as np

# A standardized channel read back from float16: mean 0 and standard deviation 1 within this tolerance,
# or a channel of one value (standard deviation 0, minus its mean).
_TOLERANCE = 0.01


class ValidationError(ValueError):
    """ A written file that does not follow the rules of the target. """


def validate_flat_hdf5(path, profile):
    """ Checks a written file.

    Parameters
    ----------
        path: str
        profile: TargetProfile

    Returns
    -------
        names: list of str
            The datasets of the file, in the order the file gives them.
        n_samples: int
            The length of every dataset.

    Raises
    ------
        ValidationError
            If the file does not follow the rules.
        OSError
            If the file cannot be opened.
    """
    expected = np.dtype(profile.dtype)
    lengths = {}
    with h5py.File(path, "r") as file:
        names = list(file.keys())
        if not names:
            raise ValidationError("The file has no dataset.")
        for name in names:
            item = file[name]
            if not isinstance(item, h5py.Dataset):
                raise ValidationError(f"{name} is a group, not a dataset at the root.")
            if item.ndim != 1:
                raise ValidationError(f"The dataset {name} is not 1-D.")
            if item.dtype != expected:
                raise ValidationError(f"The dataset {name} is {item.dtype}, not {expected}.")
            lengths[name] = item.shape[0]
            values = item[()].astype(np.float64)
            if not np.all(np.isfinite(values)):
                raise ValidationError(f"The dataset {name} has missing or infinite values.")
            mean, sd = float(values.mean()), float(values.std())
            if abs(mean) > _TOLERANCE or (sd > _TOLERANCE and abs(sd - 1) > _TOLERANCE):
                raise ValidationError(f"The dataset {name} is not standardized (mean {mean:.3f}, "
                                      f"standard deviation {sd:.3f}).")
    if len(set(lengths.values())) != 1:
        details = ", ".join(f"{name} {length}" for name, length in lengths.items())
        raise ValidationError(f"The datasets do not have the same length ({details}).")
    return names, next(iter(lengths.values()))
