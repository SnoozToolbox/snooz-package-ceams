"""
@ Valorisation Recherche HSCM, Societe en Commandite – 2026
See the file LICENCE for full license details.

    The modality suggested for a channel name that is not in the channel dictionary. The user confirms or changes it
    on the page "Channel Names" of the tool Map Channels to Modalities.

    The suggestion comes from the names of the dictionary, so it works for any model. The rules, in this order:
        1. A channel that is not a body signal (position, light, battery, markers...): not used.
        2. The same name written another way (capital letters, spaces, "-", ":", "_"): "C3 M2" is like "C3:M2".
        3. The same name without a first word giving the kind of signal: "EEG C3-A2" is like "C3-A2".
        4. The name without its reference: "C3-LE" is like "C3", "Chin1-Chin2" like "Chin1", "F7-(M1+M2)/2" like "F7".
        5. An EEG electrode of the 10-10 system (P7, T8-RC...): the modality of the electrodes of the dictionary.
        6. A close name, at least 80% alike: "C31-A2" is close to "C3:A2".
        7. The modality of most names starting with the same letters: "ECG3" like the names starting with "ECG".
        8. Otherwise: not used.

    Plain Python: no Qt.
"""
from collections import Counter, namedtuple
import difflib
import re

# The modality suggested, "" for "Not used", and the reason shown to the user
Suggestion = namedtuple("Suggestion", "modality reason")

NOT_USED = ""

# Words of channels that are not body signals. Whole words only: none of them is a word of a name of the dictionary of
# SleepFM ("Pos" is a word of "Pos Sensor", not of "Post").
_NOT_SIGNALS = frozenset((
    "position", "pos", "body", "light", "lux", "battery", "bat", "accu", "status", "stat", "annotation",
    "annotations", "marker", "markers", "event", "events", "trigger", "trig", "elapsed", "time", "sync", "synchro",
    "dc", "photic", "video", "patient", "button"))
# First words that give the kind of signal, dropped by rule 3
_KIND_WORDS = frozenset(("eeg", "eog", "emg", "ecg", "ekg", "resp", "sao2", "spo2"))
# Rule 6: how alike two names must be (difflib ratio)
CLOSE = 0.8
# Rule 7: the letters at the start of the name, and the share of the names with these letters in one modality
_MIN_LETTERS = 3
_MAJORITY = 0.8

_WORDS = re.compile(r"[A-Za-z0-9]+")
# The name without the reference after its last or its first sign
_BEFORE_LAST = re.compile(r"^(.+?)\s*[-:/]\s*[^-:/]+$")
_BEFORE_FIRST = re.compile(r"^([^-:/]+?)\s*[-:/]")
_LETTERS = re.compile(r"^[A-Za-z]+")
# An electrode of the 10-10 system, and the mastoids and ears
_ELECTRODE = re.compile(r"^(?:Fp|AF|F|FC|FT|C|T|TP|CP|P|PO|O|I)(?:z|10|[1-9])$|^[AM][12]$", re.IGNORECASE)


def not_a_signal(name):
    """ True for a channel that is not a body signal: the position, the light, the battery, the markers... """
    return bool({word.lower() for word in _WORDS.findall(name)} & _NOT_SIGNALS)


def compact(name):
    """ The name without capital letters and signs: "C3:M2", "c3-m2" and "C3 M2" are the same. """
    return "".join(_WORDS.findall(name)).lower()


class Suggestions:
    """ The suggestions of one channel dictionary (channel_dictionary.ChannelDictionary). """
    def __init__(self, dictionary):
        self.dictionary = dictionary
        # compact name: the names of the dictionary written this way, with their modality
        self._compact = {}
        self._letters = {}
        electrodes = Counter()
        for modality, names in dictionary.names.items():
            for name in names:
                self._compact.setdefault(compact(name), []).append((name, modality))
                letters = _LETTERS.match(name)
                if letters and len(letters.group()) >= _MIN_LETTERS:
                    self._letters.setdefault(letters.group().lower(), Counter())[modality] += 1
                if _ELECTRODE.match(name):
                    electrodes[modality] += 1
        self._compact_names = list(self._compact)
        # The modality of the EEG electrodes, None when the dictionary has none
        self._electrodes = electrodes.most_common(1)[0][0] if electrodes else None

    def suggest(self, name):
        """ The Suggestion for a name that is not in the dictionary. """
        name = name.strip()
        if not_a_signal(name):
            return Suggestion(NOT_USED, "Not a body signal")
        first, _, rest = name.partition(" ")
        parts = [name]
        if first.lower() in _KIND_WORDS and rest.strip():
            parts.append(rest.strip())
        parts += [match.group(1) for match in (_BEFORE_LAST.match(name), _BEFORE_FIRST.match(name)) if match]
        for part in parts:
            known = self._compact.get(compact(part))
            if known:
                known_name, modality = self._majority(known)
                return Suggestion(modality, f"Like \"{known_name}\"")
        if self._electrodes is not None:
            electrode = next((part for part in parts if _ELECTRODE.match(part.strip())), None)
            if electrode is not None:
                return Suggestion(self._electrodes, f"EEG electrode {electrode.strip()}")
        key = compact(name)
        if key:
            close = difflib.get_close_matches(key, self._compact_names, n=1, cutoff=CLOSE)
            if close:
                known_name, modality = self._majority(self._compact[close[0]])
                return Suggestion(modality, f"Close to \"{known_name}\"")
        letters = _LETTERS.match(name)
        if letters and len(letters.group()) >= _MIN_LETTERS:
            counts = self._letters.get(letters.group().lower())
            if counts:
                modality, count = counts.most_common(1)[0]
                if count >= _MAJORITY * sum(counts.values()):
                    return Suggestion(modality, f"Like the names starting with \"{letters.group()}\"")
        return Suggestion(NOT_USED, "No close name")

    @staticmethod
    def _majority(known):
        """ The name and the modality of most names of the list (the first one when they tie). """
        modality = Counter(modality for _, modality in known).most_common(1)[0][0]
        return next(name for name, group in known if group == modality), modality
