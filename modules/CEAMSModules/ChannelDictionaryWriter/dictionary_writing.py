"""
@ Valorisation Recherche HSCM, Societe en Commandite – 2026
See the file LICENCE for full license details.

    The files of the tool Map Channels to Modalities (module ChannelDictionaryWriter): the channel dictionary with the
    new names, and the report of the recordings.

    Plain Python (pandas): no Qt and no Snooz import, so it is tested without the application.

    The dictionary keeps the format of SleepFM (channel_groups.json), {modality: [names]}: the names of the dictionary
    the tool started from, then the new names, each under the modality chosen by the user. A name is never changed: a
    new spelling of a channel is a new name.
"""
import json
import os

import pandas as pd

from CEAMSModules.ApplyChannelMapping.channel_dictionary import ChannelDictionary

DICTIONARY_FILENAME = "channel_dictionary.json"
REPORT_FILENAME = "channel_mapping_report.tsv"

# Columns of the report around the ones of the modalities
FIRST_COLUMNS = ["File", "Folder", "Montage"]
LAST_COLUMNS = ["Not used", "Without"]


def updated_names(dictionary, choices):
    """ The names of the new dictionary.

    Parameters
    ----------
        dictionary: ChannelDictionary
            The dictionary the tool started from.
        choices: dict {name: modality}
            The new names, each with its modality, "" for a name not used.

    Returns
    -------
        dict {modality: [names]}, and the dict {modality: [new names]}

    Raises
    ------
        ValueError
            If a modality is not one of the dictionary, or a name is already in the dictionary.
    """
    names = {modality: list(group) for modality, group in dictionary.names.items()}
    added = {modality: [] for modality in dictionary.modalities}
    problems = []
    for name, modality in choices.items():
        if not modality:
            continue
        if modality not in names:
            problems.append(f"{name}: the modality {modality} is not in the channel dictionary "
                            f"({', '.join(dictionary.modalities)}).")
        elif dictionary.find(name) is not None:
            problems.append(f"{name} is already in the channel dictionary.")
        else:
            names[modality].append(name)
            added[modality].append(name)
    if problems:
        raise ValueError(" ".join(problems))
    return names, added


def write_dictionary(names, path):
    """ The dictionary in a JSON file, as channel_groups.json of SleepFM (UTF-8, 4 spaces). """
    with open(path, "w", encoding="utf-8", newline="\n") as file:
        file.write(json.dumps(names, indent=4, ensure_ascii=False) + "\n")


def report(recordings, dictionary):
    """ The report: one row per recording.

    Parameters
    ----------
        recordings: dict {path: {"montage": str, "channels": [names]}}
            The selected channels of each recording.
        dictionary: ChannelDictionary
            The new dictionary.

    Returns
    -------
        pandas.DataFrame with the columns File, Folder, Montage, one column per modality (its channels), "Not used"
        (the channels that are not in the dictionary) and "Without" (the modalities without a channel).
    """
    rows = []
    for path, recording in recordings.items():
        channels, unknown = dictionary.sort_channels(recording.get("channels", []))
        row = {"File": os.path.basename(path), "Folder": os.path.dirname(path), "Montage": recording.get("montage", "")}
        row.update({modality: ", ".join(names) for modality, names in channels.items()})
        row["Not used"] = ", ".join(unknown)
        row["Without"] = ", ".join(modality for modality, names in channels.items() if not names)
        rows.append(row)
    return pd.DataFrame(rows, columns=FIRST_COLUMNS + list(dictionary.modalities) + LAST_COLUMNS)


def write_report(table, path):
    table.to_csv(path, sep="\t", index=False, encoding="utf-8")


def new_dictionary(dictionary, choices):
    """ The new dictionary (a ChannelDictionary, so its format is checked) and the new names by modality. """
    names, added = updated_names(dictionary, choices)
    return ChannelDictionary(names), added
