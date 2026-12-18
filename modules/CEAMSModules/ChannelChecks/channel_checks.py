"""
@ Valorisation Recherche HSCM, Societe en Commandite – 2026
See the file LICENCE for full license details.

    The checks of the channels of one recording, before they are used (the module ChannelChecks).

    Plain Python (numpy, pandas and, for the EDF header, pyEDFlib): no Qt and no Snooz import, so it is
    tested without the application. The signals only need the attributes of a SignalModel: channel, samples,
    sample_rate and start_time.

    The decisions of the artifact detections come first: a channel with an exclusion marker (the event
    art_snooz_channel that Detect Artifacts writes over a channel it excludes) is excluded.
    Then the checks, which do not depend on the kind of signal:
    - the parts of a discontinuous recording: the short gaps between its sections filled, and after a longer
      gap only the longest part kept (the recording was paused, for example while the participant went to the
      toilet);
    - missing values (NaN, Inf), the short runs filled: for every channel, since the resampling cannot use them;
    - flat parts and clipping: only for the channels that no artifact detection analysed (no event of its
      groups on the channel), such as the ECG, the EMG or the breathing, and only when the values change
      continuously (see STEP_REPEAT_SHARE);
    - a sample rate that is not a whole number;
    - for EDF files, the header: unit, inverted physical range, duplicate labels.
    The checks that need the kind of the signal (unit, range of the SpO2) belong to the channel mapping.
"""
import ast
import fnmatch
import os
import warnings

import numpy as np
import pandas as pd

# Settings and their defaults (the input parameters of the module)
DEFAULTS = {
    "flat_window_s": 30.0,      # length of the windows of the flat check, in seconds
    "flat_relative_sd": 0.01,   # a window is flat under this share of the SD of the active windows
    "flat_warn_above": 0.05,    # share of flat windows: warning above
    "flat_exclude_above": 0.5,  # share of flat windows: excluded above
    "clip_warn_above": 0.01,    # share of clipped samples: warning above
    "clip_exclude_above": 0.2,  # share of clipped samples: excluded above
    "nan_gap_limit_s": 1.0,     # longest run of missing values filled, in seconds
    "gap_fill_limit_s": 30.0,   # longest gap between two sections filled, in seconds (longer: the longest part kept)
    # Event groups, separated by commas, * for any text:
    # - exclusion markers: an event of these groups on a channel excludes it (Detect Artifacts writes
    #   art_snooz_channel, as group and name, over each channel it excludes);
    # - groups of the artifact detections: a channel with such events was analysed by a detection, which
    #   judges its flat parts (Flatline detector of Detect Artifacts) and its artifacts: no flat or clipping
    #   check there. Detect Artifacts (art_snooz*, art_noise, art_muscle, art_60Hz) and the oxygen saturation
    #   report (SpO2). Not every art_ group: art_inspector of EEG Inspector marks whole channels as non_brain.
    "exclusion_markers": "art_snooz_channel",
    "analysed_groups": "art_snooz*, art_noise, art_muscle, art_60Hz, SpO2",
}
SHARES = ("flat_relative_sd", "flat_warn_above", "flat_exclude_above", "clip_warn_above", "clip_exclude_above")
TEXTS = ("exclusion_markers", "analysed_groups")

# Statuses of a channel
USABLE, WARNING, EXCLUDED = "usable", "warning", "excluded"
INFO = "info"  # an issue that does not change the status
_RANK = {INFO: 0, USABLE: 0, WARNING: 1, EXCLUDED: 2}

# Reason codes of the checks (the vocabulary of the reports of the foundation model export)
FLATLINE = "FLATLINE"
CLIPPING = "CLIPPING"
NAN_RUN = "NAN_RUN"
DISCONTINUOUS = "DISCONTINUOUS"
NONINTEGER_FS = "NONINTEGER_FS"
ARTIFACT_HIGH = "ARTIFACT_HIGH"
INVERTED_RANGE = "INVERTED_RANGE"
DUPLICATE_LABEL = "DUPLICATE_LABEL"
REASON_CODES = (FLATLINE, CLIPPING, NAN_RUN, DISCONTINUOUS, NONINTEGER_FS, ARTIFACT_HIGH, INVERTED_RANGE,
                DUPLICATE_LABEL)

# Flat parts and clipping are judged only on the channels whose values change continuously. SpO2, heart rate,
# position or light change in steps and stay on one value for minutes, which is not a flat or clipped signal.
# A channel changes in steps when at least this share of its consecutive samples are equal (learn-nsrr01:
# SaO2 0.85, pulse 0.72, position 1.00; the EEG, EMG and breathing of 8 bits 0.14 to 0.21, its ECG 0.56)...
STEP_REPEAT_SHARE = 0.6
# ... or when it has fewer distinct values than this
MIN_DISTINCT_VALUES = 16
# The distinct values are counted on at most this many samples (a sample out of n)
_DISTINCT_SAMPLES = 200000
# Clipping of an EDF channel: its lowest or highest value is within this many digital steps of the header limit
_RAIL_STEPS = 2.5
# Percentile of the SD of the windows taken as the SD of the active signal (the flat check): a channel flat
# for up to 95% of the recording is still measured against its active part
_ACTIVE_PERCENTILE = 95

COLUMNS = ["channel", "level", "status", "reason_codes", "message", "sample_rate", "duration_s", "sd", "unit",
           "nan_fraction", "longest_nan_s", "flat_fraction", "clip_fraction", "analysed_by",
           "filled_gap_s", "distinct_values", "repeat_share", "issues"]


class ParameterError(ValueError):
    """ A setting of the checks that cannot be used. """


def read_parameters(parameters):
    """ The settings of the checks: the defaults, changed by parameters.

    Parameters
    ----------
        parameters: dict, its text (as saved in a process), or empty
            Only the keys of DEFAULTS.

    Returns
    -------
        dict, every key of DEFAULTS

    Raises
    ------
        ParameterError
    """
    values = dict(DEFAULTS)
    if parameters is None or (isinstance(parameters, str) and parameters.strip() == ""):
        return values
    if isinstance(parameters, str):
        try:
            parameters = ast.literal_eval(parameters)
        except (ValueError, SyntaxError):
            raise ParameterError("The settings of the channel checks cannot be read.") from None
    if not isinstance(parameters, dict):
        raise ParameterError("The settings of the channel checks must be a dictionary.")
    unknown = sorted(set(parameters) - set(DEFAULTS))
    if unknown:
        raise ParameterError(f"Unknown settings of the channel checks: {', '.join(map(str, unknown))}.")
    values.update(parameters)
    for key, value in values.items():
        if key in TEXTS:
            if not isinstance(value, str):
                raise ParameterError(f"{key} must be a text.")
            continue
        try:
            values[key] = float(value)
        except (TypeError, ValueError):
            raise ParameterError(f"{key} must be a number.") from None
        if values[key] < 0 or (key in SHARES and values[key] > 1):
            raise ParameterError(f"{key} must be {'between 0 and 1' if key in SHARES else 'positive'}.")
    if values["flat_window_s"] <= 0:
        raise ParameterError("flat_window_s must be above 0.")
    if values["flat_warn_above"] > values["flat_exclude_above"] or \
            values["clip_warn_above"] > values["clip_exclude_above"]:
        raise ParameterError("A warning threshold must not be above its exclusion threshold.")
    return values


# ---------------------------------------------------------------- results
class CheckedChannel:
    """ One channel after the checks: its continuous samples (repaired when possible) and its issues. """

    def __init__(self, channel, sample_rate, start_time, samples, segments):
        self.channel = channel
        self.sample_rate = sample_rate
        self.start_time = start_time
        self.samples = samples
        self.segments = segments    # the signals given for this channel, in time order
        self.changed = False        # the samples differ from the given ones (filled values, merged sections)
        self.issues = []            # dict(code, severity, value, threshold, message)
        self.notes = []             # sentences without a reason code (values filled...)
        self.metrics = {}

    def add(self, code, severity, message, value=None, threshold=None):
        self.issues.append({"code": code, "severity": severity, "value": value, "threshold": threshold,
                            "message": message})

    @property
    def status(self):
        rank = max([_RANK[i["severity"]] for i in self.issues], default=0)
        return {0: USABLE, 1: WARNING, 2: EXCLUDED}[rank]

    @property
    def duration(self):
        return len(self.samples) / self.sample_rate


def _percent(share):
    return f"{100 * share:.0f}%" if share >= 0.01 or share == 0 else f"{100 * share:.2g}%"


def _seconds(value):
    if value < 60:
        return f"{value:.1f} s"
    minutes, seconds = divmod(int(round(value)), 60)
    return f"{minutes} min {seconds} s" if minutes < 60 else f"{minutes // 60} h {minutes % 60} min"


def _runs(mask):
    """ Start and length of each run of True in mask. """
    if not mask.any():
        return np.empty(0, int), np.empty(0, int)
    padded = np.concatenate(([False], mask, [False]))
    edges = np.flatnonzero(padded[1:] != padded[:-1])
    starts, ends = edges[0::2], edges[1::2]
    return starts, ends - starts


# ---------------------------------------------------------------- parts of a recording, sections of a channel
def recording_parts(signals, gap_limit_s):
    """ The parts of a recording: the time spans with samples in at least one channel, separated by gaps longer
    than gap_limit_s (the recording was paused). A gap of a single channel is not a gap of the recording.

    Returns
    -------
        list of [start s, end s], in time order (empty without signals)
    """
    spans = sorted((s.start_time, s.start_time + len(s.samples) / s.sample_rate) for s in signals)
    parts = []
    for start, end in spans:
        if parts and start - parts[-1][1] <= gap_limit_s:
            parts[-1][1] = max(parts[-1][1], end)
        else:
            parts.append([start, end])
    return parts


def _longest_part(parts, gap_limit_s):
    """ The part kept (the longest one, the first of equal ones) and the row of the file when there are several
    parts. """
    if not parts:
        return None, None
    kept = max(parts, key=lambda part: part[1] - part[0])
    if len(parts) == 1:
        return kept, None
    gaps = [after[0] - before[1] for before, after in zip(parts, parts[1:])]
    left_out = sum(end - start for start, end in parts) - (kept[1] - kept[0])
    separated = f"separated by a gap of {_seconds(gaps[0])}" if len(gaps) == 1 else \
        f"separated by gaps of up to {_seconds(max(gaps))}"
    where = "the first one" if kept is parts[0] else \
        f"starting {_seconds(kept[0] - parts[0][0])} after the start of the recording"
    message = f"The recording has {len(parts)} parts, {separated} (gaps up to {_seconds(gap_limit_s)} are " \
              f"filled). Only the longest part is kept, {_seconds(kept[1] - kept[0])}, {where}. " \
              f"{_seconds(left_out)} of recording left out."
    return kept, _file_row(DISCONTINUOUS, WARNING, message, max(gaps), gap_limit_s)


def _merge_segments(channel, segments, gap_limit_s):
    """ The sections of a channel as one signal: the gaps up to gap_limit_s filled by a straight line, the
    longer ones with NaN (missing values of this channel, since the sections are those of one part of the
    recording). Returns the samples and the gaps (start s, length s, filled). """
    fs = segments[0].sample_rate
    parts, gaps = [], []
    end_time = None
    for segment in segments:
        samples = np.asarray(segment.samples, dtype=float)
        if end_time is not None:
            gap = segment.start_time - end_time
            n_gap = int(round(gap * fs))
            if n_gap < 0:  # overlap: the samples already given are kept
                samples = samples[-n_gap:]
            elif n_gap > 0:
                filled = gap <= gap_limit_s
                previous, following = parts[-1][-1] if len(parts[-1]) else np.nan, \
                    samples[0] if len(samples) else np.nan
                if filled:
                    line = np.linspace(previous, following, n_gap + 2)[1:-1]
                else:
                    line = np.full(n_gap, np.nan)
                parts.append(line)
                gaps.append((end_time, gap, filled))
        parts.append(samples)
        end_time = segment.start_time + len(segment.samples) / fs
    return np.concatenate(parts) if len(parts) > 1 else parts[0], gaps


# ---------------------------------------------------------------- checks of one channel
def _check_missing(checked, limit_s):
    """ Missing values (NaN, Inf): the runs up to limit_s are filled by straight lines, a longer run excludes
    the channel. A long gap of this channel alone (the other channels go on) counts as missing values. """
    x = checked.samples
    fs = checked.sample_rate
    missing = ~np.isfinite(x)
    checked.metrics["_all_finite"] = not missing.any()
    checked.metrics["nan_fraction"] = float(missing.mean()) if len(x) else 0.0
    checked.metrics["longest_nan_s"] = 0.0
    if not missing.any():
        return
    starts, lengths = _runs(missing)
    longest = lengths.max() / fs
    checked.metrics["longest_nan_s"] = float(longest)
    if missing.all() or not np.isfinite(x).any():
        checked.add(NAN_RUN, EXCLUDED, "No valid sample.", value=float(longest), threshold=limit_s)
        return
    if longest > limit_s:
        checked.add(NAN_RUN, EXCLUDED, f"Missing values over {_seconds(longest)} in a row "
                    f"(the limit is {_seconds(limit_s)}).", value=float(longest), threshold=limit_s)
        return
    valid = np.flatnonzero(np.isfinite(x))
    repaired = x.copy() if not checked.changed else x
    holes = np.flatnonzero(missing)
    repaired[holes] = np.interp(holes, valid, x[valid])
    checked.samples, checked.changed = repaired, True
    checked.metrics["_all_finite"] = bool(np.isfinite(repaired).all())
    checked.notes.append(f"{missing.sum()} missing values filled (the longest run {_seconds(longest)}).")


def _finite(checked):
    """ The finite samples (the samples themselves when they are all finite: no copy). """
    x = checked.samples
    return x if checked.metrics["_all_finite"] else x[np.isfinite(x)]


def _measure_steps(checked):
    """ Distinct values (counted on a sample out of n) and share of consecutive samples that are equal. """
    x = checked.samples
    part = x[::max(1, len(x) // _DISTINCT_SAMPLES)]
    part = part[np.isfinite(part)]
    checked.metrics["distinct_values"] = int(len(np.unique(part)))
    checked.metrics["repeat_share"] = float(np.count_nonzero(x[1:] == x[:-1]) / (len(x) - 1)) if len(x) > 1 else 1.0


def _changes_continuously(checked):
    return checked.metrics["repeat_share"] < STEP_REPEAT_SHARE and \
        checked.metrics["distinct_values"] >= MIN_DISTINCT_VALUES


def _measure_sd(checked):
    finite = _finite(checked)
    checked.metrics["sd"] = float(np.std(finite)) if len(finite) else 0.0


def _judge_flat(checked, share, values):
    """ A warning or an exclusion for a share of flat windows (1 for a channel flat over the whole recording). """
    where = "the whole recording" if share == 1 else f"{_percent(share)} of the recording"
    if share > values["flat_exclude_above"]:
        checked.add(FLATLINE, EXCLUDED, f"Flat for {where} (more than {_percent(values['flat_exclude_above'])}).",
                    share, values["flat_exclude_above"])
    elif share > values["flat_warn_above"]:
        checked.add(FLATLINE, WARNING, f"Flat for {where}.", share, values["flat_warn_above"])


def _check_flat(checked, values):
    """ Windows whose SD is under a share of the SD of the active windows (or 0). """
    x = checked.samples
    fs = checked.sample_rate
    checked.metrics["flat_fraction"] = np.nan
    if not np.isfinite(x).any():
        return
    if checked.metrics["sd"] == 0:
        checked.metrics["flat_fraction"] = 1.0
        _judge_flat(checked, 1.0, values)
        return
    if not _changes_continuously(checked):
        return
    window = max(2, int(round(values["flat_window_s"] * fs)))
    n_windows = len(x) // window
    if n_windows == 0:
        return
    windows = x[:n_windows * window].reshape(n_windows, window)
    if checked.metrics["_all_finite"]:
        window_sd = np.std(windows, axis=1)
    else:
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", RuntimeWarning)  # a window of missing values only (a gap)
            window_sd = np.nanstd(windows, axis=1)
    window_sd = window_sd[np.isfinite(window_sd)]
    if len(window_sd) == 0:
        return
    active = np.percentile(window_sd, _ACTIVE_PERCENTILE)
    flat = (window_sd == 0) | (window_sd <= values["flat_relative_sd"] * active)
    share = float(flat.mean())
    checked.metrics["flat_fraction"] = share
    _judge_flat(checked, share, values)


def _check_clipping(checked, values, header):
    """ Share of the samples at the limits of the physical range of the EDF header, or else at the lowest or
    highest value of the channel. """
    checked.metrics["clip_fraction"] = np.nan
    # A signal that changes in steps (an SpO2 of 100% with a header range of 0 to 100) is not clipped
    if checked.metrics["sd"] == 0 or not _changes_continuously(checked):
        return
    finite = _finite(checked)
    if len(finite) == 0:
        return
    lowest, highest = finite.min(), finite.max()
    if header is not None and header["physical_max"] != header["physical_min"]:
        # The samples at the lowest or highest value of the channel, when this value is at the limit of the
        # header (within a few steps: the 8-bit channels of learn-nsrr01 stop at -127, one step above -128)
        low, high = sorted((header["physical_min"], header["physical_max"]))
        step = (high - low) / (abs(header["digital_max"] - header["digital_min"]) or 1)
        at_low = lowest <= low + _RAIL_STEPS * step
        at_high = highest >= high - _RAIL_STEPS * step
        clipped = ((finite == lowest) & at_low) | ((finite == highest) & at_high)
        where = "at the limits of the physical range of the header"
    else:
        clipped = (finite == lowest) | (finite == highest)
        where = "at the lowest or highest value of the channel"
    share = float(clipped.mean())
    checked.metrics["clip_fraction"] = share
    if share > values["clip_exclude_above"]:
        checked.add(CLIPPING, EXCLUDED, f"{_percent(share)} of the samples are {where} "
                    f"(more than {_percent(values['clip_exclude_above'])}).", share, values["clip_exclude_above"])
    elif share > values["clip_warn_above"]:
        checked.add(CLIPPING, WARNING, f"{_percent(share)} of the samples are {where}.", share,
                    values["clip_warn_above"])


def _patterns(text):
    return [p.strip() for p in text.split(",") if p.strip()]


def event_channels(channels):
    """ The channels of an event: a list, or a text of one channel or of channels separated by commas. """
    if isinstance(channels, str):
        text = channels.strip()
        if text.startswith("["):
            try:
                channels = ast.literal_eval(text)
            except (ValueError, SyntaxError):
                return []
        else:
            return [c.strip() for c in text.split(",") if c.strip()]
    if isinstance(channels, (list, tuple)):
        return [c.strip() for c in channels if isinstance(c, str) and c.strip()]
    return []


def groups_by_channel(events, patterns):
    """ For each channel named by an event of the groups (patterns, * for any text), the groups found. The
    events without a channel are left out: they do not tell which channel a detection analysed or excluded. """
    found = {}
    if not isinstance(events, pd.DataFrame) or len(events) == 0 or not patterns or \
            not {"group", "channels"}.issubset(events.columns):
        return found
    for group, channels in zip(events["group"].astype(str), events["channels"]):
        if any(fnmatch.fnmatchcase(group, pattern) for pattern in patterns):
            for channel in event_channels(channels):
                found.setdefault(channel, set()).add(group)
    return found


def _check_header(checked, header, duplicates):
    if header is None:
        checked.metrics["unit"] = ""
        return
    checked.metrics["unit"] = header.get("dimension", "")
    if header["physical_min"] > header["physical_max"]:
        checked.add(INVERTED_RANGE, WARNING, f"The physical minimum of the header ({header['physical_min']:g}) is "
                    f"above its maximum ({header['physical_max']:g}).")
    if duplicates > 1:
        checked.add(DUPLICATE_LABEL, WARNING, f"{duplicates} channels of the file have this label. "
                    "Only the first one is read.", value=duplicates)


# ---------------------------------------------------------------- recording
def edf_header(filename):
    """ The signal headers of an EDF file by label (the first one of a label) and the count of each label, or
    (None, None) when the file is not an EDF file or its header cannot be read. """
    if not isinstance(filename, str) or os.path.splitext(filename)[1].lower() != ".edf":
        return None, None
    try:
        import pyedflib
        signal_headers = pyedflib.highlevel.read_edf_header(filename, read_annotations=False)["SignalHeaders"]
    except Exception:
        return None, None
    headers, counts = {}, {}
    for header in signal_headers:
        headers.setdefault(header["label"], header)
        counts[header["label"]] = counts.get(header["label"], 0) + 1
    return headers, counts


def check_recording(signals, parameters=None, filename=None, events=None):
    """ Checks the channels of one recording.

    Parameters
    ----------
        signals: list of SignalModel (or objects with channel, samples, sample_rate and start_time)
            Several sections of a channel (a discontinuous recording) are merged. When gaps longer than the gap
            limit split the recording into parts, only the sections of the longest part are kept.
        parameters: dict, its text or empty
            The settings (see DEFAULTS).
        filename: str
            The recording: its header is read when it is an EDF file.
        events: pandas.DataFrame
            The events of the recording (group, name, start_sec, duration_sec, channels): the exclusion
            markers and the events of the artifact detections.

    Returns
    -------
        list of CheckedChannel, in the order of the channels
        pandas.DataFrame, one row per channel and one per issue of the file (columns COLUMNS)
    """
    values = read_parameters(parameters)
    by_channel = {}
    for signal in signals:
        by_channel.setdefault(signal.channel, []).append(signal)
    headers, counts = edf_header(filename)
    marked = groups_by_channel(events, _patterns(values["exclusion_markers"]))
    analysed = groups_by_channel(events, _patterns(values["analysed_groups"]))

    checked_channels, file_rows = [], []
    kept, part_row = _longest_part(recording_parts(signals, values["gap_fill_limit_s"]), values["gap_fill_limit_s"])
    if part_row is not None:
        file_rows.append(part_row)
    for channel, segments in by_channel.items():
        segments = sorted(segments, key=lambda s: s.start_time)
        fs = segments[0].sample_rate
        if part_row is not None:
            in_part = [s for s in segments if kept[0] <= s.start_time <= kept[1]]
            if not in_part:
                # No sample of this channel in the part kept: excluded, nothing else to check
                checked = CheckedChannel(channel, fs, kept[0], np.empty(0), segments[:1])
                checked.changed = True
                checked.add(DISCONTINUOUS, EXCLUDED, "No sample in the part of the recording that is kept.")
                checked_channels.append(checked)
                continue
            segments = in_part
        if len(segments) == 1:
            samples, gaps = np.asarray(segments[0].samples, dtype=float), []
        else:
            samples, gaps = _merge_segments(channel, segments, values["gap_fill_limit_s"])
        checked = CheckedChannel(channel, fs, segments[0].start_time, samples, segments)
        checked.changed = len(segments) > 1
        filled_s = sum(length for _, length, filled in gaps if filled)
        checked.metrics["filled_gap_s"] = float(filled_s)
        if filled_s > 0:
            checked.notes.append(f"Gaps of {_seconds(filled_s)} in total filled between {len(segments)} sections.")
        if abs(fs - round(fs)) > 1e-9:
            checked.add(NONINTEGER_FS, INFO, f"Sample rate {fs:g} Hz, not a whole number.", value=fs)

        # The decision of an artifact detection first: its marker excludes the channel
        markers = sorted(marked.get(channel, ()))
        detections = sorted(set(analysed.get(channel, ())) | set(markers))
        checked.metrics["analysed_by"] = ", ".join(detections)
        if markers:
            checked.add(ARTIFACT_HIGH, EXCLUDED, f"Excluded by an artifact detection ({', '.join(markers)}).")

        header = headers.get(channel) if headers is not None else None
        _check_header(checked, header, counts.get(channel, 0) if counts is not None else 0)
        _check_missing(checked, values["nan_gap_limit_s"])
        _measure_steps(checked)
        _measure_sd(checked)
        checked.metrics["flat_fraction"] = checked.metrics["clip_fraction"] = np.nan
        if detections:
            # The artifact detection judges the flat parts (its flatline detector) and the artifacts
            if not markers:
                checked.notes.append("Flat parts and clipping left to the artifact detection "
                                     f"({', '.join(detections)}).")
        else:
            _check_flat(checked, values)
            _check_clipping(checked, values, header)
            if not _changes_continuously(checked) and checked.metrics["sd"] > 0:
                checked.notes.append("Flat parts and clipping not checked. The values change in steps, as for SpO2 "
                                     "or a heart rate.")
        checked_channels.append(checked)

    if headers is None:
        file_rows.append(_file_row("", INFO, "The header (unit, physical range, duplicate labels) is checked only "
                                   "for EDF files."))
    rows = [_channel_row(c) for c in checked_channels] + file_rows
    return checked_channels, pd.DataFrame(rows, columns=COLUMNS)


def _channel_row(checked):
    m = checked.metrics
    codes = list(dict.fromkeys(i["code"] for i in checked.issues))
    message = " ".join([i["message"] for i in checked.issues] + checked.notes)
    return {"channel": checked.channel, "level": "channel", "status": checked.status, "reason_codes": ";".join(codes),
            "message": message, "sample_rate": checked.sample_rate, "duration_s": checked.duration,
            "sd": m.get("sd", np.nan), "unit": m.get("unit", ""), "nan_fraction": m.get("nan_fraction", np.nan),
            "longest_nan_s": m.get("longest_nan_s", np.nan), "flat_fraction": m.get("flat_fraction", np.nan),
            "clip_fraction": m.get("clip_fraction", np.nan), "analysed_by": m.get("analysed_by", ""),
            "filled_gap_s": m.get("filled_gap_s", 0.0), "distinct_values": m.get("distinct_values", 0),
            "repeat_share": m.get("repeat_share", np.nan), "issues": list(checked.issues)}


def _file_row(code, severity, message, value=None, threshold=None):
    status = {INFO: USABLE}.get(severity, severity)
    issues = [{"code": code, "severity": severity, "value": value, "threshold": threshold, "message": message}] \
        if code else []
    return {"channel": "", "level": "file", "status": status, "reason_codes": code, "message": message,
            "sample_rate": np.nan, "duration_s": np.nan, "sd": np.nan, "unit": "", "nan_fraction": np.nan,
            "longest_nan_s": np.nan, "flat_fraction": np.nan, "clip_fraction": np.nan, "analysed_by": "",
            "filled_gap_s": np.nan, "distinct_values": np.nan, "repeat_share": np.nan, "issues": issues}
