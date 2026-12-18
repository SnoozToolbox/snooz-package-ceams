"""
@ Valorisation Recherche HSCM, Societe en Commandite – 2026
See the file LICENCE for full license details.

    ChannelDictionaryWriter
    Writes the channel dictionary with the new names chosen in the tool Channel Mapping, and the report of the
    recordings (one row per recording: its montage, the channels of each modality, the channels not used and the
    modalities without a channel). The files are made in dictionary_writing.py.
"""
import os

from flowpipe import SciNode, InputPlug, OutputPlug
from commons.NodeInputException import NodeInputException
from commons.NodeRuntimeException import NodeRuntimeException

from CEAMSModules.ApplyChannelMapping.channel_dictionary import ChannelDictionary, DictionaryError
from CEAMSModules.ChannelDictionaryWriter.dictionary_writing import DICTIONARY_FILENAME, REPORT_FILENAME, \
    new_dictionary, report, write_dictionary, write_report

DEBUG = False

# Names listed in a line of the log, the others are counted
_NAMES_IN_LOG = 20


class ChannelDictionaryWriter(SciNode):
    """
    Writes the channel dictionary with the new names, and the report of the recordings.

    Parameters
    ----------
        recordings: dict
            {path: {"montage": str, "channels": [names]}}: the selected channels of each recording.
        dictionary_file: str
            The channel dictionary the new names are added to (JSON {modality: [names]}). Empty: the dictionary of
            SleepFM.
        choices: dict
            {name: modality}: the new names, each with its modality, "" for a name not used.
        output_folder: str
            The folder of the files (channel_dictionary.json and channel_mapping_report.tsv, replaced when they
            exist).

    Returns
    -------
        dictionary_file: str
            The path of the new channel dictionary.
    """
    def __init__(self, **kwargs):
        """ Initialize module ChannelDictionaryWriter """
        super().__init__(**kwargs)
        if DEBUG: print('ChannelDictionaryWriter.__init__')

        # Input plugs
        InputPlug('recordings',self)
        InputPlug('dictionary_file',self)
        InputPlug('choices',self)
        InputPlug('output_folder',self)

        # Output plugs
        OutputPlug('dictionary_file',self)

        # Runs once: the tool reads the names of the channels on its pages, no signal
        self._is_master = False

    def compute(self, recordings, dictionary_file, choices, output_folder):
        """
        Writes the channel dictionary and the report.

        Parameters
        ----------
            recordings: dict
            dictionary_file: str or empty
            choices: dict or empty
            output_folder: str

        Returns
        -------
            dictionary_file: str

        Raises
        ------
            NodeInputException
                If there is no recording or no output folder, or the dictionary or the choices cannot be used.
            NodeRuntimeException
                If a file cannot be written.
        """
        if DEBUG: print('ChannelDictionaryWriter.compute')

        if not isinstance(recordings, dict) or len(recordings) == 0:
            raise NodeInputException(self.identifier, "recordings", "ChannelDictionaryWriter has no recording.",
                hint="Add the PSG files in \"Input Files\".")
        choices = choices if isinstance(choices, dict) else {}
        folder = output_folder.strip() if isinstance(output_folder, str) else ""
        if not folder:
            raise NodeInputException(self.identifier, "output_folder", "ChannelDictionaryWriter has no output folder.",
                hint="Choose the output folder in \"Output Files\".")
        if not os.path.isdir(folder):
            raise NodeInputException(self.identifier, "output_folder",
                f"ChannelDictionaryWriter cannot find the output folder {folder}.",
                hint="Choose an existing folder in \"Output Files\", or check that its drive is connected.")
        try:
            dictionary = ChannelDictionary.load(dictionary_file.strip() if isinstance(dictionary_file, str) else "")
        except DictionaryError as error:
            raise NodeInputException(self.identifier, "dictionary_file",
                f"ChannelDictionaryWriter cannot use the channel dictionary {dictionary_file}. {error}",
                hint="Correct the channel dictionary, or choose another one in \"Channel Names\".") from None
        try:
            dictionary_new, added = new_dictionary(dictionary, choices)
        except (ValueError, DictionaryError) as error:
            raise NodeInputException(self.identifier, "choices",
                f"ChannelDictionaryWriter cannot add the new names. {error}",
                hint="Check the modality of the new names in \"Channel Names\".") from None

        dictionary_path, report_path = (_path(folder, name) for name in (DICTIONARY_FILENAME, REPORT_FILENAME))
        table = report(recordings, dictionary_new)
        for path, write in ((dictionary_path, lambda p: write_dictionary(dictionary_new.names, p)),
                            (report_path, lambda p: write_report(table, p))):
            try:
                write(path)
            except OSError as error:
                raise NodeRuntimeException(self.identifier, "output_folder",
                    f"ChannelDictionaryWriter could not write {path}. {error}",
                    hint="Close the file if it is open in another program, check that you can write in the output "
                         "folder, then run the tool again.") from None

        self._log(recordings, dictionary, added, choices, table, dictionary_path, report_path)
        return {
            'dictionary_file': dictionary_path
        }

    def _log(self, recordings, dictionary, added, choices, table, dictionary_path, report_path):
        names = {name for recording in recordings.values() for name in recording.get("channels", [])}
        known = sum(1 for name in names if dictionary.find(name) is not None)
        self._log_manager.log(self.identifier, f"{_count(len(recordings), 'recording')}, "
                                               f"{_count(len(names), 'channel name')}, {known:,} of them already in "
                                               "the channel dictionary.")
        count = sum(len(group) for group in added.values())
        if count:
            by_modality = ", ".join(f"{modality} {len(group)}" for modality, group in added.items())
            self._log_manager.log(self.identifier, f"{_count(count, 'name')} added ({by_modality}).")
        else:
            self._log_manager.log(self.identifier, "No name added.")
        not_used = sorted((name for name, modality in choices.items() if not modality), key=str.casefold)
        if not_used:
            shown = ", ".join(not_used[:_NAMES_IN_LOG])
            more = f" and {len(not_used) - _NAMES_IN_LOG} more" if len(not_used) > _NAMES_IN_LOG else ""
            self._log_manager.log(self.identifier, f"{_count(len(not_used), 'name')} not used ({shown}{more}).")
        without = int((table["Without"] != "").sum())
        if without:
            self._log_manager.log(self.identifier, f"Warning: {_count(without, 'recording')} "
                                                   f"{'have' if without > 1 else 'has'} no channel for a modality "
                                                   "(column \"Without\" of the report).")
        self._log_manager.log(self.identifier, f"Channel dictionary written in {dictionary_path}.")
        self._log_manager.log(self.identifier, f"Report written in {report_path}.")


def _count(number, word):
    """ "1 recording", "1,000 recordings". """
    return f"{number:,} {word}{'' if number == 1 else 's'}"


def _path(folder, name):
    """ The path of a file of the folder, with "/" as the paths of the PSG files in Snooz. """
    path = os.path.join(folder, name)
    return path.replace("\\", "/") if os.sep == "\\" else path
