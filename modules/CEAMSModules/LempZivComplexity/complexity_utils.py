"""
@ Valorisation Recherche HSCM, Societe en Commandite – 2025
See the file LICENCE for full license details.

complexity_utils
----------------
Functions shared by the complexity modules (LempZivComplexity and
StatisticalComplexity), so both modules analyse the same epochs and write
their results the same way :

    - check the epochs and the events received from Epoch Signal,
    - reject the epochs contaminated by artefacts,
    - find the channels that are flat during an epoch,
    - summarize a measure over the epochs, ignoring the excluded values,
    - label each epoch with the event (sleep stage or annotation) it falls into,
    - identify the recording in the output files,
    - append the recording to the cohort report, after checking that the
      columns of an existing report match the columns of the module,
    - write the detailed tables of the recording.

The functions receive the module (node) to raise the exceptions with its
identifier and to write in its log.
"""

import os

import numpy as np
import pandas as pd

from commons.NodeInputException import NodeInputException
from commons.NodeRuntimeException import NodeRuntimeException

# Folder created next to the cohort report to hold the detailed tables.
DETAILS_FOLDER_NAME = 'complexity_details'

# A channel is flat during an epoch when it varies at least 1000 times less
# than the typical variation of the recording (see flat_channel_mask).
FLAT_RELATIVE_TOLERANCE = 1e-3


def to_bool(value):
    """ Convert the export flag received from the interface ('True', 'False', 1, ...). """
    if isinstance(value, str):
        return value.strip().lower() in ('true', '1', 'yes')
    return bool(value)


# -----------------------------------------------------------------------------
# Inputs of the module
# -----------------------------------------------------------------------------
def check_events(node, events):
    """
    Return the events as a DataFrame, an empty one when there is no event.

    No event is a valid situation, the unscored recording has none.
    """
    if events is None:
        return pd.DataFrame()
    if not isinstance(events, pd.DataFrame):
        raise NodeInputException(
            node.identifier, 'events',
            'Events must be a pandas DataFrame.'
        )
    return events


def stack_epochs(node, epochs, module_name):
    """
    Check the epochs of all the channels and stack them in a single array.

    The checks on the epochs and on the sampling frequency depend on the
    recording, they raise a NodeRuntimeException : the tool skips this
    recording and continues with the next one of the cohort. A
    NodeInputException would stop the analysis of all the recordings.

    Return (windowed_signal, sample_rate, channel_names) where windowed_signal
    is (n_epochs, n_channels, n_samples), the channels are in the order of the
    epochs list.
    """
    if not epochs or len(epochs) == 0:
        raise NodeRuntimeException(
            node.identifier, 'epochs',
            f'No epochs provided to {module_name}.'
        )

    # The complexity is computed on all channels at once, they must share
    # the same time base.
    fs_list = [float(e.sample_rate) for e in epochs]
    fs = fs_list[0]
    if not all(np.isclose(f, fs, rtol=0.0, atol=1e-9) for f in fs_list):
        per_channel_fs = ', '.join(
            f'{e.channel}: {f:g} Hz' for e, f in zip(epochs, fs_list))
        raise NodeRuntimeException(
            node.identifier, 'epochs',
            'All selected channels of a recording must share the same '
            f'sampling frequency. Got {per_channel_fs}. '
            'Select channels recorded at the same sampling frequency.'
        )

    shapes = [np.asarray(e.samples).shape for e in epochs]
    if not all(len(s) == 2 for s in shapes):
        raise NodeRuntimeException(
            node.identifier, 'epochs',
            f'Each EpochModel.samples must be 2D (W, T); got shapes: {shapes}'
        )
    n_epochs_total, n_samples = shapes[0]
    if any(s != (n_epochs_total, n_samples) for s in shapes):
        raise NodeRuntimeException(
            node.identifier, 'epochs',
            'All channels must have identical epoch count and epoch length. '
            f'Got shapes: {shapes}'
        )
    if n_samples < 2:
        raise NodeInputException(
            node.identifier, 'epochs',
            f'Epoch length (T) must be >= 2 samples; got {n_samples}.'
        )

    windowed_signal = np.stack([e.samples for e in epochs], axis=1)
    channel_names = [e.channel for e in epochs]
    return windowed_signal, fs, channel_names


def flat_channel_mask(windowed_signal):
    """
    Return a (n_epochs, n_channels) mask, True where the channel is flat
    during the epoch.

    A flat channel is a technical problem (disconnected electrode, saturated
    amplifier, gap filled with a constant), it holds no brain activity. Its
    complexity is not a measure of the brain : the ordinal patterns of a
    constant signal are only defined by the rule used for the ties
    (permutation entropy and statistical complexity of 0), and its Lempel-Ziv
    complexity depends on the rounding errors of the detrending. The flat
    channels are therefore excluded instead of being computed.

    A channel is flat when its variation during the epoch (peak to peak) is
    at least 1 / FLAT_RELATIVE_TOLERANCE times smaller than the typical
    variation of the recording (95th percentile of the peak to peak of all
    the epochs and channels). An exact test (peak to peak = 0) is not enough :
    the resampling of a constant signal (Resample module) leaves rounding
    errors and a small ringing. The test does not depend on the unit of the
    signal (V, mV or uV). On real EEG (sleep and anesthesia recordings), the
    quietest epoch varies at least 6 % of the typical variation, 60 times more
    than the tolerance; a resampled constant varies less than 1e-4 of it.
    A recording where all the channels are flat can only be detected when
    the channels are exactly constant. NaN epochs are never flat.
    """
    peak_to_peak = np.ptp(windowed_signal, axis=2)
    finite = peak_to_peak[np.isfinite(peak_to_peak)]
    scale = np.percentile(finite, 95) if finite.size else 0.0
    return peak_to_peak <= FLAT_RELATIVE_TOLERANCE * scale


def valid_epoch_mask(node, windowed_signal, reject_if_any_channel_flat=False,
                     channel_names=None):
    """
    Return the signal (Inf replaced by NaN), the mask of the epochs to analyse
    and the (n_epochs, n_channels) mask of the flat channels (flat_channel_mask).

    An epoch is rejected as soon as one channel holds a NaN, which is the
    value written by Reset Signal Artefact on the excluded events, or when all
    its channels are flat (no information).

    reject_if_any_channel_flat
        False : an epoch where only some channels are flat is kept, the
            measures computed channel by channel exclude the flat channels of
            this epoch (see flat_channel_mask).
        True : an epoch is rejected as soon as one channel is flat. Used by
            the measures that combine all the channels into a single value
            (joint and concat Lempel-Ziv), a channel can not be left out of a
            single epoch without changing the measure.
    channel_names
        Used to name the flat channels in the error raised when all the
        epochs are rejected.
    """
    # Inf is treated as NaN, both mean that the sample is unusable.
    if not np.isfinite(windowed_signal).all():
        windowed_signal = windowed_signal.copy()
        windowed_signal[~np.isfinite(windowed_signal)] = np.nan

    nan_epoch_mask = np.isnan(windowed_signal).any(axis=(1, 2))
    flat_mask = flat_channel_mask(windowed_signal)
    if reject_if_any_channel_flat:
        flat_epoch_mask = flat_mask.any(axis=1)
    else:
        flat_epoch_mask = flat_mask.all(axis=1)
    valid_epochs = (~nan_epoch_mask) & (~flat_epoch_mask)

    if not valid_epochs.any():
        message = 'All epochs were rejected (NaN/Inf or flat signal). Nothing to compute.'
        if reject_if_any_channel_flat and channel_names is not None:
            flat_channels = [name for name, flat in zip(channel_names, flat_mask.any(axis=0)) if flat]
            if flat_channels:
                message += (
                    f' Flat channel(s) : {", ".join(flat_channels)}. This mode combines all '
                    'the channels, an epoch is rejected as soon as one channel is flat : '
                    'remove the flat channels or use the univariate mode.')
        raise NodeRuntimeException(node.identifier, 'ArtifactRemoval', message)
    return windowed_signal, valid_epochs, flat_mask


def log_flat_channels(node, module_name, channel_names, flat_mask):
    """
    Write a warning in the log for each channel that is flat in some of the
    analysed epochs, flat_mask is (n_epochs_kept, n_channels).

    Return the number of flat epochs of each channel.
    """
    n_epochs = flat_mask.shape[0]
    n_flat = flat_mask.sum(axis=0).astype(int)
    for channel, count in zip(channel_names, n_flat):
        if count == 0:
            continue
        if count == n_epochs:
            message = (f'WARNING: the channel {channel} is flat in all the analysed '
                       'epochs, no value is computed for this channel.')
        else:
            message = (f'WARNING: the channel {channel} is flat in {count} of the '
                       f'{n_epochs} analysed epochs, these epochs are excluded for '
                       'this channel.')
        print(f'[{module_name}] {message}', flush=True)
        node._log_manager.log(node.identifier, message)
    return n_flat


def summary_statistics(values, suffix):
    """
    Return the average, std, median, min and max of a measure over the
    analysed epochs. The excluded values (NaN, flat channel) are ignored, all
    the statistics are NaN when no value is left.
    """
    values = np.asarray(values, dtype=np.float64)
    values = values[~np.isnan(values)]
    if values.size == 0:
        return {f'{name}_{suffix}': np.nan
                for name in ('average', 'std', 'median', 'min', 'max')}
    return {
        f'average_{suffix}': float(np.mean(values)),
        f'std_{suffix}': float(np.std(values)),
        f'median_{suffix}': float(np.median(values)),
        f'min_{suffix}': float(np.min(values)),
        f'max_{suffix}': float(np.max(values)),
    }


def average_per_channel(per_epoch_per_channel):
    """
    Return the mean over the epochs of each channel of a (n_epochs,
    n_channels) array, ignoring the excluded values (NaN when no value is left).
    """
    values = np.asarray(per_epoch_per_channel, dtype=np.float64)
    n_values = np.sum(~np.isnan(values), axis=0)
    total = np.nansum(values, axis=0)
    with np.errstate(invalid='ignore', divide='ignore'):
        return np.where(n_values > 0, total / np.maximum(n_values, 1), np.nan)


# -----------------------------------------------------------------------------
# Description of the epochs and of the recording
# -----------------------------------------------------------------------------
def subject_base(subject_info, recording_path, default_name):
    """
    Return the recording name used as a prefix for the output files.

    The PSG Reader already provides the filename without path and extension.
    The recording path is the fallback when the module is used without reader.
    """
    if isinstance(subject_info, dict) and subject_info.get('filename'):
        return str(subject_info['filename'])
    if recording_path and str(recording_path).strip():
        return os.path.splitext(os.path.basename(str(recording_path).strip()))[0]
    return default_name


def subject_columns(subject_info, recording_path, default_name):
    """
    Return the columns identifying the recording in every output file.

    The same first columns as the PSA compilation files are used, so the
    results of many recordings can be appended into a single table.
    """
    identifier = ''
    if isinstance(subject_info, dict):
        for key in ('id1', 'id2'):
            value = subject_info.get(key)
            if value is not None and str(value).strip():
                identifier = str(value).strip()
                break
    return {
        'filename': subject_base(subject_info, recording_path, default_name),
        'id1': identifier,
    }


def epoch_time_vectors(epochs, n_epochs):
    """
    Return the start and the end time (sec) of every epoch of the recording.

    The Epoch Signal module stores those times in each EpochModel, they are
    identical for all channels, the first channel is therefore enough. NaN is
    returned when the times are not available, the output files then only
    hold the epoch index.
    """
    start_sec = np.full(n_epochs, np.nan, dtype=np.float64)
    end_sec = np.full(n_epochs, np.nan, dtype=np.float64)
    start_list = getattr(epochs[0], 'start_time', None)
    end_list = getattr(epochs[0], 'end_time', None)
    if start_list is not None and len(start_list) == n_epochs:
        start_sec = np.asarray(start_list, dtype=np.float64)
    if end_list is not None and len(end_list) == n_epochs:
        end_sec = np.asarray(end_list, dtype=np.float64)
    return start_sec, end_sec


def label_epochs(events, start_sec, end_sec):
    """
    Return the group and the name of the event covering each epoch.

    The events are the ones used to select the data : the sleep stages for the
    sleep stage scope and the annotations for the annotation scope. Labelling
    each epoch allows the user to know which stage or annotation the
    complexity value comes from. An empty label means that no event covers
    the epoch, which happens on the unscored recording.
    """
    n_epochs = len(start_sec)
    group = np.full(n_epochs, '', dtype=object)
    name = np.full(n_epochs, '', dtype=object)

    if not isinstance(events, pd.DataFrame) or events.empty:
        return group, name
    if not {'start_sec', 'duration_sec'}.issubset(events.columns):
        return group, name

    event_start = events['start_sec'].to_numpy(dtype=np.float64)
    event_end = event_start + events['duration_sec'].to_numpy(dtype=np.float64)
    groups = events['group'].to_numpy() if 'group' in events.columns else None
    names = events['name'].to_numpy() if 'name' in events.columns else None

    for i_epoch in range(n_epochs):
        start = start_sec[i_epoch]
        if not np.isfinite(start):
            continue
        end = end_sec[i_epoch]
        # The middle of the epoch identifies the event without ambiguity when
        # the epochs overlap the border of two consecutive events.
        middle = (start + end) / 2.0 if np.isfinite(end) else start
        covering = np.flatnonzero((event_start <= middle) & (middle < event_end))
        if covering.size == 0:
            continue
        i_event = covering[0]
        if groups is not None:
            group[i_epoch] = str(groups[i_event])
        if names is not None:
            name[i_epoch] = str(names[i_event])
    return group, name


# -----------------------------------------------------------------------------
# Output files
# -----------------------------------------------------------------------------
def append_to_cohort_report(node, cohort_filename, report_df, write_doc_file):
    """
    Append the lines of the recording at the end of the cohort report.

    Same logic as the PSA report : the header is written only when the
    file does not exist yet, then each recording adds its lines. The
    "_info" file describing the columns is created with the report
    (write_doc_file(path) writes it).

    The complexity modules write different columns, the lines are only added
    to an existing report when its columns are the columns of the module
    (same check as SlowWavesDetails). Otherwise the recording would be added
    under the columns of another measure.

    Return the list of the files written.
    """
    written = []
    folder = os.path.dirname(cohort_filename)
    if folder and not os.path.isdir(folder):
        raise NodeRuntimeException(
            node.identifier, 'cohort_filename',
            f'The folder of the cohort report does not exist : {folder}')

    # An empty file (created by the user) is filled as a new report.
    write_header = (not os.path.exists(cohort_filename)) \
        or os.path.getsize(cohort_filename) == 0
    if not write_header:
        try:
            existing_header = pd.read_csv(
                cohort_filename, sep='\t', nrows=0, encoding='utf_8').columns.tolist()
        except Exception:
            raise NodeRuntimeException(
                node.identifier, 'cohort_filename',
                f'ERROR : Snooz can not read the file {cohort_filename}. '
                'Check if the drive is accessible and ensure the file is not already open.')
        if existing_header != list(report_df.columns):
            raise NodeRuntimeException(
                node.identifier, 'cohort_filename',
                f'Snooz can not add {report_df["filename"].iloc[0]} to {cohort_filename} : '
                'the columns of this file do not match the columns of this report. '
                'The file was probably created by another complexity measure. '
                'Choose another cohort file.')

    try:
        report_df.to_csv(path_or_buf=cohort_filename, sep='\t',
            index=False, mode='a', header=write_header, encoding='utf_8')
    except Exception:
        raise NodeRuntimeException(
            node.identifier, 'cohort_filename',
            f'ERROR : Snooz can not write in the file {cohort_filename}. '
            'Check if the drive is accessible and ensure the file is not already open.')
    written.append(cohort_filename)

    # To write the info text file to describe the variable names
    if write_header:
        file_name, file_extension = os.path.splitext(cohort_filename)
        doc_filepath = file_name + '_info' + file_extension
        if not os.path.exists(doc_filepath):
            try:
                write_doc_file(doc_filepath)
            except Exception:
                raise NodeRuntimeException(
                    node.identifier, 'cohort_filename',
                    f'ERROR : Snooz can not write in the file {doc_filepath}. '
                    'Check if the drive is accessible and ensure the file is not already open.')
            written.append(doc_filepath)
            node._log_manager.log(node.identifier, f'The file {doc_filepath} has been created.')

    node._log_manager.log(node.identifier,
        f'{report_df["filename"].iloc[0]} is added to {cohort_filename}.')
    return written


def write_details_tables(node, tables, base, cohort_filename, recording_path):
    """
    Write the detailed tables of the recording, one file per table.

    tables is {file suffix: DataFrame}, each file is named
    "<base>_<suffix>.tsv".

    Same logic as the spindle details : the files go in a folder next to
    the cohort report so all the results of the cohort stay together.
    Without cohort report, they go next to the recording. The files are
    named after the recording and are replaced at each run.
    Return the list of the files written.
    """
    if cohort_filename:
        folder = os.path.join(os.path.dirname(cohort_filename), DETAILS_FOLDER_NAME)
    elif recording_path and str(recording_path).strip():
        folder = os.path.dirname(str(recording_path).strip())
    else:
        node._log_manager.log(node.identifier,
            'The detailed tables are not written, the folder of the '
            'recording and the cohort report are unknown.')
        return []

    written = []
    try:
        os.makedirs(folder, exist_ok=True)
        for suffix, table_df in tables.items():
            file_path = os.path.join(folder, f'{base}_{suffix}.tsv')
            table_df.to_csv(path_or_buf=file_path, sep='\t',
                index=False, mode='w', header=True, encoding='utf_8')
            written.append(file_path)
    except Exception:
        raise NodeRuntimeException(
            node.identifier, 'export_details',
            f'ERROR : Snooz can not write the detailed tables in the folder {folder}. '
            'Check if the drive is accessible and ensure the files are not already open.')

    node._log_manager.log(node.identifier,
        f'The detailed tables of {base} have been written in {folder}.')
    return written
