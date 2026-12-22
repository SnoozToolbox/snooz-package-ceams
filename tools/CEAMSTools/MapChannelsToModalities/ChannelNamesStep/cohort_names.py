"""
@ Valorisation Recherche HSCM, Societe en Commandite – 2026
See the file LICENCE for full license details.

    The channel names of a cohort, for the page "Channel Names" of the tool Map Channels to Modalities: the selected
    channels of each recording (from the page "Files"), the names that are not in the channel dictionary, the
    recordings without a channel for a modality, and the channels "Not used" to choose for a missing modality.

    Plain Python: no Qt.
"""
from collections import Counter, namedtuple

# A name that is not in the dictionary: the recordings that have it and its sample rates (Hz, as texts)
NewName = namedtuple("NewName", "name recordings rates")
# A channel to choose for a missing modality: its name, its sample rates (Hz, as texts) and the number of the
# recordings without the modality that have it
Candidate = namedtuple("Candidate", "name rates recordings")


def recordings_of(paths, channels):
    """ The selected channels of each recording.

    Parameters
    ----------
        paths: list of str
            The recordings, in the order of the list of files.
        channels: pandas.DataFrame
            The channels table of the PSGReader page ("Use", "Channel", "Sample rate", "Montage", "Filename").

    Returns
    -------
        recordings: dict {path: {"montage": str, "channels": [names]}}
        rates: dict {name: set of the sample rates (texts)}
    """
    recordings = {path: {"montage": "", "channels": []} for path in paths}
    rates = {}
    if len(channels) > 0:
        selected = channels[channels["Use"] == True]  # noqa: E712 (a column of the table)
        for path, name, montage, rate in zip(selected["Filename"], selected["Channel"], selected["Montage"],
                                             selected["Sample rate"]):
            recording = recordings.get(path)
            if recording is None or name in recording["channels"]:
                continue
            recording["montage"] = recording["montage"] or str(montage)
            recording["channels"].append(name)
            rates.setdefault(name, set()).add(_rate(rate))
    return recordings, rates


def new_names(recordings, dictionary, rates=None):
    """ The names that are not in the dictionary, as NewName, the names of the most recordings first. """
    found = {}
    for path, recording in recordings.items():
        for name in recording["channels"]:
            if dictionary.find(name) is None:
                found.setdefault(name, []).append(path)
    rates = rates or {}
    names = [NewName(name, paths, sorted(rates.get(name, ()), key=_number)) for name, paths in found.items()]
    return sorted(names, key=lambda new: (-len(new.recordings), new.name.casefold(), new.name))


def without_modality(recordings, dictionary):
    """ {path: [modalities]}: the recordings without a channel for a modality of the dictionary. """
    known, missing = {}, {}
    for path, recording in recordings.items():
        key = tuple(recording["channels"])
        if key not in known:
            channels, _ = dictionary.sort_channels(key)
            known[key] = [modality for modality, names in channels.items() if not names]
        if known[key]:
            missing[path] = known[key]
    return missing


def candidates(missing, recordings, not_used, rates=None, last=()):
    """ The channels to choose for each missing modality.

    Parameters
    ----------
        missing: dict {path: [modalities]}
            The recordings without a channel for a modality (without_modality).
        recordings: dict {path: {"montage": str, "channels": [names]}}
        not_used: set of str
            The names "Not used", the names that are not in the dictionary and that the model does not read.
        rates: dict {name: set of the sample rates (texts)}
        last: set of str
            The names listed after the others (the channels that are not body signals).

    Returns
    -------
        dict {modality: (number of recordings without it, [Candidate])}, the channels of the most recordings first.
    """
    totals, found = Counter(), {}
    for path, modalities in missing.items():
        names = {name for name in recordings[path]["channels"] if name in not_used}
        for modality in modalities:
            totals[modality] += 1
            found.setdefault(modality, Counter()).update(names)
    rates = rates or {}
    result = {}
    for modality, total in totals.items():
        listed = [Candidate(name, sorted(rates.get(name, ()), key=_number), count)
                  for name, count in found[modality].items()]
        result[modality] = (total, sorted(listed, key=lambda candidate: (
            candidate.name in last, -candidate.recordings, candidate.name.casefold(), candidate.name)))
    return result


def _rate(rate):
    try:
        return f"{round(float(rate), 2):g}"
    except (TypeError, ValueError):
        return str(rate)


def _number(text):
    try:
        return float(text)
    except ValueError:
        return float("inf")
