"""
@ Valorisation Recherche HSCM, Societe en Commandite – 2026
See the file LICENCE for full license details.

    Values shared by every target model: statuses, reason codes, the names of the methods a profile can
    choose and the names of the files of the export.

    No value of a particular model belongs here; those are in its profile (targets/).
"""

# Status of a recording at the end of the export
STATUS_EXPORTED = "exported"
STATUS_EXPORTED_WITH_WARNINGS = "exported_with_warnings"
STATUS_EXCLUDED = "excluded"
FILE_STATUSES = (STATUS_EXPORTED, STATUS_EXPORTED_WITH_WARNINGS, STATUS_EXCLUDED)

# Severity of a problem, as the modules ChannelChecks and ApplyChannelMapping give it
SEVERITY_INFO = "info"
SEVERITY_WARNING = "warning"
SEVERITY_EXCLUDED = "excluded"

# What to do with a recording when a modality has no usable channel
MISSING_SKIP = "skip"   # the recording is not exported
MISSING_POLICIES = (MISSING_SKIP,)

# Resampling methods a profile can name
#   butterworth_linear: zero-phase Butterworth low-pass of order 4 at the new Nyquist frequency, only when
#   the rate goes down, then linear interpolation onto the new time points (module Resample, "Linear
#   interpolation")
RESAMPLE_BUTTERWORTH_LINEAR = "butterworth_linear"
RESAMPLING_METHODS = (RESAMPLE_BUTTERWORTH_LINEAR,)

# Normalizations a profile can name
#   zscore_recording: each channel minus its mean, divided by its standard deviation, both over the whole
#   recording (only minus the mean when the standard deviation is 0) (module RescaleSignal, "Standardization")
NORMALIZE_ZSCORE_RECORDING = "zscore_recording"
NORMALIZATIONS = (NORMALIZE_ZSCORE_RECORDING,)

# Reason codes given by the export itself, with the sentence that explains each one. The codes of the
# channel checks (FLATLINE, CLIPPING, NAN_RUN, DISCONTINUOUS...) and of the mapping (ARTIFACT_HIGH,
# MISSING_MODALITY_<modality>) come with the rows of those modules.
REASON_CODES = {
    "TOO_SHORT": "The recording is shorter than one window of the model once its channels are aligned.",
    "NAN_AFTER_RESAMPLING": "The channel has missing values after the resampling and was not exported.",
    "NOT_IN_MODEL": "The channel is in a modality of the channel dictionary that the model does not read.",
    "NAME_CHANGED": "The name of the channel has a \"/\", written as \"-\" in the file (information).",
    "TRIMMED": "The alignment of the channels cut more than the limit at the start or the end.",
    "VALIDATION_FAILED": "The written file did not pass the loading rules of the model and was deleted.",
    "CHANNEL_GROUP_CONFLICT": "A channel is in another modality in the channel groups of the output folder.",
}
MISSING_MODALITY_PREFIX = "MISSING_MODALITY_"

# A warning when the alignment of the channels cuts more than this, in seconds
TRIM_WARNING_S = 300.0

# The files of the output folder, besides one file per recording and the channel groups (named by the profile)
LOG_FILENAME = "export_log.tsv"
EXCLUSIONS_FILENAME = "export_exclusions.tsv"
# Extension added to a file while it is written, so that a file cut by a crash is never read as an output
PARTIAL_SUFFIX = ".partial"


def missing_modality_code(modality):
    """ Reason code of a modality without any usable channel, ex: MISSING_MODALITY_EMG. """
    return MISSING_MODALITY_PREFIX + modality
