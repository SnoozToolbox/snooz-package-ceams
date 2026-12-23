"""
@ Valorisation Recherche HSCM, Societe en Commandite – 2026
See the file LICENCE for full license details.

    The channels marked as corrupted by an annotation of the recording (no Qt).
"""
import fnmatch

import pandas as pd

from CEAMSModules.ChannelChecks.channel_checks import event_channels

# The annotations that mark a channel as corrupted: (group, name, who writes it, the name of the tool or app in
# Snooz). * is any text.
# To add a mark, add a line, for example ("art_SpO2", "*", "Oximeter"). One annotation is enough to list the channel,
# whatever its duration, so add only the annotations that mean that the whole channel is corrupted.
CORRUPTED_MARKS = [
    ("art_snooz_channel", "*", "Detect EEG Artifacts"),
    # Not "non_brain", the other mark of Inspect EEG channels: it is written over the normal EOG, EMG and ECG channels
    ("art_inspector", "art_channel", "Inspect EEG channels"),
]


def may_have_marks(groups):
    """ True when one of the annotation groups of a recording can mark a channel. The other recordings do not need to be
        read. """
    return any(fnmatch.fnmatchcase(str(group), mark) for group in groups for mark, _, _ in CORRUPTED_MARKS)


def find_corrupted_channels(events):
    """ The corrupted channels of a recording.

    Parameters
    ----------
        events: pandas.DataFrame (group, name, channels...)

    Returns
    -------
        dict {channel: who marked it}, for example {"C3-A2": "Detect EEG Artifacts, Inspect EEG channels"}
    """
    found = {}
    if not isinstance(events, pd.DataFrame) or not {"group", "name", "channels"}.issubset(events.columns):
        return found
    groups = events["group"].astype(str)
    candidates = events[[may_have_marks([group]) for group in groups]]
    for group, name, channels in zip(candidates["group"].astype(str), candidates["name"].astype(str),
                                     candidates["channels"]):
        name = name.split("@@")[0]  # "art_channel@@C3-A2" in some annotation files
        for mark_group, mark_name, author in CORRUPTED_MARKS:
            if fnmatch.fnmatchcase(group, mark_group) and fnmatch.fnmatchcase(name, mark_name):
                for channel in event_channels(channels):
                    found.setdefault(channel, {})[author] = True
    return {channel: ", ".join(authors) for channel, authors in found.items()}
