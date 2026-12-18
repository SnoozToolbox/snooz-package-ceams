"""
@ Valorisation Recherche HSCM, Societe en Commandite – 2026
See the file LICENCE for full license details.

    The target models the export can write for, by name.

    To add a model, write its profile in a new file of this folder and add it to _ALL.
"""
from .base import ProfileError, TargetProfile
from .sleepfm1 import SLEEPFM1

_ALL = (SLEEPFM1,)
PROFILES = {profile.name: profile for profile in _ALL}


class UnknownTargetError(ValueError):
    """ A target model name without a profile. """


def get_profile(name):
    """ The profile of a target model.

    Parameters
    ----------
        name: str
            Name of the target model, ex: the target_model input of the module.

    Returns
    -------
        TargetProfile

    Raises
    ------
        UnknownTargetError
            If no profile has this name.
    """
    try:
        return PROFILES[name]
    except (KeyError, TypeError):
        known = ", ".join(sorted(PROFILES))
        raise UnknownTargetError(f"Unknown target model {name!r}. The known target models are {known}.") from None


__all__ = ["PROFILES", "ProfileError", "TargetProfile", "UnknownTargetError", "get_profile"]
