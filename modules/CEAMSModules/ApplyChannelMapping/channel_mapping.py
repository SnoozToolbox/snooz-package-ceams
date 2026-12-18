"""
@ Valorisation Recherche HSCM, Societe en Commandite – 2026
See the file LICENCE for full license details.

    The channels of one recording that are in the channel dictionary (the module ApplyChannelMapping).

    Plain Python (pandas): no Qt and no Snooz import, so it is tested without the application. The signals only
    need the attributes of a SignalModel: channel and sample_rate.

    Every channel of the recording whose exact name is in the dictionary is used, under its own name, unless
    "Channel Checks" excluded it or the user left it out. The names are never changed: the model finds the modality
    of a channel by its name in the same dictionary, and a name that is not in it is added to the dictionary (the
    tool "Map Channels to Modalities").
"""
from dataclasses import dataclass, field

import pandas as pd

# Statuses of the channel checks (module ChannelChecks)
EXCLUDED = "excluded"

# Statuses of a channel in the report of the mapping
USED, NOT_IN_DICTIONARY = "used", "not in the dictionary"

# Reason codes (the vocabulary of the reports of the foundation model export)
ARTIFACT_HIGH = "ARTIFACT_HIGH"
NOT_MAPPED = "NOT_MAPPED"
MISSING_MODALITY_PREFIX = "MISSING_MODALITY_"

COLUMNS = ["level", "name", "modality", "status", "original_fs", "reason_codes", "message", "issues"]


class SectionsError(ValueError):
    """ A channel given in several sections: the sections must be merged first (module ChannelChecks). """


@dataclass
class MappedChannel:
    """ A channel used, with its modality in the dictionary. """
    name: str
    modality: str
    signal: object
    issues: list = field(default_factory=list)


def _first_sentence(text):
    text = str(text or "").strip()
    end = text.find(". ")
    return text[:end] if end >= 0 else text.rstrip(".")


def lower_first(text):
    """ A sentence put after a comma: its first letter in lower case, unless the first word is a name (EEG, SpO2). """
    word = text.split(" ", 1)[0]
    return text[:1].lower() + text[1:] if word[1:] == word[1:].lower() else text


def map_recording(signals, checks, dictionary, corrupted=None):
    """ The channels of one recording that are in the dictionary.

    Parameters
    ----------
        signals: list of SignalModel
            One signal per channel.
        checks: pandas.DataFrame or None
            The checks of ChannelChecks (level, channel, status, message): a channel it excluded is not used.
        dictionary: ChannelDictionary
        corrupted: dict or None
            {channel: {"use": bool, "reason": str}}: the channels marked as corrupted, and the choice of the user.

    Returns
    -------
        mapped: list of MappedChannel
            The channels used, in the order of the recording.
        report: pandas.DataFrame
            One row per channel of the recording (level "channel": used, excluded or not in the dictionary), then
            one row per modality of the dictionary (level "modality": covered or missing).

    Raises
    ------
        SectionsError
            If a channel is given in several sections.
    """
    by_label = {}
    for signal in signals:
        if signal.channel in by_label:
            raise SectionsError(f"The channel {signal.channel} is given in several sections.")
        by_label[signal.channel] = signal
    checked = {}
    if isinstance(checks, pd.DataFrame) and {"level", "channel", "status"}.issubset(checks.columns):
        for _, row in checks[checks["level"] == "channel"].iterrows():
            checked[row["channel"]] = row
    corrupted = corrupted or {}
    left_out = {label: mark["reason"] for label, mark in corrupted.items() if not mark["use"]}

    def exclusion(label):
        """ Who excluded the channel and why: the message of its row. """
        if label in left_out:
            return f"Left out by the user. Marked as corrupted by {left_out[label]}."
        return f"Excluded by \"Channel Checks\". {_first_sentence(checked[label]['message'])}."

    def why_excluded(label):
        """ The same, in the message of a modality without a channel. """
        if label in left_out:
            return f"{label} left out by the user, marked as corrupted by {left_out[label]}"
        return f"{label} excluded by \"Channel Checks\", {lower_first(_first_sentence(checked[label]['message']))}"

    mapped, rows, found = [], [], {}
    for label, signal in by_label.items():
        entry = dictionary.find(label)
        rate = getattr(signal, "sample_rate", float("nan"))
        if entry is None:
            message = "Not in the channel dictionary, not used."
            rows.append(_row("channel", label, status=NOT_IN_DICTIONARY, original_fs=rate, reason_codes=NOT_MAPPED,
                             message=message, issues=[_issue(NOT_MAPPED, "info", message)]))
            continue
        found.setdefault(entry.modality, []).append(label)
        check = checked.get(label)
        if label in left_out or (check is not None and check["status"] == EXCLUDED):
            rows.append(_row("channel", label, entry.modality, EXCLUDED, rate, message=exclusion(label),
                             reason_codes=ARTIFACT_HIGH if label in left_out else ""))
            continue
        channel = MappedChannel(label, entry.modality, signal)
        if label in corrupted:
            channel.issues.append(_issue(ARTIFACT_HIGH, "warning",
                                         f"Used, although marked as corrupted by {corrupted[label]['reason']}."))
        mapped.append(channel)
        rows.append(_row("channel", label, entry.modality, USED, rate,
                         reason_codes=";".join(dict.fromkeys(i["code"] for i in channel.issues)),
                         message=" ".join(i["message"] for i in channel.issues), issues=list(channel.issues)))

    for modality in dictionary.modalities:
        count = sum(1 for channel in mapped if channel.modality == modality)
        if count:
            rows.append(_row("modality", modality, modality, "covered", message=f"{count} channel"
                             f"{'s' if count > 1 else ''}."))
            continue
        reasons = [why_excluded(label) for label in found.get(modality, [])] or \
            [f"None of the channels has a name of the channel dictionary for {modality}"]
        code = MISSING_MODALITY_PREFIX + modality
        message = f"No usable {modality} channel. {'; '.join(reasons)}."
        rows.append(_row("modality", modality, modality, "missing", reason_codes=code, message=message,
                         issues=[_issue(code, "excluded", message)]))
    return mapped, pd.DataFrame(rows, columns=COLUMNS)


def _issue(code, severity, message):
    return {"code": code, "severity": severity, "message": message}


def _row(level, name, modality="", status="", original_fs=float("nan"), reason_codes="", message="", issues=None):
    return {"level": level, "name": name, "modality": modality, "status": status, "original_fs": original_fs,
            "reason_codes": reason_codes, "message": message, "issues": issues or []}
