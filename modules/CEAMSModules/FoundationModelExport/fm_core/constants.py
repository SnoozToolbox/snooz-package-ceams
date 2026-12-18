"""
@ Valorisation Recherche HSCM, Societe en Commandite – 2026
See the file LICENCE for full license details.

    Values shared by every target model: statuses, reason codes, the names of the methods a profile can
    choose and the default thresholds of the channel checks.

    No value of a particular model belongs here; those are in its profile (targets/).
"""

# Status of a recording at the end of the export
STATUS_EXPORTED = "exported"
STATUS_EXPORTED_WITH_WARNINGS = "exported_with_warnings"
STATUS_EXCLUDED = "excluded"
FILE_STATUSES = (STATUS_EXPORTED, STATUS_EXPORTED_WITH_WARNINGS, STATUS_EXCLUDED)

# Status of a channel after the checks
CHANNEL_USABLE = "usable"
CHANNEL_WARNING = "warning"
CHANNEL_EXCLUDED = "excluded"
CHANNEL_STATUSES = (CHANNEL_USABLE, CHANNEL_WARNING, CHANNEL_EXCLUDED)

# What to do with a recording when a modality has no usable channel
MISSING_SKIP = "skip"   # the recording is not exported
MISSING_PAD = "pad"     # a flagged placeholder channel is written for the modality
MISSING_POLICIES = (MISSING_SKIP, MISSING_PAD)

# Resampling methods a profile can name
#   butterworth_linear: zero-phase Butterworth low-pass of order 4 at the new Nyquist frequency, only when
#   the rate goes down, then linear interpolation onto the new time points
RESAMPLE_BUTTERWORTH_LINEAR = "butterworth_linear"
RESAMPLING_METHODS = (RESAMPLE_BUTTERWORTH_LINEAR,)

# Normalizations a profile can name
#   zscore_recording: each channel minus its mean, divided by its standard deviation, both over the whole
#   recording (only minus the mean when the standard deviation is 0)
NORMALIZE_ZSCORE_RECORDING = "zscore_recording"
NORMALIZATIONS = (NORMALIZE_ZSCORE_RECORDING,)

# Reason codes of the reports and the exclusion log, with the sentence that explains each one.
# One more code per modality of the target, MISSING_MODALITY_<modality>, comes from reason_codes(profile).
REASON_CODES = {
    "UNREADABLE_FILE": "The recording could not be read.",
    "TOO_SHORT": "The recording is shorter than one window of the model once its channels are aligned.",
    "DISCONTINUOUS": "The recording has a gap longer than the fill limit.",
    "VALIDATION_FAILED": "The written file did not pass the loading rules of the model and was deleted.",
    "EXISTS": "The output file already exists and was kept.",
    "FLATLINE": "The channel is flat for part of the recording.",
    "CLIPPING": "Many samples of the channel are at its lowest or highest value.",
    "NAN_RUN": "The channel has missing values over a run longer than the gap limit.",
    "INCONSISTENT_FS": "The sample rate of the channel does not agree with its header.",
    "ARTIFACT_HIGH": "A large part of the channel is marked as artifact.",
    "UNIT_SUSPECT": "The unit or the amplitude of the channel is unusual for its kind of signal.",
    "INVERTED_RANGE": "The physical minimum of the channel header is above its physical maximum.",
    "DUPLICATE_LABEL": "Two channels of the recording have the same label.",
    "NONINTEGER_FS": "The sample rate of the channel is not a whole number.",
    "FALLBACK_USED": "A fallback channel was used for a modality.",
    "PLACEHOLDER_WRITTEN": "A placeholder channel was written for a missing modality.",
    "NOT_MAPPED": "The channel is not in the channel dictionary and was not exported.",
}
MISSING_MODALITY_PREFIX = "MISSING_MODALITY_"


def missing_modality_code(modality):
    """ Reason code of a modality without any usable channel, ex: MISSING_MODALITY_EMG. """
    return MISSING_MODALITY_PREFIX + modality


def reason_codes(profile):
    """ Every reason code for a target model: the shared codes and one missing-modality code per modality.

    Parameters
    ----------
        profile: TargetProfile

    Returns
    -------
        dict {code: sentence}
    """
    codes = dict(REASON_CODES)
    for modality in profile.modalities:
        codes[missing_modality_code(modality)] = f"No usable channel for the modality {modality}."
    return codes


# Default thresholds of the channel checks, used when the options give none.
QC_DEFAULTS = {
    # Flat parts: windows whose standard deviation is under relative_sd x the median of the channel
    "flatline": {"window_s": 30.0, "relative_sd": 0.01, "warn_above": 0.05, "exclude_above": 0.5},
    # Share of the samples at the lowest or highest value of the channel
    "clipping": {"warn_above": 0.01, "exclude_above": 0.2},
    # Longest run of missing values (NaN, Inf) filled by interpolation, in seconds
    "nan_gap_limit_s": 1.0,
    # Longest gap of a discontinuous recording filled by interpolation, in seconds
    "discontinuity_fill_limit_s": 30.0,
    # A warning when the alignment of the channels cuts more than this, in seconds
    "trim_warning_s": 300.0,
}
