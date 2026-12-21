"""
@ Valorisation Recherche HSCM, Societe en Commandite – 2026
See the file LICENCE for full license details.

    The foundation models of the tool: the target profiles of FoundationModelExport (fm_core/targets), with the
    texts shown when a model is chosen in the introduction and the settings of the modules that depend on it.

    To add a model, write its profile in fm_core/targets of FoundationModelExport, then add its texts to _SUMMARY
    and _ABOUT.
    A model without texts here is shown with the description built from its profile only.
"""

from CEAMSModules.FoundationModelExport.fm_core.constants import RESAMPLE_BUTTERWORTH_LINEAR
from CEAMSModules.FoundationModelExport.fm_core.targets import PROFILES

# The key of the context of the tool that holds the name of the model chosen in the introduction
MODEL = "foundation_model"
DEFAULT_MODEL = "sleepfm1"

# The method of Resample for each resampling of a profile
_RESAMPLE_METHODS = {RESAMPLE_BUTTERWORTH_LINEAR: "linear"}

# What the model is, the first sentence of its description
_SUMMARY = {
    "sleepfm1": "A multimodal sleep foundation model that predicts diseases from a night of PSG (Thapa et al., 2026).",
}

# What the export does for the model and where the model comes from, shown on demand under its description
_ABOUT = {
    "sleepfm1": (
        "<b>Channels</b><br/>"
        "• SleepFM-1 reads 4 modalities. BAS is the brain activity (EEG and EOG), RESP the breathing, EKG the heart "
        "and EMG the muscles (chin and legs).<br/>"
        "• A recording is exported only when each of the 4 modalities has at least one channel.<br/>"
        "• SleepFM-1 reads the flat and the clipped channels as the others. Leave them out in \"Manage "
        "Channels\".<br/>"
        "• A \"/\" in a channel name is written \"-\", because HDF5 files use \"/\" to separate their "
        "groups.<br/>"
        "<b>Signals</b><br/>"
        "• Each channel is resampled to 128 Hz, then standardized to a mean of 0 and a standard deviation of 1, as the "
        "converter of SleepFM does.<br/>"
        "• A channel recorded at a lower rate than the fastest channel of its file can differ slightly from the "
        "converter of SleepFM. That converter first raises such a channel to the fastest rate, then resamples it to "
        "128 Hz.<br/>"
        "<b>Length</b><br/>"
        "• SleepFM-1 reads the signals in windows of 5 minutes.<br/>"
        "• The last minutes that do not fill a window are not read. A recording shorter than 5 minutes is not "
        "exported.<br/>"
        "<b>Reference</b><br/>"
        "Thapa, R., Kjaer, M. R., He, B., et al. (2026). A multimodal sleep foundation model for disease prediction. "
        "<i>Nature Medicine</i>. "
        "<a href=\"https://doi.org/10.1038/s41591-025-04133-4\">https://doi.org/10.1038/s41591-025-04133-4</a>"),
}


def models():
    """ The models that can be chosen: [(name, label)], the default one first. """
    names = sorted(PROFILES, key=lambda name: (name != DEFAULT_MODEL, PROFILES[name].label))
    return [(name, PROFILES[name].label) for name in names]


def label(name):
    """ The name of the model shown to the user. """
    return PROFILES[name].label


def description(name):
    """ What the model reads and what is written for it, from its profile. """
    profile = PROFILES[name]
    modalities = list(profile.modalities)
    listed = modalities[0] if len(modalities) == 1 else f"{', '.join(modalities[:-1])} and {modalities[-1]}"
    minutes = profile.window / profile.target_fs / 60
    summary = f"{_SUMMARY[name]} " if name in _SUMMARY else ""
    return (f"{summary}Reads {len(modalities)} modalities, {listed}, at {profile.target_fs:g} Hz in windows of "
            f"{minutes:g} minutes. Each recording is written in its own {profile.file_extension} file, with "
            f"{profile.groups_filename}, the channel names of the exported files by modality.")


def about(name):
    """ The details of the export for the model and its reference, empty when the tool has none. """
    return _ABOUT.get(name, "")


def resample_settings(name):
    """ The settings of Resample for the model: {input: value}, as written in the process. """
    profile = PROFILES[name]
    return {"sample_rate": f"{profile.target_fs:g}", "method": _RESAMPLE_METHODS[profile.resampling]}
