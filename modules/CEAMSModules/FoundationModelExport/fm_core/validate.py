"""
@ Valorisation Recherche HSCM, Societe en Commandite – 2026
See the file LICENCE for full license details.

    validate_flat_hdf5 reopens a written HDF5 file and checks what every flat HDF5 target needs: 1-D
    datasets of the same length, the dtype of the profile, no NaN or Inf, each channel normalized.
    The rules of one model (which names it reads, how it counts windows) are in its profile.

    Not written yet (Phase 1d).
"""


def validate_flat_hdf5(path, profile):
    """ Checks a written file (Phase 1d). """
    raise NotImplementedError("validate_flat_hdf5 is not written yet (Phase 1d).")
