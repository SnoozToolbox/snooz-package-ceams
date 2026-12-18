"""
@ Valorisation Recherche HSCM, Societe en Commandite – 2026
See the file LICENCE for full license details.

    SLEEPFM1 is the SleepFM-1 target (zou-group/sleepfm-clinical).

    This is the only file with values of SleepFM-1. Each one was read in sleepfm-clinical at commit
    2bcbae0 (paths in that repository).
    - 128 Hz, windows of 5 minutes, tokens of 640 samples: "sampling_freq", "sampling_duration" and
      "patch_size" of sleepfm/checkpoints/model_base/config.json (L32-L34).
    - BAS, RESP, EKG and EMG: sleepfm/configs/channel_groups.json. A file with a modality that has no
      channel gives no window (sleepfm/models/dataset.py L39-L44), so such a recording is skipped.
    - Windows from sample 0, the last partial window dropped: dataset.py L45-L48 and L90.
    - Butterworth low-pass of order 4 with filtfilt, only when the rate goes down, then linear
      interpolation: sleepfm/preprocessing/preprocessing.py L174-L202.
    - z-score of each channel over the whole recording: preprocessing.py L163-L172.
    - float16, chunks of one window, gzip: preprocessing.py L218-L225.
    - The channel groups given with the files: --channel_groups_path of the scripts, configs/channel_groups.json
      by default (sleepfm/pipeline/generate_embeddings.py).
    - No check of the quality of the channels: the preprocessing keeps the flat and the clipped channels
      (safe_standardize, L163-L172) and drops only a channel with missing values after the resampling
      (L208-L211). The export tool lets the user leave the flat or clipped channels out (the settings of
      ChannelChecks).
    - The file name is the study ID and ".hdf5": the scripts take the study ID before the first "."
      (sleepfm/pipeline/generate_embeddings.py L141), so the study ID has no ".".
"""
import os

from ..constants import MISSING_SKIP, NORMALIZE_ZSCORE_RECORDING, RESAMPLE_BUTTERWORTH_LINEAR
from ..validate import ValidationError, validate_flat_hdf5
from ..writer import write_flat_hdf5
from .base import TargetProfile

_MODULE_FOLDER = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
_RESOURCES = os.path.join(_MODULE_FOLDER, "resources", "sleepfm1")


def validate_sleepfm1(path, profile, groups):
    """ Reopens an output file and applies the indexing rule of SleepFM (sleepfm/models/dataset.py L20-L52).

    The rule keeps the datasets at the root whose name is in the channel groups, needs at least one of them
    in every modality, and counts n_samples // window windows, with n_samples read in the LAST dataset of
    the file in the order of the names (L46). So the file must not hold any other dataset.

    Parameters
    ----------
        path: str
        profile: TargetProfile
        groups: dict
            {modality: [names]}: the channel groups given to SleepFM with the files.

    Returns
    -------
        int, the number of windows SleepFM reads in the file

    Raises
    ------
        ValidationError
            If SleepFM would not read the file, or would read it wrong.
    """
    names, n_samples = validate_flat_hdf5(path, profile)
    known = {name for modality in profile.modalities for name in groups.get(modality, [])}
    unknown = [name for name in names if name not in known]
    if unknown:
        raise ValidationError(f"The datasets {', '.join(unknown)} are not in the channel groups, and the length "
                              "of the last dataset decides the number of windows.")
    empty = [modality for modality in profile.modalities if not set(groups.get(modality, [])) & set(names)]
    if empty:
        raise ValidationError(f"No dataset for {', '.join(empty)}: SleepFM reads no window of such a file.")
    windows = n_samples // profile.window
    if windows == 0:
        raise ValidationError(f"{n_samples} samples, less than one window of {profile.window}.")
    return windows


SLEEPFM1 = TargetProfile(
    name="sleepfm1",
    label="SleepFM-1",
    target_fs=128,
    window=38400,
    token=640,
    modalities=("BAS", "RESP", "EKG", "EMG"),
    dtype="float16",
    chunks=(38400,),
    compression="gzip",
    file_extension=".hdf5",
    groups_filename="channel_groups.json",
    channel_list_path=os.path.join(_RESOURCES, "channel_groups.json"),
    source="https://github.com/zou-group/sleepfm-clinical",
    source_commit="2bcbae0",
    missing_modality_default=MISSING_SKIP,
    resampling=RESAMPLE_BUTTERWORTH_LINEAR,
    normalization=NORMALIZE_ZSCORE_RECORDING,
    write=write_flat_hdf5,
    validate=validate_sleepfm1,
)
