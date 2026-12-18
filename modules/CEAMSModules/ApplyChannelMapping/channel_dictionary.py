"""
@ Valorisation Recherche HSCM, Societe en Commandite – 2026
See the file LICENCE for full license details.

    The channel dictionary: the names of the channels that a model reads, by modality. The format is the one of the
    channel list of SleepFM (channel_groups.json), {modality: [names]}.

    Plain Python (no Qt, no Snooz), so another tool can use it to check the channels of a cohort:

        dictionary = ChannelDictionary.load(path)
        channels, unknown = dictionary.sort_channels(["C3-A2", "ECG", "Light"])
        # {"BAS": ["C3-A2"], "RESP": [], "EKG": ["ECG"], "EMG": []}, ["Light"]
"""
from collections import namedtuple
import json
import os

# The dictionary of SleepFM, used when no file is chosen
SLEEPFM_DICTIONARY = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                                  "FoundationModelExport", "resources", "sleepfm1", "channel_groups.json")

# A name of the dictionary, written as in the dictionary, with its modality
Entry = namedtuple("Entry", "name modality")


class DictionaryError(ValueError):
    """ A channel dictionary that cannot be used. """


class ChannelDictionary:
    """ The channel names of each modality.

        A channel is found by its exact name, capital letters and spaces included, as the model finds it: another
        spelling is another name, added to the dictionary with its modality.

    Parameters
    ----------
        names: dict {modality: [names]}
        path: str
            Where the dictionary comes from, for the messages.
    """
    def __init__(self, names, path=""):
        if not isinstance(names, dict) or not names or not all(
                isinstance(group, (list, tuple)) and all(isinstance(name, str) and name.strip() for name in group)
                for group in names.values()):
            raise DictionaryError("It must give a list of channel names for each modality.")
        self.path = path
        self.names = {modality: tuple(dict.fromkeys(group)) for modality, group in names.items()}
        self.modalities = list(self.names)
        self._entries, repeated = {}, set()
        for modality, group in self.names.items():
            for name in group:
                if self._entries.setdefault(name, Entry(name, modality)).modality != modality:
                    repeated.add(name)
        if repeated:
            raise DictionaryError(f"These names are in more than one modality. {', '.join(sorted(repeated))}.")

    @classmethod
    def load(cls, path=""):
        """ The dictionary of a file, the one of SleepFM when the path is empty. """
        path = path or SLEEPFM_DICTIONARY
        try:
            with open(path, encoding="utf-8-sig") as file:
                content = json.load(file)
        except FileNotFoundError:
            raise DictionaryError("The file was not found.") from None
        except (OSError, ValueError) as error:
            raise DictionaryError(f"The file could not be read. {error}.") from None
        return cls(content, path)

    def find(self, channel):
        """ The Entry of a channel, None when the channel is not in the dictionary. """
        return self._entries.get(channel)

    def sort_channels(self, channels):
        """ The channels by modality (every modality, with an empty list when it has no channel), and the list of the
            channels that are not in the dictionary. """
        by_modality, unknown = {modality: [] for modality in self.modalities}, []
        for channel in dict.fromkeys(channels):
            entry = self.find(channel)
            if entry is None:
                unknown.append(channel)
            else:
                by_modality[entry.modality].append(channel)
        return by_modality, unknown
