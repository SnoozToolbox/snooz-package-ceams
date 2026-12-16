"""
@ Valorisation Recherche HSCM, Societe en Commandite – 2025
See the file LICENCE for full license details.

StatisticalComplexity
---------------------
Compute the permutation entropy and the statistical complexity of EEG
epochs, channel by channel, from the ordinal patterns of the signal
(complexity-entropy causality plane, Rosso et al. 2007).

    1. The signal of an epoch is described by its ordinal patterns : each
       group of D samples, taken every tau samples, is replaced by the order
       of its values (Bandt & Pompe 2002). D is the embedding dimension and
       tau the embedding delay, there are D! possible patterns.
    2. Permutation entropy (H) : Shannon entropy of the distribution of the
       patterns, normalized by ln(D!). H is close to 1 when all the patterns
       are equally frequent (random signal) and close to 0 when a few
       patterns dominate (regular signal).
    3. Statistical complexity (C) : H multiplied by the normalized
       Jensen-Shannon divergence between the distribution of the patterns and
       the uniform distribution (Lamberti et al. 2004, Martin et al. 2006).
       C is 0 for a completely regular and for a completely random signal, it
       is maximal for structured signals.

H and C are computed with the ordpy library (Pessa & Ribeiro 2021,
ordpy.complexity_entropy), ties are ranked in their order of appearance.

The reliability of the distribution depends on the number of patterns of an
epoch compared to the D! possible patterns. Below 5 patterns per possible
pattern (N > 5 D!, Cuesta-Frau et al. 2019), the entropy is underestimated and
the complexity overestimated : a white noise gives a complexity far from 0.
A warning is then written in the log, the values are still computed.

The module uses the same epochs as the LempZivComplexity module : the epochs
contaminated by artefacts (NaN, Inf, or flat on all the channels) are
rejected, the remaining epochs are labelled with the event they fall into
(complexity_utils).

A channel that is flat (constant, or varying 1000 times less than the typical
variation of the recording, see complexity_utils.flat_channel_mask) during an
epoch is excluded for this epoch only, the other channels of the epoch are kept. The ordinal patterns of a
constant signal are only defined by the rule used for the ties, ordpy would
return H = 0 and C = 0, a value that does not come from the brain and that
would lower the averages of the channel (Zunino et al. 2017). The excluded
values are NaN (empty in the TSV files) and are not used by the statistics,
the number of excluded epochs of each channel is written in the cohort report
(n_epochs_flat) and a warning is written in the log.

The results are returned on the sc_results output plug, and they are written
on disk the same way as the LempZivComplexity module :

    Cohort report (cohort_filename)
        A single TSV file for the whole cohort. Each recording appends one
        line per channel at the end of the file. The header is written only
        when the file is created, and a "<cohort>_info.tsv" file describing
        the columns is written next to it. A file whose columns are not the
        columns of this report (ex. created by the LempZiv Complexity module)
        is not modified, the recording is skipped with an error.

    Detailed table (export_details)
        One file per recording, named after the recording :
            <recording>_sc_per_epoch_per_channel.tsv : one line per epoch and
                per channel with the permutation entropy and the statistical
                complexity.
        It is written in the "complexity_details" folder next to the cohort
        report, or next to the recording when no cohort report is defined.

Inputs:
    recording_path : str
        Recording file, used to name the detailed table when the PSG Reader
        information is missing and to find the folder of the recording.
    subject_info : dict
        Information from the PSG Reader, 'filename' and 'id1' are written in
        the output files to identify the recording.
    epochs : list of EpochModel
        One EpochModel per channel, as created by the Epoch Signal module.
    events : pandas.DataFrame
        Events used to select the data (sleep stages or annotations). Each
        epoch is labelled with the event it falls into.
    embedding_dimension : int or str
        D, the number of samples of an ordinal pattern (3 to 7). Empty means 5.
    embedding_delay : int or str
        tau, the number of samples between two samples of a pattern (>= 1).
        Empty means 1.
    cohort_filename : str
        Path of the cohort report (.tsv). Empty means no cohort report.
    export_details : bool or str
        True to write the detailed table of each recording.

Outputs:
    sc_results : dict
        Permutation entropy and statistical complexity per epoch and per
        channel, epoch information and list of the written files.

References:
    Bandt C., Pompe B. (2002). Permutation entropy: a natural complexity
        measure for time series. Phys. Rev. Lett. 88, 174102.
    Lamberti P. W., Martin M. T., Plastino A., Rosso O. A. (2004). Intensive
        entropic non-triviality measure. Physica A 334, 119-131.
    Martin M. T., Plastino A., Rosso O. A. (2006). Generalized statistical
        complexity measures: geometrical and analytical properties.
        Physica A 369, 439-462.
    Rosso O. A., Larrondo H. A., Martin M. T., Plastino A., Fuentes M. A.
        (2007). Distinguishing noise from chaos. Phys. Rev. Lett. 99, 154102.
    Cuesta-Frau D., Murillo-Escobar J. P., Orrego D. A., Delgado-Trejos E.
        (2019). Embedded dimension and time series length. Practical influence
        on permutation entropy and its applications. Entropy 21(4), 385.
    Zunino L., Olivares F., Scholkmann F., Rosso O. A. (2017). Permutation
        entropy based time series analysis: Equalities in the input signal
        can lead to false conclusions. Phys. Lett. A 381, 1883-1892.
    Pessa A. A. B., Ribeiro H. V. (2021). ordpy: A Python package for data
        analysis with permutation entropy and ordinal network methods.
        Chaos 31, 063110.
"""

import math

import numpy as np
import pandas as pd
from joblib import Parallel, delayed

from flowpipe import SciNode, InputPlug, OutputPlug
from commons.NodeInputException import NodeInputException
from commons.NodeRuntimeException import NodeRuntimeException
from commons.parallel_utils import normalize_n_jobs, select_joblib_backend

from CEAMSModules.LempZivComplexity.complexity_utils import (
    to_bool, check_events, stack_epochs, valid_epoch_mask, flat_channel_mask,
    log_flat_channels, summary_statistics, average_per_channel, subject_base,
    subject_columns, epoch_time_vectors, label_epochs,
    append_to_cohort_report, write_details_tables,
)
from CEAMSModules.StatisticalComplexity.StatisticalComplexityDoc import write_doc_file, _get_doc

try:
    import ordpy
except ImportError:  # reported when the module runs (compute)
    ordpy = None

DEBUG = False

# Embedding dimension (D) : range recommended by Bandt & Pompe (2002).
MIN_EMBEDDING_DIMENSION = 3
MAX_EMBEDDING_DIMENSION = 7
DEFAULT_EMBEDDING_DIMENSION = 5
# Embedding delay (tau), in samples.
MIN_EMBEDDING_DELAY = 1
DEFAULT_EMBEDDING_DELAY = 1
# Minimum number of patterns of an epoch per possible pattern (N > 5 D!,
# Cuesta-Frau et al. 2019) to estimate the distribution of the patterns.
MIN_PATTERNS_PER_POSSIBLE_PATTERN = 5


# -----------------------------------------------------------------------------
# Ordinal patterns
# -----------------------------------------------------------------------------
def n_patterns_per_epoch(n_samples, embedding_dimension, embedding_delay):
    """ Return the number of ordinal patterns in an epoch of n_samples. """
    return int(n_samples) - (int(embedding_dimension) - 1) * int(embedding_delay)


def n_possible_patterns(embedding_dimension):
    """ Return the number of possible ordinal patterns, D!. """
    return math.factorial(int(embedding_dimension))


def pattern_count_warning(n_samples, embedding_dimension, embedding_delay):
    """
    Return a warning when the epochs are too short for the embedding
    dimension (N > 5 D! not satisfied), None otherwise.

    Also used by the Complexity Settings step of the tool to warn the user
    before the run.
    """
    n_patterns = n_patterns_per_epoch(n_samples, embedding_dimension, embedding_delay)
    n_possible = n_possible_patterns(embedding_dimension)
    if n_patterns >= MIN_PATTERNS_PER_POSSIBLE_PATTERN * n_possible:
        return None
    return (
        f'WARNING: an epoch holds {n_patterns} ordinal patterns for '
        f'{n_possible} possible patterns ({embedding_dimension}!), at least '
        f'{MIN_PATTERNS_PER_POSSIBLE_PATTERN * n_possible} are recommended '
        f'(N > {MIN_PATTERNS_PER_POSSIBLE_PATTERN} D!). The permutation entropy '
        'is underestimated and the statistical complexity overestimated. '
        'Use longer epochs or a smaller embedding dimension.'
    )


def _complexity_entropy_of_channel(channel_epochs, flat_epochs, embedding_dimension,
                                   embedding_delay):
    """
    Return the permutation entropy and the statistical complexity of each
    epoch of one channel, channel_epochs is (n_epochs, n_samples).
    The epochs where the channel is flat (flat_epochs) are NaN.
    """
    n_epochs = channel_epochs.shape[0]
    entropy = np.full(n_epochs, np.nan, dtype=np.float64)
    complexity = np.full(n_epochs, np.nan, dtype=np.float64)
    for i_epoch in np.flatnonzero(~flat_epochs):
        entropy[i_epoch], complexity[i_epoch] = ordpy.complexity_entropy(
            channel_epochs[i_epoch, :],
            dx=embedding_dimension, dy=1,
            taux=embedding_delay, tauy=1,
            probs=False, tie_precision=None,
        )
    return entropy, complexity


def complexity_entropy_epochs(windowed_signal, embedding_dimension, embedding_delay, n_jobs=-1,
                              flat_mask=None):
    """
    Return the permutation entropy and the statistical complexity of every
    epoch and channel, as two (n_epochs, n_channels) arrays, NaN where the
    channel is flat during the epoch.

    windowed_signal is (n_epochs, n_channels, n_samples). flat_mask is the
    (n_epochs, n_channels) mask of the flat channels, computed from
    windowed_signal when None (see flat_channel_mask). The channels are
    computed in parallel (same joblib settings as the other CEAMS modules).
    """
    n_channels = windowed_signal.shape[1]
    if flat_mask is None:
        flat_mask = flat_channel_mask(windowed_signal)

    def process_channel(i_chan):
        return _complexity_entropy_of_channel(
            windowed_signal[:, i_chan, :], flat_mask[:, i_chan],
            embedding_dimension, embedding_delay)

    effective_n_jobs = normalize_n_jobs(n_jobs, n_channels)
    if effective_n_jobs == 1:
        results = [process_channel(c) for c in range(n_channels)]
    else:
        backend = select_joblib_backend()
        parallel_kwargs = {'n_jobs': effective_n_jobs, 'backend': backend}
        if backend == 'threading':
            parallel_kwargs['prefer'] = 'threads'
        results = Parallel(**parallel_kwargs)(
            delayed(process_channel)(c) for c in range(n_channels))

    entropy = np.stack([r[0] for r in results], axis=1)
    complexity = np.stack([r[1] for r in results], axis=1)
    return entropy, complexity


# -----------------------------------------------------------------------------
# Output tables
# -----------------------------------------------------------------------------
def _cohort_report_df(sc_results, subject_cols):
    """
    Return the lines of the recording to append to the cohort report : one
    line per channel, the columns ordered as in the "_info" file.

    n_epochs_kept is the number of epochs analysed for the channel : the
    epochs kept for the recording minus the epochs where the channel is flat.
    """
    recording_info = dict(subject_cols)
    recording_info.update({
        'sample_rate': sc_results['sample_rate'],
        'epoch_length_sec': sc_results['epoch_length_sec'],
        'embedding_dimension': sc_results['embedding_dimension'],
        'embedding_delay': sc_results['embedding_delay'],
        'embedding_delay_ms': sc_results['embedding_delay_ms'],
        'n_patterns_per_epoch': sc_results['n_patterns_per_epoch'],
        'n_possible_patterns': sc_results['n_possible_patterns'],
        'n_epochs_total': sc_results['n_epochs_total'],
        'n_epochs_rejected': sc_results['n_epochs_rejected'],
    })
    rows = []
    for i_chan, channel in enumerate(sc_results['channel_names']):
        n_flat = int(sc_results['n_epochs_flat_per_channel'][i_chan])
        row = dict(recording_info)
        row['channel'] = channel
        row['n_epochs_kept'] = sc_results['n_epochs_kept'] - n_flat
        row['n_epochs_flat'] = n_flat
        row.update(summary_statistics(sc_results['per_epoch_per_channel_pe'][:, i_chan], 'pe'))
        row.update(summary_statistics(sc_results['per_epoch_per_channel_sc'][:, i_chan], 'sc'))
        rows.append(row)
    return pd.DataFrame(rows)[list(_get_doc().keys())]


def _details_table(sc_results, subject_cols, epoch_length_sec):
    """
    Return the detailed table of the recording : one line per analysed epoch
    and per channel (epochs of the first channel, then of the second, ...).
    The values are empty when the channel is flat during the epoch.
    """
    channel_names = list(sc_results['channel_names'])
    n_epochs, n_channels = sc_results['per_epoch_per_channel_pe'].shape
    # The epoch columns are repeated for each channel.
    return pd.DataFrame({
        'filename': subject_cols['filename'],
        'id1': subject_cols['id1'],
        'channel': np.repeat(channel_names, n_epochs),
        'embedding_dimension': sc_results['embedding_dimension'],
        'embedding_delay': sc_results['embedding_delay'],
        'epoch_index': np.tile(sc_results['kept_epoch_index'], n_channels),
        'start_sec': np.tile(sc_results['epoch_start_sec'], n_channels),
        'end_sec': np.tile(sc_results['epoch_end_sec'], n_channels),
        'duration_sec': epoch_length_sec,
        'event_group': np.tile(sc_results['epoch_event_group'], n_channels),
        'event_name': np.tile(sc_results['epoch_event_name'], n_channels),
        # Column by column (channel by channel) to follow the channel column.
        'permutation_entropy': sc_results['per_epoch_per_channel_pe'].ravel(order='F'),
        'statistical_complexity': sc_results['per_epoch_per_channel_sc'].ravel(order='F'),
    })


def _to_int(node, value, input_name, default, minimum, maximum=None):
    """
    Convert an embedding parameter received from the interface ('5', 5.0, ...).
    An empty value means the default value of the module.
    """
    if value is None or (isinstance(value, str) and value.strip() == ''):
        return default
    try:
        number = float(value)
    except (TypeError, ValueError):
        number = None
    if number is None or not number.is_integer():
        raise NodeInputException(
            node.identifier, input_name,
            f"'{input_name}' must be an integer; got {value!r}."
        )
    number = int(number)
    if number < minimum or (maximum is not None and number > maximum):
        limits = f'between {minimum} and {maximum}' if maximum is not None \
            else f'greater or equal to {minimum}'
        raise NodeInputException(
            node.identifier, input_name,
            f"'{input_name}' must be {limits}; got {number}."
        )
    return number


class StatisticalComplexity(SciNode):
    """
    Permutation entropy and statistical complexity of EEG epochs.

    Parameters
    ----------
    recording_path : str, optional
        Recording file, used to name the detailed table when subject_info is
        missing and to write it next to the recording.
    subject_info : dict, optional
        Information from the PSG Reader, 'filename' and 'id1' are used.
    epochs : list of EpochModel
        One EpochModel per channel, all channels must share the sampling
        frequency, the number of epochs and the epoch length.
    events : pandas.DataFrame
        Events used to select the data, used to label each epoch.
    embedding_dimension : int or str
        D, from 3 to 7. Empty means 5.
    embedding_delay : int or str
        tau in samples, >= 1. Empty means 1.
    cohort_filename : str, optional
        Cohort report (.tsv) where the lines of the recording are appended.
        Empty means no cohort report.
    export_details : bool or str, optional
        True to write the detailed table of the recording.

    Returns
    -------
    sc_results : dict
        channel_names, sample_rate, epoch_length_sec, the embedding
        parameters, epoch count, rejection count and flat epochs of each
        channel, the permutation entropy
        and the statistical complexity per epoch and channel and averaged per
        channel, the detailed table and the list of the files written on disk.
    """

    def __init__(self, **kwargs):
        """ Initialize module StatisticalComplexity """
        super().__init__(**kwargs)
        if DEBUG:
            print('StatisticalComplexity.__init__')

        # Input plugs
        InputPlug('recording_path', self)
        InputPlug('subject_info', self)
        InputPlug('epochs', self)
        InputPlug('events', self)
        InputPlug('embedding_dimension', self)
        InputPlug('embedding_delay', self)
        InputPlug('cohort_filename', self)
        InputPlug('export_details', self)

        # Output plugs
        OutputPlug('sc_results', self)

        self._is_master = False

    def compute(self, recording_path, subject_info, epochs, events, embedding_dimension,
                embedding_delay, cohort_filename, export_details):
        """
        Compute the permutation entropy and the statistical complexity of the
        epochs and write the TSV files.

        1. Validate the embedding parameters and the epochs.
        2. Reject the epochs contaminated by artefacts, find the channels
           that are flat during an epoch.
        3. Compute H and C of each remaining epoch and channel (NaN for a
           flat channel).
        4. Label each epoch with the event it belongs to.
        5. Append the recording to the cohort report and write the detailed
           table.

        Raises
        ------
            NodeInputException
                If an embedding parameter is invalid, if the epochs are too
                short for them or if the ordpy library is missing : the
                analysis of all the recordings is stopped.
            NodeRuntimeException
                If the epochs of the recording are invalid or if a file can
                not be written : the recording is skipped.
        """

        # -------------------------------------------------------------------
        # 1. Validate the inputs
        # -------------------------------------------------------------------
        if ordpy is None:
            raise NodeInputException(
                self.identifier, 'ordpy',
                'The ordpy library is not installed (pip install ordpy==1.2.3).'
            )
        # An empty value happens when the module is used outside a tool, the
        # default of the module is then applied.
        embedding_dimension = _to_int(
            self, embedding_dimension, 'embedding_dimension',
            DEFAULT_EMBEDDING_DIMENSION, MIN_EMBEDDING_DIMENSION, MAX_EMBEDDING_DIMENSION)
        embedding_delay = _to_int(
            self, embedding_delay, 'embedding_delay',
            DEFAULT_EMBEDDING_DELAY, MIN_EMBEDDING_DELAY)

        # Same checks and same epochs as the LempZivComplexity module.
        events = check_events(self, events)
        # (n_epochs, n_channels, n_samples), the order of the channels is the
        # order of the epochs list and is kept for the whole module.
        windowed_signal, fs, channel_names = stack_epochs(
            self, epochs, 'StatisticalComplexity')
        n_epochs_total, _, n_samples = windowed_signal.shape
        epoch_length_sec = float(getattr(epochs[0], 'duration', n_samples / fs))

        # The epoch must hold at least one pattern. The epoch length is a
        # setting of the tool, the same for all the recordings.
        n_patterns = n_patterns_per_epoch(n_samples, embedding_dimension, embedding_delay)
        if n_patterns < 1:
            raise NodeInputException(
                self.identifier, 'embedding_delay',
                f'An epoch of {n_samples} samples is too short for an ordinal '
                f'pattern of D={embedding_dimension} samples taken every '
                f'{embedding_delay} samples ({(embedding_dimension - 1) * embedding_delay + 1} '
                'samples). Use longer epochs, a smaller embedding dimension or a shorter delay.'
            )
        pattern_warning = pattern_count_warning(n_samples, embedding_dimension, embedding_delay)
        if pattern_warning:
            print(f'[StatisticalComplexity] {pattern_warning}', flush=True)
            self._log_manager.log(self.identifier, pattern_warning)

        # -------------------------------------------------------------------
        # 2. Reject the epochs contaminated by artefacts
        # -------------------------------------------------------------------
        if DEBUG:
            print(f'[StatisticalComplexity] Shape before artifact removal: '
                  f'{windowed_signal.shape}')
        windowed_signal, valid_epochs, flat_mask = valid_epoch_mask(self, windowed_signal)
        clean_windowed_signal = windowed_signal[valid_epochs]
        n_epochs_kept = int(np.sum(valid_epochs))
        n_epochs_rejected = n_epochs_total - n_epochs_kept
        # The channels flat during an epoch are excluded for this epoch only.
        flat_mask = flat_mask[valid_epochs]
        n_epochs_flat_per_channel = log_flat_channels(
            self, 'StatisticalComplexity', channel_names, flat_mask)

        # -------------------------------------------------------------------
        # 3. Compute the permutation entropy and the statistical complexity
        # -------------------------------------------------------------------
        try:
            per_epoch_per_channel_pe, per_epoch_per_channel_sc = complexity_entropy_epochs(
                clean_windowed_signal, embedding_dimension, embedding_delay,
                flat_mask=flat_mask)
        except Exception as e:
            raise NodeRuntimeException(
                self.identifier, 'SCComputation',
                f'Error in ordpy.complexity_entropy: {e}'
            )

        # -------------------------------------------------------------------
        # 4. Describe every analysed epoch
        # -------------------------------------------------------------------
        # Index of the analysed epochs within the whole recording, the
        # rejected ones are missing, the user can then see which epochs were
        # dropped instead of reading a renumbered table.
        kept_epoch_index = np.flatnonzero(valid_epochs)
        start_sec_all, end_sec_all = epoch_time_vectors(epochs, n_epochs_total)
        event_group_all, event_name_all = label_epochs(events, start_sec_all, end_sec_all)
        subject_cols = subject_columns(subject_info, recording_path, 'sc')

        sc_results = {
            'channel_names': channel_names,
            'sample_rate': fs,
            'epoch_length_sec': epoch_length_sec,
            'embedding_dimension': embedding_dimension,
            'embedding_delay': embedding_delay,
            'embedding_delay_ms': embedding_delay * 1000.0 / fs,
            'n_patterns_per_epoch': n_patterns,
            'n_possible_patterns': n_possible_patterns(embedding_dimension),
            'n_epochs_total': n_epochs_total,
            'n_epochs_kept': n_epochs_kept,
            'n_epochs_rejected': n_epochs_rejected,
            'kept_epoch_index': kept_epoch_index,
            'epoch_start_sec': start_sec_all[kept_epoch_index],
            'epoch_end_sec': end_sec_all[kept_epoch_index],
            'epoch_event_group': event_group_all[kept_epoch_index],
            'epoch_event_name': event_name_all[kept_epoch_index],
            # (n_channels,) epochs excluded for each channel (flat channel)
            'n_epochs_flat_per_channel': n_epochs_flat_per_channel,
            # (n_epochs_kept, n_channels), NaN where the channel is flat
            'per_epoch_per_channel_flat': flat_mask,
            'per_epoch_per_channel_pe': per_epoch_per_channel_pe,
            'per_epoch_per_channel_sc': per_epoch_per_channel_sc,
            'average_per_channel_pe': average_per_channel(per_epoch_per_channel_pe),
            'average_per_channel_sc': average_per_channel(per_epoch_per_channel_sc),
            'warning': pattern_warning,
            'export_files': [],
        }
        details_df = _details_table(sc_results, subject_cols, epoch_length_sec)
        sc_results['per_epoch_per_channel_table'] = details_df

        # -------------------------------------------------------------------
        # 5. Write the results on disk
        # -------------------------------------------------------------------
        cohort_filename = str(cohort_filename).strip() if cohort_filename else ''
        export_details = to_bool(export_details)
        export_files = []

        if cohort_filename:
            export_files += append_to_cohort_report(
                self, cohort_filename,
                _cohort_report_df(sc_results, subject_cols), write_doc_file)

        if export_details:
            export_files += write_details_tables(
                self, {'sc_per_epoch_per_channel': details_df},
                subject_base(subject_info, recording_path, 'sc'),
                cohort_filename, recording_path)

        sc_results['export_files'] = export_files

        # Summary shown in the Results tab of the module.
        cache = {
            'embedding_dimension': embedding_dimension,
            'embedding_delay': embedding_delay,
            'embedding_delay_ms': sc_results['embedding_delay_ms'],
            'n_patterns_per_epoch': n_patterns,
            'n_possible_patterns': sc_results['n_possible_patterns'],
            'n_epochs_kept': n_epochs_kept,
            'n_epochs_rejected': n_epochs_rejected,
            'channel_names': channel_names,
            'n_epochs_flat_per_channel': n_epochs_flat_per_channel.tolist(),
            'average_per_channel_pe': sc_results['average_per_channel_pe'].tolist(),
            'average_per_channel_sc': sc_results['average_per_channel_sc'].tolist(),
            'cohort_filename': cohort_filename,
            'export_files': export_files,
        }
        if pattern_warning:
            cache['warning'] = pattern_warning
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
            f'Statistical complexity D={embedding_dimension} tau={embedding_delay}: '
            f'kept {n_epochs_kept}/{n_epochs_total} epochs'
            + (f' ({int(n_epochs_flat_per_channel.sum())} epoch(s) x channel excluded, flat channel)'
               if n_epochs_flat_per_channel.any() else '')
            + f', mean permutation entropy={summary_statistics(per_epoch_per_channel_pe, "pe")["average_pe"]:.6g}, '
            f'mean statistical complexity={summary_statistics(per_epoch_per_channel_sc, "sc")["average_sc"]:.6g}'
            f'{export_msg}'
        )

        return {'sc_results': sc_results}
