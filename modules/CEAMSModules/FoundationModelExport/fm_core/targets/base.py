"""
@ Valorisation Recherche HSCM, Societe en Commandite – 2026
See the file LICENCE for full license details.

    TargetProfile holds everything that belongs to one foundation model.

    The shared code (mapping, checks, resampling, normalization, reports) takes a profile as an argument
    and reads every value of the model from it. A new model is a new profile in targets/, with no change
    to the shared code.
"""
from dataclasses import dataclass, field
from numbers import Real
from typing import Callable, Optional, Tuple

import numpy as np

from ..constants import MISSING_POLICIES, NORMALIZATIONS, RESAMPLING_METHODS


class ProfileError(ValueError):
    """ A target profile with a value that the shared code cannot use. """


def _is_int(value):
    return isinstance(value, int) and not isinstance(value, bool)


def _is_text(value):
    return isinstance(value, str) and value.strip() != ""


@dataclass(frozen=True)
class TargetProfile:
    """
    Parameters
    ----------
        name: str
            Identifier of the model, written in every output file and report (target_model).
        label: str
            Name of the model shown to the user.
        target_fs: float
            Sample rate of the output signals, in Hz.
        window: int
            Samples in one window of the model. A recording shorter than one window is not exported.
        token: int
            Samples in one token (patch) of the model. The window is a whole number of tokens.
        modalities: tuple of str
            Groups of channels of the model. Each one needs at least one channel.
        dtype: str
            numpy floating dtype of the output values.
        chunks: tuple of int or None
            Chunk shape of each output dataset, or None.
        compression: str or None
            Compression of each output dataset, or None.
        file_extension: str
            Extension of an output file, with its dot.
        channel_list_path: str
            JSON file {modality: [channel names]} of the model. An output name must be in it.
        source: str
            Where the rules of the model come from (repository or paper).
        source_commit: str
            Version (commit) of the source that the profile was checked against.
        missing_modality_default: str
            What to do with a recording when a modality has no channel (constants.MISSING_POLICIES).
        resampling: str
            Resampling method (constants.RESAMPLING_METHODS).
        normalization: str
            Normalization of each channel (constants.NORMALIZATIONS).
        write: callable
            write(path, channels, attrs, profile) writes one output file.
        validate: callable
            validate(path, profile) reopens an output file with the loading rules of the model.
        channel_check_settings: tuple of (str, value) pairs
            Settings of the module ChannelChecks for this model, over its defaults (ex: no exclusion for the
            flat parts when the model was trained on such channels). Empty: the defaults of the module.
    """
    name: str
    label: str
    target_fs: float
    window: int
    token: int
    modalities: Tuple[str, ...]
    dtype: str
    chunks: Optional[Tuple[int, ...]]
    compression: Optional[str]
    file_extension: str
    channel_list_path: str
    source: str
    source_commit: str
    missing_modality_default: str
    resampling: str
    normalization: str
    write: Callable = field(repr=False)
    validate: Callable = field(repr=False)
    channel_check_settings: Tuple[Tuple[str, object], ...] = ()

    def __post_init__(self):
        problems = []
        settings = self.channel_check_settings
        if not (isinstance(settings, tuple) and all(isinstance(p, tuple) and len(p) == 2 and _is_text(p[0])
                                                     for p in settings)):
            problems.append("channel_check_settings must be a tuple of (name, value) pairs")
        elif len({name for name, _ in settings}) != len(settings):
            problems.append("channel_check_settings must not repeat a name")
        if not (isinstance(self.name, str) and self.name.isidentifier()):
            problems.append("name must be an identifier (letters, digits, underscores)")
        for key in ("label", "channel_list_path", "source", "source_commit"):
            if not _is_text(getattr(self, key)):
                problems.append(f"{key} must be a non-empty text")
        if not (isinstance(self.target_fs, Real) and not isinstance(self.target_fs, bool) and self.target_fs > 0):
            problems.append("target_fs must be a positive number")
        for key in ("window", "token"):
            if not (_is_int(getattr(self, key)) and getattr(self, key) > 0):
                problems.append(f"{key} must be a positive whole number")
        if _is_int(self.window) and _is_int(self.token) and self.token > 0 and self.window % self.token != 0:
            problems.append("window must be a whole number of tokens")
        if not (isinstance(self.modalities, tuple) and self.modalities and all(_is_text(m) for m in self.modalities)):
            problems.append("modalities must be a non-empty tuple of names")
        elif len(set(self.modalities)) != len(self.modalities):
            problems.append("modalities must not repeat a name")
        try:
            if not np.issubdtype(np.dtype(self.dtype), np.floating):
                problems.append("dtype must be a floating type")
        except TypeError:
            problems.append(f"dtype {self.dtype!r} is not a numpy type")
        if self.chunks is not None and not (isinstance(self.chunks, tuple) and self.chunks
                                            and all(_is_int(c) and c > 0 for c in self.chunks)):
            problems.append("chunks must be None or a tuple of positive whole numbers")
        if self.compression is not None and not _is_text(self.compression):
            problems.append("compression must be None or a non-empty text")
        if not (isinstance(self.file_extension, str) and self.file_extension.startswith(".")
                and len(self.file_extension) > 1):
            problems.append("file_extension must start with a dot")
        if self.missing_modality_default not in MISSING_POLICIES:
            problems.append(f"missing_modality_default must be one of {MISSING_POLICIES}")
        if self.resampling not in RESAMPLING_METHODS:
            problems.append(f"resampling must be one of {RESAMPLING_METHODS}")
        if self.normalization not in NORMALIZATIONS:
            problems.append(f"normalization must be one of {NORMALIZATIONS}")
        for key in ("write", "validate"):
            if not callable(getattr(self, key)):
                problems.append(f"{key} must be a function")
        if problems:
            raise ProfileError(f"Target profile {self.name!r}: " + "; ".join(problems) + ".")

    @property
    def check_settings(self):
        """ The settings of the module ChannelChecks for this model, as a dictionary. """
        return dict(self.channel_check_settings)

    @property
    def window_seconds(self):
        """ Duration of one window of the model, in seconds. """
        return self.window / self.target_fs

    @property
    def tokens_per_window(self):
        """ Number of tokens in one window of the model. """
        return self.window // self.token
