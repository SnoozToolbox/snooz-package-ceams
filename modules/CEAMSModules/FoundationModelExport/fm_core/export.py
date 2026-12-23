"""
@ Valorisation Recherche HSCM, Societe en Commandite – 2026
See the file LICENCE for full license details.

    export_recording writes the output file of one recording, whose signals are ready for the model (at its
    rate, standardized), and keeps the files of the cohort up to date in the output folder.
    - <study ID><extension of the profile>: the file of the recording, for the model.
    - the channel groups (profile.groups_filename, channel_groups.json for SleepFM-1): {modality: [names]}, every
      channel name of the exported files by modality, to give to the model with the files.
    - export_log.tsv: one row per recording, its status and the channels of each modality.
    - export_exclusions.tsv: one row per recording or channel left out, with its reason code.

    The rows of a recording exported again replace its earlier rows, so the files describe the last run of
    each recording. The study ID of a recording is kept from one run to the next.

    The signals are any objects with channel, samples, sample_rate and start_time (seconds), as the
    SignalModel of Snooz. The checks and the mapping are the tables of the modules ChannelChecks and
    ApplyChannelMapping.
"""
import datetime
import json
import os
import re
from dataclasses import dataclass, field

import numpy as np
import pandas as pd

from .constants import EXCLUSIONS_FILENAME, LOG_FILENAME, PARTIAL_SUFFIX, \
    SEVERITY_EXCLUDED, SEVERITY_INFO, SEVERITY_WARNING, STATUS_EXCLUDED, STATUS_EXPORTED, \
    STATUS_EXPORTED_WITH_WARNINGS, TRIM_WARNING_S, missing_modality_code
from .validate import ValidationError

# The statuses of a channel in the table of ApplyChannelMapping
_USED, _EXCLUDED = "used", "excluded"
# The reason code of ApplyChannelMapping for a channel marked as corrupted
_ARTIFACT_HIGH = "ARTIFACT_HIGH"

EXCLUSION_COLUMNS = ["target_model", "study_id", "level", "channel", "reason_code", "message", "value", "threshold"]

# The largest difference with a standardized signal (mean 0, standard deviation 1) in the input signals
_STANDARDIZED_TOLERANCE = 1e-6

_SOURCE_SYSTEMS = {".edf": "EDF", ".sts": "Stellate", ".sig": "Stellate", ".eeg": "NATUS"}


class ExportInputError(ValueError):
    """ Inputs that the export cannot use: a mistake in the process, not in the recording. """


class ChannelGroupsError(ValueError):
    """ A channel_groups.json in the output folder that cannot be read. """


@dataclass
class Problem:
    """ A problem of the recording (level "file") or of one of its channels (level "channel"). """
    level: str
    channel: str
    code: str
    severity: str
    message: str
    value: object = None
    threshold: object = None

    def sentence(self):
        """ The problem in the log: the channel first, when there is one. """
        return f"{self.channel}: {self.message}" if self.channel else self.message


@dataclass
class Prepared:
    """ The channels of a recording ready to be written, or the reasons not to write it. """
    channels: list = field(default_factory=list)    # (name, values, dataset attributes)
    groups: dict = field(default_factory=dict)      # {modality: [names in the file]}
    problems: list = field(default_factory=list)
    n_samples: int = 0
    start_s: float = 0.0                            # start of the channels written, in s from the recording start

    @property
    def excluded(self):
        return any(p.level == "file" and p.severity == SEVERITY_EXCLUDED for p in self.problems)


@dataclass
class RecordingResult:
    """ What the export did with one recording. """
    study_id: str
    source_file: str
    status: str
    path: str = ""          # the output file, empty when the recording is excluded
    windows: int = 0
    duration_s: float = 0.0
    groups: dict = field(default_factory=dict)
    problems: list = field(default_factory=list)
    removed: str = ""       # an output file of an earlier run, removed because the recording is now excluded
    row: dict = field(default_factory=dict)

    @property
    def exclusions(self):
        return [p for p in self.problems if p.severity == SEVERITY_EXCLUDED]

    @property
    def warnings(self):
        return [p for p in self.problems if p.severity == SEVERITY_WARNING]

    @property
    def notes(self):
        """ What the export changed without a problem of the recording (a name with "/"). """
        return [p for p in self.problems if p.severity == SEVERITY_INFO]


def log_columns(profile):
    """ The columns of export_log.tsv: one column per modality of the model lists its channels. """
    return ["target_model", "study_id", "source_file", "status", "reason_codes", "windows", "duration_s",
            *profile.modalities, "message", "export_version", "exported_at"]


def base_study_id(filename):
    """ The study ID given by the file name: no extension, and "_" for the dots and the spaces (the model takes the
    study ID before the first dot of a file name). """
    stem = os.path.splitext(os.path.basename(filename.rstrip("/\\")))[0]
    return re.sub(r"[.\s/\\]+", "_", stem).strip("_") or "recording"


def study_id_for(filename, log):
    """ The study ID of a recording: the one of its earlier run, else the file name, with _2, _3... when another
    recording of the log already has it (the same file name in two folders). """
    rows = log[log["source_file"] == filename]
    if len(rows):
        return rows.iloc[-1]["study_id"]
    taken = set(log["study_id"])
    base = candidate = base_study_id(filename)
    number = 1
    while candidate in taken:
        number += 1
        candidate = f"{base}_{number}"
    return candidate


def prepare_recording(signals, checks, mapping, profile):
    """ Decides which channels of a recording are written, aligns them and gives the problems found.

    Parameters
    ----------
        signals: list of signals
            The channels used by ApplyChannelMapping, at the rate of the model and standardized.
        checks: pandas.DataFrame or None
            The table of ChannelChecks.
        mapping: pandas.DataFrame
            The table of ApplyChannelMapping.
        profile: TargetProfile

    Returns
    -------
        Prepared

    Raises
    ------
        ExportInputError
            If a signal is not at the rate of the model, not standardized, or not in the mapping.
    """
    prepared = Prepared()
    problems = prepared.problems
    check_rows = {row["channel"]: row for _, row in _rows(checks, "channel").iterrows()}
    for _, row in _rows(checks, "file").iterrows():
        for issue in _issues(row.get("issues")):
            if issue.get("severity") in (SEVERITY_WARNING, SEVERITY_EXCLUDED):
                problems.append(_problem("file", "", issue))

    modality_of, original_fs, quality, not_in_model = {}, {}, {}, set()
    for _, row in _rows(mapping, "channel").iterrows():
        label, modality, status = row["name"], row["modality"], row["status"]
        check = check_rows.get(label)
        if status == _EXCLUDED:
            excluded_issues = [i for i in _issues(check.get("issues")) if i.get("severity") == SEVERITY_EXCLUDED] \
                if check is not None and check.get("status") == _EXCLUDED else []
            if _ARTIFACT_HIGH in str(row.get("reason_codes", "")) or not excluded_issues:
                # Left out by the user on the page of the tool
                problems.append(Problem("channel", label, _ARTIFACT_HIGH, SEVERITY_EXCLUDED, row["message"]))
            else:
                problems.extend(_problem("channel", label, issue) for issue in excluded_issues)
            continue
        if status != _USED:
            continue
        if modality not in profile.modalities:
            not_in_model.add(label)
            problems.append(Problem("channel", label, "NOT_IN_MODEL", SEVERITY_EXCLUDED,
                                    f"In the modality {modality} of the channel dictionary, which {profile.label} "
                                    "does not read."))
            continue
        modality_of[label] = modality
        original_fs[label] = row.get("original_fs")
        issues = (_issues(check.get("issues")) if check is not None else []) + _issues(row.get("issues"))
        problems.extend(_problem("channel", label, issue) for issue in issues
                        if issue.get("severity") == SEVERITY_WARNING)
        # The result of the checks: those of ChannelChecks and those of the mapping (a corrupted channel kept by the
        # user is a warning)
        status = str(check.get("status", "usable")) if check is not None else "usable"
        if status == "usable" and any(issue.get("severity") == SEVERITY_WARNING for issue in issues):
            status = SEVERITY_WARNING
        quality[label] = status

    selected = []
    for signal in signals:
        label = signal.channel
        if label in not_in_model:
            continue
        if label not in modality_of:
            raise ExportInputError(f"The channel {label} is not a channel used in the mapping of the recording.")
        rate = float(signal.sample_rate)
        if abs(rate - profile.target_fs) > 1e-9:
            raise ExportInputError(f"The channel {label} is at {rate:g} Hz, not at the {profile.target_fs:g} Hz of "
                                   f"{profile.label}.")
        values = np.asarray(signal.samples, dtype=np.float64)
        if np.all(np.isfinite(values)) and len(values) and not _standardized(values):
            raise ExportInputError(f"The channel {label} is not standardized (mean {values.mean():.3g}, standard "
                                   f"deviation {values.std():.3g}).")
        selected.append((label, modality_of[label], values, float(getattr(signal, "start_time", 0.0) or 0.0)))
    if prepared.excluded:
        prepared.groups = _groups(selected, profile)
        return prepared

    kept = []
    for item in selected:
        if np.all(np.isfinite(item[2])):
            kept.append(item)
        else:
            problems.append(Problem("channel", item[0], "NAN_AFTER_RESAMPLING", SEVERITY_EXCLUDED,
                                    "Missing values after the resampling, not exported."))
    prepared.groups = _groups(kept, profile)
    missing_messages = {row["name"]: row["message"] for _, row in _rows(mapping, "modality").iterrows()
                        if row["status"] == "missing"}
    for modality in profile.modalities:
        if prepared.groups[modality]:
            continue
        message = missing_messages.get(modality)
        if not message:
            dropped = [label for label, m, _, _ in selected if m == modality]
            message = f"No usable {modality} channel. " + "; ".join(
                f"{label} has missing values after the resampling" for label in dropped) + "."
        problems.append(Problem("file", "", missing_modality_code(modality), SEVERITY_EXCLUDED,
                                f"{message} {profile.label} reads nothing of a recording without {modality}."))
    if prepared.excluded:
        return prepared

    # The common part of the channels, from the latest start to the earliest end
    start = max(item[3] for item in kept)
    offsets = [int(round((start - item[3]) * profile.target_fs)) for item in kept]
    n_samples = min(len(item[2]) - offset for item, offset in zip(kept, offsets))
    if n_samples < profile.window:
        duration = _duration(max(n_samples, 0) / profile.target_fs)
        problems.append(Problem("file", "", "TOO_SHORT", SEVERITY_EXCLUDED,
                                f"{duration} once the channels are aligned, less than one window of {profile.label} "
                                f"({_duration(profile.window_seconds)}).", max(n_samples, 0), profile.window))
        return prepared
    cuts = [(len(item[2]) - n_samples) / profile.target_fs for item in kept]
    if max(cuts) > TRIM_WARNING_S:
        label = kept[int(np.argmax(cuts))][0]
        problems.append(Problem("channel", label, "TRIMMED", SEVERITY_WARNING,
                                f"Cut by {_duration(max(cuts))} to align the channels on their common part.",
                                max(cuts), TRIM_WARNING_S))
    prepared.n_samples = n_samples
    prepared.start_s = start

    names = _dataset_names([item[0] for item in kept], problems)
    prepared.groups = {modality: [] for modality in profile.modalities}
    for (label, modality, values, _), offset, cut, name in zip(kept, offsets, cuts, names):
        values = values[offset:offset + n_samples]
        if cut > 0:
            # Cut: standardized again, over the part written
            values = _standardize(values)
        check = check_rows.get(label)
        codes = [p.code for p in problems if p.channel == label and p.severity == SEVERITY_WARNING]
        attrs = {"original_label": label, "modality": modality, "qc_status": quality.get(label, "usable"),
                 "reason_codes": ";".join(dict.fromkeys(codes))}
        if check is not None and isinstance(check.get("unit"), str) and check.get("unit"):
            attrs["unit"] = check.get("unit")
        rate = _number(original_fs.get(label))
        if rate is not None:
            attrs["original_fs"] = rate
        prepared.channels.append((name, values, attrs))
        prepared.groups[modality].append(name)
    return prepared


def export_recording(filename, signals, checks, mapping, profile, folder, export_version, now=None):
    """ Writes the output file of one recording and updates the files of the cohort in the output folder.

    Parameters
    ----------
        filename: str
            The PSG file of the recording.
        signals, checks, mapping
            As in prepare_recording.
        profile: TargetProfile
        folder: str
            The output folder (it exists).
        export_version: str
            The version of the export, written in the files.
        now: datetime.datetime or None
            The time of the export (now when None).

    Returns
    -------
        RecordingResult

    Raises
    ------
        ExportInputError
            As in prepare_recording.
        ChannelGroupsError
            If channel_groups.json of the output folder cannot be read.
        OSError
            If a file cannot be written.
    """
    now = (now or datetime.datetime.now()).isoformat(timespec="seconds")
    log_path, exclusions_path, groups_path = (os.path.join(folder, name) for name in
                                              (LOG_FILENAME, EXCLUSIONS_FILENAME, profile.groups_filename))
    log = read_table(log_path, log_columns(profile))
    exclusions = read_table(exclusions_path, EXCLUSION_COLUMNS)
    study_id = study_id_for(filename, log)
    path = os.path.join(folder, study_id + profile.file_extension)

    prepared = prepare_recording(signals, checks, mapping, profile)
    result = RecordingResult(study_id, filename, STATUS_EXCLUDED, groups=prepared.groups,
                             problems=prepared.problems)
    groups = None
    if not prepared.excluded:
        groups = read_groups(groups_path, profile)
        conflicts = [(name, modality, other) for modality, names in prepared.groups.items() for name in names
                     for other, known in groups.items() if other != modality and name in known]
        for name, modality, other in conflicts:
            result.problems.append(Problem(
                "file", "", "CHANNEL_GROUP_CONFLICT", SEVERITY_EXCLUDED,
                f"{name} is in {modality} in the channel dictionary, but in {other} in {profile.groups_filename} of "
                "the output folder. Export to another output folder, or with the channel dictionary of the "
                "earlier exports."))

    if not prepared.excluded:
        attrs = {"study_id": study_id, "target_model": profile.name, "model_source": profile.source,
                 "model_source_commit": profile.source_commit, "sample_rate": float(profile.target_fs),
                 "resampling": profile.resampling, "normalization": profile.normalization,
                 "source_file": os.path.basename(filename.rstrip("/\\")), "source_system": source_system(filename),
                 "start_s": float(prepared.start_s), "export_version": export_version, "exported_at": now}
        profile.write(path, prepared.channels, attrs, profile)
        try:
            result.windows = profile.validate(path, profile, prepared.groups)
        except ValidationError as error:
            os.remove(path)
            result.problems.append(Problem("file", "", "VALIDATION_FAILED", SEVERITY_EXCLUDED,
                                           f"{error} The file was deleted."))
    if prepared.excluded:
        result.status = STATUS_EXCLUDED
        earlier = log[(log["source_file"] == filename) & (log["status"] != STATUS_EXCLUDED)]
        if len(earlier) and os.path.isfile(path):
            # Exported by an earlier run: that file does not describe the recording any more
            os.remove(path)
            result.removed = path
    else:
        result.path = path
        result.duration_s = prepared.n_samples / profile.target_fs
        result.status = STATUS_EXPORTED_WITH_WARNINGS if result.warnings or result.exclusions else STATUS_EXPORTED
        for modality, names in prepared.groups.items():
            known = groups.setdefault(modality, [])
            known.extend(name for name in names if name not in known)
        write_groups(groups, groups_path)

    result.row = _log_row(result, profile, export_version, now)
    log = log[log["source_file"] != filename]
    log = pd.concat([log, pd.DataFrame([result.row], columns=log.columns)], ignore_index=True)
    rows = [_exclusion_row(problem, study_id, profile) for problem in result.exclusions]
    exclusions = exclusions[exclusions["study_id"] != study_id]
    if rows:
        exclusions = pd.concat([exclusions, pd.DataFrame(rows, columns=exclusions.columns)], ignore_index=True)
    write_table(log, log_path)
    write_table(exclusions, exclusions_path)
    return result


def source_system(filename):
    """ The system of a PSG file, from its extension. """
    extension = os.path.splitext(filename)[1].lower()
    return _SOURCE_SYSTEMS.get(extension, extension.lstrip(".").upper())


def read_table(path, columns):
    """ A table of the output folder as text, with these columns (an empty table when the file does not exist). """
    if not os.path.isfile(path):
        return pd.DataFrame(columns=columns, dtype=str)
    table = pd.read_csv(path, sep="\t", dtype=str, keep_default_na=False, encoding="utf-8")
    return table.reindex(columns=columns, fill_value="")


def write_table(table, path):
    """ Writes a table of the output folder, first under a temporary name. """
    partial = path + PARTIAL_SUFFIX
    table.to_csv(partial, sep="\t", index=False, encoding="utf-8", lineterminator="\n")
    os.replace(partial, path)


def read_groups(path, profile):
    """ The channel groups of the output folder, {modality: [names]}, with every modality of the model. """
    groups = {}
    if os.path.isfile(path):
        try:
            with open(path, encoding="utf-8") as file:
                groups = json.load(file)
        except (OSError, ValueError) as error:
            raise ChannelGroupsError(f"{path} could not be read. {error}") from None
        if not (isinstance(groups, dict) and all(isinstance(names, list) and all(isinstance(n, str) for n in names)
                                                 for names in groups.values())):
            raise ChannelGroupsError(f"{path} is not a list of channel names by modality.")
    for modality in profile.modalities:
        groups.setdefault(modality, [])
    return groups


def write_groups(groups, path):
    """ Writes the channel groups as the model gives its own (indent of 4 spaces, UTF-8). """
    partial = path + PARTIAL_SUFFIX
    with open(partial, "w", encoding="utf-8", newline="\n") as file:
        json.dump(groups, file, indent=4, ensure_ascii=False)
        file.write("\n")
    os.replace(partial, path)


def _log_row(result, profile, export_version, now):
    problems = result.exclusions + result.warnings
    row = {"target_model": profile.name, "study_id": result.study_id, "source_file": result.source_file,
           "status": result.status, "reason_codes": ";".join(dict.fromkeys(p.code for p in problems)),
           "windows": str(result.windows) if result.path else "",
           "duration_s": f"{result.duration_s:.0f}" if result.path else "",
           "message": " ".join(p.sentence() for p in problems), "export_version": export_version, "exported_at": now}
    for modality in profile.modalities:
        row[modality] = ", ".join(result.groups.get(modality, []))
    return row


def _exclusion_row(problem, study_id, profile):
    return {"target_model": profile.name, "study_id": study_id, "level": problem.level, "channel": problem.channel,
            "reason_code": problem.code, "message": problem.message, "value": _text(problem.value),
            "threshold": _text(problem.threshold)}


def _rows(table, level):
    """ The rows of one level ("file", "channel", "modality") of a table of ChannelChecks or ApplyChannelMapping. """
    if not isinstance(table, pd.DataFrame) or "level" not in table.columns:
        return pd.DataFrame()
    return table[table["level"] == level]


def _issues(value):
    return [issue for issue in value if isinstance(issue, dict)] if isinstance(value, list) else []


def _problem(level, channel, issue):
    return Problem(level, channel, str(issue.get("code", "")), issue.get("severity", ""), str(issue.get("message", "")),
                   issue.get("value"), issue.get("threshold"))


def _groups(items, profile):
    return {modality: [label for label, m, _, _ in items if m == modality] for modality in profile.modalities}


def _dataset_names(labels, problems):
    """ The dataset name of each channel: its label, with "-" for "/" (a "/" makes a group in an HDF5 file). """
    taken = set(labels)
    names = []
    for label in labels:
        if "/" not in label:
            names.append(label)
            continue
        base = name = label.replace("/", "-")
        number = 1
        while name in taken:
            number += 1
            name = f"{base}_{number}"
        taken.add(name)
        names.append(name)
        # The same for every recording of a system: information, not a problem of the recording
        problems.append(Problem("channel", label, "NAME_CHANGED", SEVERITY_INFO,
                                f"Written as \"{name}\", since a \"/\" cannot be in the name of a dataset."))
    return names


def _standardized(values):
    sd = values.std()
    return abs(values.mean()) <= _STANDARDIZED_TOLERANCE and (sd == 0 or abs(sd - 1) <= _STANDARDIZED_TOLERANCE)


def _standardize(values):
    """ Minus the mean, divided by the standard deviation (only minus the mean when it is 0), as the model does. """
    sd = values.std()
    return values - values.mean() if sd == 0 else (values - values.mean()) / sd


def _number(value):
    try:
        number = float(value)
    except (TypeError, ValueError):
        return None
    return number if np.isfinite(number) else None


def _text(value):
    number = _number(value)
    if number is None:
        return "" if value is None or (isinstance(value, float) and not np.isfinite(value)) else str(value)
    return f"{number:g}"


def _duration(seconds):
    """ "7 h 32 min", "4 min 10 s", "12 s". """
    seconds = int(round(seconds))
    hours, rest = divmod(seconds, 3600)
    minutes, secs = divmod(rest, 60)
    if hours:
        return f"{hours} h {minutes} min"
    if minutes:
        return f"{minutes} min {secs} s" if secs else f"{minutes} min"
    return f"{secs} s"
