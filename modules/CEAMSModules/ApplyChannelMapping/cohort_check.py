"""
@ Valorisation Recherche HSCM, Societe en Commandite – 2026
See the file LICENCE for full license details.

    The check of the channels of a cohort before a run, from their names only (no signal is read): the names that
    are not in the channel dictionary, the recordings without a channel for a modality and the corrupted channels.

    The modalities of each recording are found by the code of the run (map_recording), on the names only, so the
    page and the run give the same answer. Recordings with the same channels are mapped once.

    Plain Python: no Qt.
"""
from dataclasses import dataclass, field
from types import SimpleNamespace

from CEAMSModules.ApplyChannelMapping.channel_mapping import map_recording


@dataclass
class Recording:
    """ A recording of the cohort: its selected channels {name: sample rate}, and its corrupted channels {name: who
        marked it}. """
    path: str
    channels: dict
    marks: dict = field(default_factory=dict)


@dataclass
class CorruptedChannel:
    path: str
    channel: str
    modality: str
    reason: str


@dataclass
class CohortResult:
    recordings: int = 0
    channels: int = 0
    used: int = 0
    unknown: dict = field(default_factory=dict)        # {name: [recordings]}, the most frequent first
    missing: dict = field(default_factory=dict)        # {recording: [modalities]}
    corrupted: list = field(default_factory=list)      # CorruptedChannel, the channels in the dictionary
    unselected_marks: dict = field(default_factory=dict)  # {recording: [channels]} marked but not selected


class CohortCheck:
    """ The check of the cohort for one channel dictionary (channel_dictionary.ChannelDictionary). """
    def __init__(self, dictionary):
        self.dictionary = dictionary
        self._modalities = {}

    def corrupted_channels(self, recordings):
        """ The corrupted channels that are in the dictionary (the others are not exported anyway), and the marks on
            channels that are not selected. """
        corrupted, unselected = [], {}
        for recording in recordings:
            for channel, reason in recording.marks.items():
                if channel not in recording.channels:
                    unselected.setdefault(recording.path, []).append(channel)
                    continue
                entry = self.dictionary.find(channel)
                if entry is not None:
                    corrupted.append(CorruptedChannel(recording.path, channel, entry.modality, reason))
        return corrupted, unselected

    def check(self, recordings, left_out=None):
        """ The check of the cohort.

        Parameters
        ----------
            recordings: list of Recording
            left_out: dict {recording: set of channels} or None
                The corrupted channels left out by the user.

        Returns
        -------
            CohortResult
        """
        left_out = left_out or {}
        result = CohortResult(recordings=len(recordings))
        result.corrupted, result.unselected_marks = self.corrupted_channels(recordings)
        unknown = {}
        for recording in recordings:
            result.channels += len(recording.channels)
            for channel in recording.channels:
                if self.dictionary.find(channel) is None:
                    unknown.setdefault(channel, []).append(recording.path)
            missing, used = self.modalities(recording, left_out.get(recording.path, ()))
            result.used += used
            if missing:
                result.missing[recording.path] = missing
        result.unknown = dict(sorted(unknown.items(), key=lambda item: (-len(item[1]), item[0].casefold())))
        return result

    def modalities(self, recording, left_out=()):
        """ The modalities of the dictionary without channel in a recording, and the number of channels used. """
        left_out = frozenset(channel for channel in left_out if channel in recording.channels)
        key = (tuple(recording.channels), left_out)
        if key not in self._modalities:
            signals = [SimpleNamespace(channel=name, sample_rate=_rate(rate)) for name, rate in recording.channels.items()]
            corrupted = {channel: {"use": False, "reason": ""} for channel in left_out}
            mapped, report = map_recording(signals, None, self.dictionary, corrupted)
            rows = report[(report["level"] == "modality") & (report["status"] == "missing")]
            self._modalities[key] = (list(rows["name"]), len(mapped))
        return self._modalities[key]


def _rate(rate):
    try:
        return float(rate)
    except (TypeError, ValueError):
        return 0.0
