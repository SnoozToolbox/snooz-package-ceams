"""
@ Valorisation Recherche HSCM, Societe en Commandite – 2026
See the file LICENCE for full license details.

    ApplyChannelMapping
    Keeps the channels of a recording whose names are in the channel dictionary, under their own names. The channels
    excluded by "Channel Checks" and the corrupted channels left out by the user are not used. The mapping is in
    channel_mapping.py, the dictionary in channel_dictionary.py.
"""
import os

import pandas as pd

from flowpipe import SciNode, InputPlug, OutputPlug
from commons.NodeInputException import NodeInputException
from commons.NodeRuntimeException import NodeRuntimeException

from CEAMSModules.ApplyChannelMapping.channel_dictionary import ChannelDictionary, DictionaryError
from CEAMSModules.ApplyChannelMapping.channel_mapping import ARTIFACT_HIGH, EXCLUDED, SectionsError, lower_first, \
    map_recording

DEBUG = False


def same_file(path, other):
    return os.path.normcase(os.path.normpath(path)) == os.path.normcase(os.path.normpath(other))


def corrupted_of(corrupted_channels, filename):
    """ The corrupted channels of a recording in the input corrupted_channels ({recording: {channel: {"use",
        "reason"}}}), {} when it has none. """
    if not isinstance(corrupted_channels, dict) or not isinstance(filename, str):
        return {}
    if filename in corrupted_channels:
        return corrupted_channels[filename]
    return next((channels for path, channels in corrupted_channels.items() if same_file(path, filename)), {})


def load_dictionary(dictionary_file):
    """ The channel dictionary of the module, the one of SleepFM when the path is empty.

    Raises
    ------
        DictionaryError
    """
    return ChannelDictionary.load(dictionary_file.strip() if isinstance(dictionary_file, str) else "")


class ApplyChannelMapping(SciNode):
    """
    Keeps the channels of a recording whose names are in the channel dictionary, under their own names.

    Parameters
    ----------
        filename: str
            The recording (for the choices of the user and the messages).
        signals: list of SignalModel
            One signal per channel (ChannelChecks merges the sections of a discontinuous recording).
        checks: pandas.DataFrame
            The checks of ChannelChecks: a channel it excluded is not used. Empty: every channel is used.
        dictionary_file: str
            The channel dictionary (JSON {modality: [names]}). Empty: the dictionary of SleepFM.
        corrupted_channels: dict
            {recording: {channel: {"use": bool, "reason": str}}}: the channels marked as corrupted, and the choice
            of the user (the page of the module). Empty: no channel is left out.

    Returns
    -------
        signals: list of SignalModel
            The signals of the channels used, unchanged.
        mapping: pandas.DataFrame
            One row per channel of the recording (level "channel", with its modality and its status) and one row
            per modality (level "modality", covered or missing).
    """
    def __init__(self, **kwargs):
        """ Initialize module ApplyChannelMapping """
        super().__init__(**kwargs)
        if DEBUG: print('ApplyChannelMapping.__init__')

        # Input plugs
        InputPlug('filename',self)
        InputPlug('signals',self)
        InputPlug('checks',self)
        InputPlug('dictionary_file',self)
        InputPlug('corrupted_channels',self)

        # Output plugs
        OutputPlug('signals',self)
        OutputPlug('mapping',self)

        self._is_master = False

    def compute(self, filename, signals, checks, dictionary_file, corrupted_channels):
        """
        Keeps the channels of one recording that are in the dictionary.

        Parameters
        ----------
            filename: str
            signals: list of SignalModel
            checks: pandas.DataFrame or empty
            dictionary_file: str or empty
            corrupted_channels: dict or empty

        Returns
        -------
            signals: list of SignalModel
            mapping: pandas.DataFrame

        Raises
        ------
            NodeInputException
                If an input has the wrong type, or the dictionary cannot be used.
            NodeRuntimeException
                If the recording has no channel, or none of its channels can be used.
        """
        if DEBUG: print('ApplyChannelMapping.compute')

        if not isinstance(signals, list):
            raise NodeInputException(self.identifier, "signals",
                f"ApplyChannelMapping input of wrong type. Expected: <class 'list'> received: {type(signals)}")
        if len(signals) == 0:
            raise NodeRuntimeException(self.identifier, "signals",
                f"ApplyChannelMapping has no channel to map in {filename}.",
                hint="Select the channels of the recording in the list of the files.")
        try:
            dictionary = load_dictionary(dictionary_file)
        except DictionaryError as error:
            raise NodeInputException(self.identifier, "dictionary_file",
                f"ApplyChannelMapping cannot use the channel dictionary {dictionary_file}. {error}",
                hint="Correct the channel dictionary, or choose another one in \"Apply Channel Mapping\".") from None
        if not isinstance(checks, pd.DataFrame):
            checks = None
        try:
            mapped, report = map_recording(signals, checks, dictionary, corrupted_of(corrupted_channels, filename))
        except SectionsError as error:
            raise NodeInputException(self.identifier, "signals", f"ApplyChannelMapping {error}",
                hint="Add \"Channel Checks\" before \"Apply Channel Mapping\": it merges the sections of a "
                     "discontinuous recording.") from None

        self._log_report(report)

        # The mapping of the last recording, for the results view
        self._cache_manager.write_mem_cache(self.identifier, {"filename": filename, "mapping": report})

        if not mapped:
            raise NodeRuntimeException(self.identifier, "signals",
                f"ApplyChannelMapping found no channel of {filename} to use.",
                hint="Check in \"Apply Channel Mapping\" that the channels of the recording are in the channel "
                     "dictionary and are not all left out.")
        return {
            'signals': [channel.signal for channel in mapped],
            'mapping': report
        }

    def _log_report(self, report):
        """ What the user reads in the log after the run: the channels used, and each channel of the dictionary that
            is not used, with who left it out and why. A line starting with "Warning" is shown with the problems of
            the file: the exclusions of "Channel Checks", the modalities without a channel and the corrupted channels
            used. The corrupted channels left out by the user are their own choice (information). """
        modalities = report[report["level"] == "modality"]
        channels = report[report["level"] == "channel"]
        used = channels[channels["status"] == "used"]
        counts = ", ".join(f"{row['name']} {int((used['modality'] == row['name']).sum())}"
                           for _, row in modalities.iterrows())
        self._log_manager.log(self.identifier, f"{len(used)} channel{'s' if len(used) != 1 else ''} used ({counts}).")
        missing = modalities[modalities["status"] == "missing"]
        for _, row in missing.iterrows():
            self._log_manager.log(self.identifier, f"Warning: {row['message']}")
        # The exclusions of a modality without a channel are in its line
        excluded = channels[(channels["status"] == EXCLUDED) & ~channels["modality"].isin(set(missing["name"]))]
        for _, row in excluded.iterrows():
            level = "" if row["reason_codes"] == ARTIFACT_HIGH else "Warning: "
            self._log_manager.log(self.identifier, f"{level}{row['name']}: {lower_first(row['message'])}")
        for _, row in used[used["reason_codes"] != ""].iterrows():
            self._log_manager.log(self.identifier, f"Warning: {row['name']}: {lower_first(row['message'])}")
