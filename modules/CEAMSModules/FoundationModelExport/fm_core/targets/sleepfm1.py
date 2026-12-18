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
    - No check of the quality of the channels: the preprocessing keeps the flat and the clipped channels
      (safe_standardize, L163-L172) and drops only a channel with missing values after the resampling
      (L208-L211). So the flat parts and the clipping only give warnings (ChannelChecks).
"""
import os

from ..constants import MISSING_SKIP, NORMALIZE_ZSCORE_RECORDING, RESAMPLE_BUTTERWORTH_LINEAR
from ..validate import validate_flat_hdf5
from ..writer import write_flat_hdf5
from .base import TargetProfile

_MODULE_FOLDER = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
_RESOURCES = os.path.join(_MODULE_FOLDER, "resources", "sleepfm1")


def validate_sleepfm1(path, profile):
    """ Reopens an output file and applies the indexing rule of SleepFM (sleepfm/models/dataset.py L20-L52):
    the datasets at the root with a name of the channel list, every modality present, n_samples // window
    windows. That rule reads the number of samples of the LAST dataset of the file (L46), so the file must
    not hold any other dataset.

    Not written yet (Phase 1d).
    """
    validate_flat_hdf5(path, profile)
    raise NotImplementedError("validate_sleepfm1 is not written yet (Phase 1d).")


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
    channel_list_path=os.path.join(_RESOURCES, "channel_groups.json"),
    source="https://github.com/zou-group/sleepfm-clinical",
    source_commit="2bcbae0",
    missing_modality_default=MISSING_SKIP,
    resampling=RESAMPLE_BUTTERWORTH_LINEAR,
    normalization=NORMALIZE_ZSCORE_RECORDING,
    write=write_flat_hdf5,
    validate=validate_sleepfm1,
    # A share is at most 1: these thresholds never exclude
    channel_check_settings=(("flat_exclude_above", 1.0), ("clip_exclude_above", 1.0)),
)
