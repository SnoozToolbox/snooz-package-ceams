"""
@ Valorisation Recherche HSCM, Societe en Commandite – 2026
See the file LICENCE for full license details.

    The channels marked as corrupted by an annotation of the recording (no Qt).
"""
import ast
import fnmatch
import os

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

# The first columns of a Snooz annotation file, read by position as the EDF reader of Snooz reads them
ANNOTATION_COLUMNS = ["group", "name", "start_sec", "duration_sec", "channels"]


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
    candidates = events[_rows_of_marks(events["group"].astype(str))]
    for group, name, channels in zip(candidates["group"].astype(str), candidates["name"].astype(str),
                                     candidates["channels"]):
        name = name.split("@@")[0]  # "art_channel@@C3-A2" in some annotation files
        for mark_group, mark_name, author in CORRUPTED_MARKS:
            if fnmatch.fnmatchcase(group, mark_group) and fnmatch.fnmatchcase(name, mark_name):
                for channel in event_channels(channels):
                    found.setdefault(channel, {})[author] = True
    return {channel: ", ".join(authors) for channel, authors in found.items()}


def read_marks_from_annotation_file(filename):
    """ The corrupted channels of an EDF recording, read in its annotation file only, without opening the recording:
        the columns group, name and channels, and the channels of the marks only. The PSG reader reads the header of
        the EDF file and the channels of every annotation, much slower for the annotation files of real recordings.
        Same annotation file, same columns and same channels as the EDF reader of Snooz, so the same marks.

    Parameters
    ----------
        filename: str, the PSG file

    Returns
    -------
        dict {channel: who marked it}, as find_corrupted_channels.
        None when the PSG reader must read the file: not an EDF file (the other formats keep their annotations in
        the recording), an annotation file whose first columns are not the ones written by Snooz, or that cannot be
        read here.
    """
    # Imported here: the PSGReader module is needed only when the annotations are read
    from CEAMSModules.PSGReader.annotation_check import annotation_file_of

    if os.path.splitext(filename)[1].lower() != ".edf":
        return None
    annotation_file = annotation_file_of(filename)
    if annotation_file is None:
        return {}
    try:
        with open(annotation_file, "r", encoding="utf_8") as file:
            header = file.readline().strip().split("\t")
        if header[:len(ANNOTATION_COLUMNS)] != ANNOTATION_COLUMNS:
            return None
        # group, name and channels by position, as text ("" when empty), as the EDF reader reads them
        events = pd.read_csv(annotation_file, sep="\t", header=0, usecols=[0, 1, 4], dtype=str, keep_default_na=False,
                             encoding="utf_8")
    except Exception:  # noqa: BLE001 (the PSG reader reads the file then, and says what is wrong)
        return None
    events.columns = ["group", "name", "channels"]
    events = events[_rows_of_marks(events["group"])]
    events = events.assign(channels=[_channels_as_read(channels) for channels in events["channels"]])
    return find_corrupted_channels(events)


def _rows_of_marks(groups):
    """ True for each annotation whose group can mark a channel (groups, a Series of texts). Each group is tested once,
        not each annotation. An array of booleans: a list would select columns when the table has no row. """
    marked = {group for group in groups.unique() if may_have_marks([group])}
    return groups.isin(marked).to_numpy(dtype=bool)


def _channels_as_read(text):
    """ The channels of an annotation as the EDF reader of Snooz gives them: the list written in the file, or the
        text itself in a list. """
    try:
        return ast.literal_eval(text)
    except Exception:  # noqa: BLE001 (any text that is not a list)
        return [text]
