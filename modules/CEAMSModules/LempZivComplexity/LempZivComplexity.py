"""
@ Valorisation Recherche HSCM, Societe en Commandite – 2025
See the file LICENCE for full license details.

LempZivComplexity
-----------------
Compute the Fourier-surrogate normalized Lempel-Ziv complexity (FJZC) of EEG
epochs, following Toker et al. (PNAS 2022).

The module accepts the epochs of every channel (Epoch Signal), rejects the
epochs contaminated by artefacts (NaN or Inf, as the connectivity modules do),
computes the complexity of the remaining epochs and summarizes it over the
recording.

As in Toker's code (fJLZC.m), each channel of each epoch is normalized by one
random phase-randomized surrogate. The random phases are seeded from the
recording, the channel and the start time of the epoch
(FJZC_utils.surrogate_seed) : running the module again on the same recording
gives the same values, whatever the other recordings, their order or the
number of processors.

A channel that is flat during an epoch (constant, or varying 1000 times less
than the typical variation of the recording, see
complexity_utils.flat_channel_mask) holds no brain activity,
its binary string only depends on the rounding errors of the detrending and
its complexity is meaningless (ex. 1.0 for a channel at 0 V). Flat channels
are handled according to the mode :
    joint, concat : all the channels are combined into a single value, a
        channel can not be left out of one epoch only. The epoch is rejected
        as soon as one channel is flat.
    univariate : the flat channel is excluded for this epoch only (NaN), the
        other channels of the epoch are kept. The median across channels of
        the epoch and the average of the channel leave it out.
A warning is written in the log for each flat channel.

The results are returned on the lzc_results output plug, so that another
module can use them, and they are written on disk the same way as the PSA
and the spindle tools do :

    Cohort report (cohort_filename)
        A single TSV file for the whole cohort. Each recording appends its
        lines at the end of the file : one line per recording in the joint and
        concat modes, one line per recording and channel in the univariate
        mode. The header is written only when the file is created, and a
        "<cohort>_info.tsv" file describing the columns is written next to it.
        Running the tool again with the same file adds new lines to it.
        A file whose columns are not the columns of this report (ex. created
        by the Statistical Complexity module) is not modified, the recording
        is skipped with an error.

    Detailed tables (export_details)
        One file per recording, named after the recording :
            <recording>_lzc_<mode>_per_epoch.tsv : one line per epoch.
            <recording>_lzc_univariate_per_epoch_per_channel.tsv : the epoch
                by channel table, univariate mode only.
        They are written in the "complexity_details" folder next to the
        cohort report, or next to the recording when no cohort report is
        defined.

Inputs:
    recording_path : str
        Recording file, used to name the detailed tables when the PSG Reader
        information is missing and to find the folder of the recording.
    subject_info : dict
        Information from the PSG Reader, 'filename' and 'id1' are written in
        the output files to identify the recording.
    epochs : list of EpochModel
        One EpochModel per channel, as created by the Epoch Signal module.
    events : pandas.DataFrame
        Events used to select the data (sleep stages or annotations). Each
        epoch is labelled with the event it falls into.
    mode : str
        'joint' (Zozor), 'concat' (Schartner) or 'univariate' (per channel).
    cohort_filename : str
        Path of the cohort report (.tsv). Empty means no cohort report.
    export_details : bool or str
        True to write the detailed tables of each recording.

Outputs:
    lzc_results : dict
        Complexity values, epoch information and list of the written files.
"""

import numpy as np
import pandas as pd

from flowpipe import SciNode, InputPlug, OutputPlug
from commons.NodeInputException import NodeInputException
from commons.NodeRuntimeException import NodeRuntimeException

from CEAMSModules.LempZivComplexity.FJZC_utils import FJZC_parallel
from CEAMSModules.LempZivComplexity.LempZivComplexityDoc import write_doc_file, _get_doc
from CEAMSModules.LempZivComplexity.complexity_utils import (
    to_bool, check_events, stack_epochs, valid_epoch_mask, log_flat_channels,
    summary_statistics, subject_base, subject_columns, epoch_time_vectors, label_epochs, append_to_cohort_report, write_details_tables,
)

DEBUG = False

VALID_MODES = ('joint', 'concat', 'univariate')

# Number of channels above which the joint mode saturates (see FJZC_utils).
JOINT_CHANNEL_WARNING_LIMIT = 50


def _log_rejected_flat_epochs(node, windowed_signal, flat_mask, channel_names, mode):
    """
    Write a warning in the log when epochs are rejected in the joint or concat
    mode only because some of their channels are flat. The epochs flat on all
    the channels or holding a NaN are rejected in all the modes, they are not
    counted here.
    """
    has_nan = np.isnan(windowed_signal).any(axis=(1, 2))
    partly_flat = flat_mask.any(axis=1) & ~flat_mask.all(axis=1) & ~has_nan
    n_rejected = int(partly_flat.sum())
    if n_rejected == 0:
        return
    per_channel = ', '.join(
        f'{channel}: {int(count)}' for channel, count
        in zip(channel_names, flat_mask[partly_flat].sum(axis=0)) if count)
    message = (
        f'WARNING: {n_rejected} epoch(s) rejected because some channels are flat '
        f'(number of flat epochs per channel : {per_channel}). The {mode} mode '
        'combines all the channels, an epoch is rejected as soon as one channel '
        'is flat. Remove the flat channels or use the univariate mode to keep '
        'these epochs.'
    )
    print(f'[LempZivComplexity] {message}', flush=True)
    node._log_manager.log(node.identifier, message)


def _cohort_report_df(lzc_results, subject_cols):
    """
    Return the lines of the recording to append to the cohort report.

    The joint and concat modes give a single value per epoch for all the
    channels together, the recording is then described by one line where
    the channel is "all". The univariate mode gives one value per epoch and
    per channel, the recording is then described by one line per channel,
    as the PSA report does. The columns are ordered as in the "_info" file.

    n_epochs_flat counts the epochs excluded for the channel only (flat
    channel, univariate mode). In the joint and concat modes those epochs are
    rejected for the recording, they are counted in n_epochs_rejected and
    n_epochs_flat is 0.
    """
    channel_names = list(lzc_results['channel_names'])
    # Information shared by all the lines of the recording.
    recording_info = dict(subject_cols)
    recording_info.update({
        'mode': lzc_results['mode'],
        'n_channels': len(channel_names),
        # Semicolon separated since the channel labels often contain spaces.
        'channels': ';'.join(channel_names),
        'sample_rate': lzc_results['sample_rate'],
        'epoch_length_sec': lzc_results['epoch_length_sec'],
        'n_epochs_total': lzc_results['n_epochs_total'],
        'n_epochs_rejected': lzc_results['n_epochs_rejected'],
    })

    rows = []
    per_epoch_per_channel = lzc_results.get('per_epoch_per_channel_lzc')
    if per_epoch_per_channel is not None:
        # Univariate mode : one column of the matrix per channel.
        per_epoch_per_channel = np.asarray(per_epoch_per_channel, dtype=np.float64)
        for i_chan, channel in enumerate(channel_names):
            n_flat = int(lzc_results['n_epochs_flat_per_channel'][i_chan])
            row = dict(recording_info)
            row['channel'] = channel
            row['n_epochs_kept'] = lzc_results['n_epochs_kept'] - n_flat
            row['n_epochs_flat'] = n_flat
            row.update(summary_statistics(per_epoch_per_channel[:, i_chan], 'lzc'))
            rows.append(row)
    else:
        row = dict(recording_info)
        row['channel'] = 'all'
        row['n_epochs_kept'] = lzc_results['n_epochs_kept']
        row['n_epochs_flat'] = 0
        row.update(summary_statistics(lzc_results['per_epoch_lzc'], 'lzc'))
        rows.append(row)

    return pd.DataFrame(rows)[list(_get_doc().keys())]


def _details_tables(lzc_results, per_epoch_df):
    """
    Return the detailed tables of the recording as {suffix: DataFrame}.

    The per epoch table is always returned. The epoch by channel table only
    exists in the univariate mode, it holds the epoch index and the start
    time so that each line can be matched with the per epoch table.
    """
    tables = {'per_epoch': per_epoch_df}
    per_epoch_per_channel = lzc_results.get('per_epoch_per_channel_lzc')
    if per_epoch_per_channel is not None:
        matrix_df = pd.DataFrame(
            np.asarray(per_epoch_per_channel, dtype=np.float64),
            columns=list(lzc_results['channel_names']),
        )
        matrix_df.insert(0, 'epoch_index', per_epoch_df['epoch_index'].to_numpy())
        matrix_df.insert(1, 'start_sec', per_epoch_df['start_sec'].to_numpy())
        tables['per_epoch_per_channel'] = matrix_df
    return tables


class LempZivComplexity(SciNode):
    """
    Normalized Lempel-Ziv complexity of EEG epochs.

    Parameters
    ----------
    epochs : list of EpochModel
        One EpochModel per channel, all channels must share the sampling
        frequency, the number of epochs and the epoch length.
    events : pandas.DataFrame
        Events used to select the data, used to label each epoch.
    mode : str
        'joint', 'concat' or 'univariate'. Empty means 'joint'.
    recording_path : str, optional
        Recording file, used to name the detailed tables when subject_info is
        missing and to write them next to the recording.
    subject_info : dict, optional
        Information from the PSG Reader, 'filename' and 'id1' are used.
    cohort_filename : str, optional
        Cohort report (.tsv) where the lines of the recording are appended.
        Empty means no cohort report.
    export_details : bool or str, optional
        True to write the detailed tables of the recording.

    Returns
    -------
    lzc_results : dict
        mode, channel_names, sample_rate, epoch_length_sec, epoch count and
        rejection count, complexity per epoch and averaged, complexity per
        channel for the univariate mode, the epoch table and the list of the
        files written on disk.
    """

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        if DEBUG:
            print('LempZivComplexity.__init__')

        InputPlug('recording_path', self)
        InputPlug('subject_info', self)
        InputPlug('epochs', self)
        InputPlug('events', self)
        InputPlug('mode', self)
        InputPlug('cohort_filename', self)
        InputPlug('export_details', self)

        OutputPlug('lzc_results', self)

        self._is_master = False

    def compute(self, epochs, events, mode, recording_path=None, subject_info=None,
                cohort_filename=None, export_details=None):
        """
        Compute the complexity of the epochs and write the TSV files.

        1. Validate the mode and the epochs.
        2. Reject the epochs contaminated by artefacts.
        3. Compute the normalized complexity of the remaining epochs.
        4. Label each epoch with the event it belongs to.
        5. Append the recording to the cohort report and write the detailed
           tables.
        """

        # -------------------------------------------------------------------
        # 1. Validate the inputs
        # -------------------------------------------------------------------
        # An empty mode happens when the module is used outside a tool, the
        # default of the module is then applied.
        if mode is None or (isinstance(mode, str) and mode.strip() == ''):
            mode = 'joint'
        if isinstance(mode, str):
            mode = mode.strip().lower()
        if mode not in VALID_MODES:
            raise NodeInputException(
                self.identifier, 'mode',
                f"'mode' must be one of {VALID_MODES}; got {mode!r}."
            )

        # Same checks and same epochs for all the complexity modules
        # (complexity_utils).
        events = check_events(self, events)
        # (n_epochs, n_channels, n_samples), the order of the channels is the
        # order of the epochs list and is kept for the whole module.
        windowed_signal, fs, channel_names = stack_epochs(
            self, epochs, 'LempZivComplexity')
        n_epochs_total, _, n_samples = windowed_signal.shape

        n_channels = len(channel_names)
        epoch_length_sec = float(getattr(epochs[0], 'duration', n_samples / fs))

        # The joint mode packs all channels into a single symbol per sample,
        # the alphabet becomes too large for a dense montage (see FJZC_utils).
        joint_hd_warning = None
        if mode == 'joint' and n_channels > JOINT_CHANNEL_WARNING_LIMIT:
            joint_hd_warning = (
                f'WARNING: joint mode with {n_channels} channels often yields '
                f'normalized LZC ≈ 1 (joint-state saturation). Prefer '
                f"'univariate' for hd-EEG, or run joint on fewer channels."
            )
            print(f'[LempZivComplexity] {joint_hd_warning}', flush=True)
            self._log_manager.log(self.identifier, joint_hd_warning)

        # -------------------------------------------------------------------
        # 2. Reject the epochs contaminated by artefacts
        # -------------------------------------------------------------------
        if DEBUG:
            print(f'[LempZivComplexity] Shape before artifact removal: '
                  f'{windowed_signal.shape}')
        # The joint and concat modes combine all the channels into a single
        # value : an epoch is rejected as soon as one channel is flat. The
        # univariate mode excludes the flat channel for this epoch only.
        combined_mode = mode in ('joint', 'concat')
        windowed_signal, valid_epochs, flat_mask = valid_epoch_mask(
            self, windowed_signal, reject_if_any_channel_flat=combined_mode,
            channel_names=channel_names)
        clean_windowed_signal = windowed_signal[valid_epochs]

        n_epochs_kept = int(np.sum(valid_epochs))
        n_epochs_rejected = n_epochs_total - n_epochs_kept
        if combined_mode:
            _log_rejected_flat_epochs(self, windowed_signal, flat_mask, channel_names, mode)
            n_epochs_flat_per_channel = np.zeros(n_channels, dtype=int)
            clean_flat_mask = None
        else:
            clean_flat_mask = flat_mask[valid_epochs]
            n_epochs_flat_per_channel = log_flat_channels(
                self, 'LempZivComplexity', channel_names, clean_flat_mask)

        # -------------------------------------------------------------------
        # 3. Compute the normalized complexity
        # -------------------------------------------------------------------
        info = {
            'sampling_frequency': fs,
            'sample_rate': fs,
            'channel_names': channel_names,
        }
        # Index and times of the analysed epochs within the whole recording.
        kept_epoch_index = np.flatnonzero(valid_epochs)
        start_sec_all, end_sec_all = epoch_time_vectors(epochs, n_epochs_total)
        # The random surrogates are seeded from the recording, the channel and
        # the start time of the epoch : a rerun gives the same values.
        recording_name = subject_base(subject_info, recording_path, 'lzc')

        try:
            fjzc_out = FJZC_parallel(
                clean_windowed_signal, info, mode=mode, n_jobs=-1,
                flat_mask=clean_flat_mask, recording=recording_name,
                epoch_start_sec=start_sec_all[kept_epoch_index]
            )
        except OSError as e:
            raise NodeRuntimeException(
                self.identifier, 'ComplexityLibrary',
                f'Complexity library missing or not loadable: {e}'
            )
        except Exception as e:
            raise NodeRuntimeException(
                self.identifier, 'LZCComputation',
                f'Error in FJZC_parallel: {e}'
            )

        # -------------------------------------------------------------------
        # 4. Describe every analysed epoch
        # -------------------------------------------------------------------
        # The index of the analysed epochs within the whole recording is
        # written (kept_epoch_index), the rejected ones are missing, the user
        # can then see which epochs were dropped instead of reading a
        # renumbered table.
        event_group_all, event_name_all = label_epochs(
            events, start_sec_all, end_sec_all)

        subject_cols = subject_columns(subject_info, recording_path, 'lzc')
        per_epoch_lzc = np.asarray(fjzc_out['per_epoch_lzc'], dtype=np.float64)
        per_epoch_df = pd.DataFrame({
            'filename': subject_cols['filename'],
            'id1': subject_cols['id1'],
            'mode': mode,
            'epoch_index': kept_epoch_index,
            'start_sec': start_sec_all[kept_epoch_index],
            'end_sec': end_sec_all[kept_epoch_index],
            'duration_sec': epoch_length_sec,
            'event_group': event_group_all[kept_epoch_index],
            'event_name': event_name_all[kept_epoch_index],
            'lzc': per_epoch_lzc,
        })

        lzc_results = {
            'mode': mode,
            'channel_names': channel_names,
            'sample_rate': fs,
            'epoch_length_sec': epoch_length_sec,
            'n_epochs_total': n_epochs_total,
            'n_epochs_kept': n_epochs_kept,
            'n_epochs_rejected': n_epochs_rejected,
            # (n_channels,) epochs excluded for each channel (flat channel,
            # univariate mode only, 0 for joint and concat)
            'n_epochs_flat_per_channel': n_epochs_flat_per_channel,
            'kept_epoch_index': kept_epoch_index,
            'epoch_start_sec': start_sec_all[kept_epoch_index],
            'epoch_end_sec': end_sec_all[kept_epoch_index],
            'epoch_event_group': event_group_all[kept_epoch_index],
            'epoch_event_name': event_name_all[kept_epoch_index],
            'per_epoch_lzc': per_epoch_lzc,
            'average_lzc': fjzc_out['average_lzc'],
            # Filled for the univariate mode only, None for joint and concat.
            # NaN where the channel is flat during the epoch.
            'per_epoch_per_channel_lzc': fjzc_out['per_epoch_per_channel_lzc'],
            'average_per_channel_lzc': fjzc_out['average_per_channel_lzc'],
            'per_epoch_table': per_epoch_df,
            'export_files': [],
        }

        # -------------------------------------------------------------------
        # 5. Write the results on disk
        # -------------------------------------------------------------------
        cohort_filename = str(cohort_filename).strip() if cohort_filename else ''
        export_details = to_bool(export_details)
        export_files = []

        if cohort_filename:
            export_files += append_to_cohort_report(
                self, cohort_filename,
                _cohort_report_df(lzc_results, subject_cols), write_doc_file)

        if export_details:
            # Files named "<recording>_lzc_<mode>_<table>.tsv".
            tables = {f'lzc_{mode}_{suffix}': table_df for suffix, table_df
                      in _details_tables(lzc_results, per_epoch_df).items()}
            export_files += write_details_tables(
                self, tables, subject_base(subject_info, recording_path, 'lzc'),
                cohort_filename, recording_path)

        lzc_results['export_files'] = export_files

        # Summary shown in the Results tab of the module.
        cache = {
            'mode': mode,
            'n_epochs_kept': n_epochs_kept,
            'n_epochs_rejected': n_epochs_rejected,
            'average_lzc': float(fjzc_out['average_lzc']),
            'channel_names': channel_names,
            'n_epochs_flat_per_channel': n_epochs_flat_per_channel.tolist(),
            'per_epoch_lzc_mean': float(np.mean(per_epoch_lzc)),
            'per_epoch_lzc_std': float(np.std(per_epoch_lzc)),
            'cohort_filename': cohort_filename,
            'export_files': export_files,
        }
        if joint_hd_warning:
            cache['warning'] = joint_hd_warning
        if mode == 'univariate' and fjzc_out['average_per_channel_lzc'] is not None:
            cache['average_per_channel_lzc'] = (
                fjzc_out['average_per_channel_lzc'].tolist()
            )
        try:
            self._cache_manager.write_mem_cache(self.identifier, cache)
        except Exception:
            pass

        # Message shown in the Logs tab.
        export_msg = (
            f'; {len(export_files)} file(s) written'
            if export_files else
            '; no file written (cohort_filename is empty and export_details is False)'
        )
        self._log_manager.log(
            self.identifier,
            f'LZC mode={mode}: kept {n_epochs_kept}/{n_epochs_total} epochs, '
            f'average_lzc={fjzc_out["average_lzc"]:.6g}'
            f'{export_msg}'
            + (f' | {joint_hd_warning}' if joint_hd_warning else '')
        )

        return {'lzc_results': lzc_results}
