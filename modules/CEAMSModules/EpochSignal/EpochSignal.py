"""
@ Valorisation Recherche HSCM, Societe en Commandite – 2025
See the file LICENCE for full license details.

EpochSignal
-----------
Cuts the signals into epochs of a fixed length, with or without overlap, and
groups the epochs of each channel into one EpochModel.

The signals usually come from SignalsFromEvents: one SignalModel per selected
piece of signal (sleep stage, annotation...) and per channel. For each channel:
    1. the pieces that touch each other are merged into one piece;
    2. each piece is cut into epochs; a new epoch starts every
       (epoch length - overlap) seconds, and the last partial epoch is dropped;
    3. a piece shorter than one epoch has no epoch: it is skipped and logged.
A channel with no epoch is left out. If no channel has an epoch, the recording
is skipped (NodeRuntimeException) and the cohort continues.

Inputs:
    signals          : list of SignalModel
        The pieces of signal to cut, for every channel.
    events           : pandas.DataFrame
        The events of the recording, passed through to the output.
    epoch_length_sec : float or str
        The length of one epoch in seconds (> 0).
    overlap_sec      : float or str
        The overlap between two consecutive epochs in seconds
        (>= 0 and < epoch_length_sec).
    droplast         : bool or str
        Not used: the last partial epoch is always dropped.

Outputs:
    epochs : list of EpochModel
        One EpochModel per channel: samples (num_epochs x samples per epoch),
        start_time and end_time of each epoch in seconds, sample_rate, channel...
    events : pandas.DataFrame
        The input events, unchanged.
"""
from flowpipe import SciNode, InputPlug, OutputPlug
from commons.NodeInputException import NodeInputException
from commons.NodeRuntimeException import NodeRuntimeException
import numpy as np
import pandas as pd

from CEAMSModules.EpochSignal.EpochModel import EpochModel

DEBUG = False

class EpochSignal(SciNode):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        InputPlug('signals',       self)
        InputPlug('events',        self)
        InputPlug('epoch_length_sec', self)
        InputPlug('overlap_sec',      self)
        InputPlug('droplast',        self)

        OutputPlug('epochs', self)
        OutputPlug('events', self)

    def compute(self, signals, events, epoch_length_sec, overlap_sec, droplast):

        # --- 1) Input checks ---
        if not isinstance(signals, list):
            raise NodeInputException(self.identifier, "signals",
                f"Expected list of SignalModel, got {type(signals)}")
        if not signals:
            # A recording without any selected event or sleep stage is a problem of
            # this recording only. NodeRuntimeException lets the tool skip it and
            # continue with the next recording of the cohort, a NodeInputException
            # would stop the whole analysis.
            raise NodeRuntimeException(self.identifier, "signals",
                "Input signal list is empty. No signal was found for the selected "
                "events or sleep stages in this recording.")
        if not isinstance(events, pd.DataFrame):
            raise NodeInputException(self.identifier, "events",
                f"Expected pandas.DataFrame, got {type(events)}")
        try:
            epoch_length_sec = float(epoch_length_sec)
            overlap_sec = float(overlap_sec)
        except Exception as e:
            raise NodeInputException(self.identifier, "epoch_length_sec/overlap_sec",
                f"Could not convert epoch_length_sec or overlap_sec to float: {e}")

        if epoch_length_sec <= 0:
            raise NodeInputException(self.identifier, "epoch_length_sec",
                "Epoch length must be positive.")
        if overlap_sec < 0:
            raise NodeInputException(self.identifier, "overlap_sec",
                "Overlap must be non-negative.")
        if overlap_sec >= epoch_length_sec:
            raise NodeInputException(self.identifier, "overlap_sec",
                "Overlap must be less than epoch length.")

        if DEBUG:
            print("################################################################################################")
            for sigg in signals:
                print(f"for channel:{sigg.channel} sample_rate is :{sigg.sample_rate} and shape is:{sigg.samples.shape}")
            print("################################################################################################")

        # The last partial epoch is always dropped, whatever the droplast input.
        droplast = True
        if DEBUG:
            print("--------------------------------------------------------------------------------------------------------------")
            channels = []
            for signal in signals:
                channels.append(signal.channel)
            print(f"length signal model in the input of EpochSignal is {len(channels)}")
            print("--------------------------------------------------------------------------------------------------------------")

        # Number of samples and of pieces per channel (only printed in DEBUG).
        total_points = {}
        total_epochs = {}
        for sig in signals:
            ch = sig.channel
            if ch not in total_points.keys():
                total_points[ch] = 0
            if ch not in total_epochs.keys():
                total_epochs[ch] = 0
            total_points[ch] += len(sig.samples)
            total_epochs[ch] += 1
        if DEBUG:
            print("@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@")
            for ch, total in total_points.items():
                print(f"Channel '{ch}' TOTAL: {total} points in {total_epochs[ch]} different segments")
            print("@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@")

        # --- 2) Group the pieces of signal by channel ---
        channel_segments = {}
        for sig in signals:
            ch_name = sig.channel
            if ch_name not in channel_segments.keys():
                channel_segments[ch_name] = []
            channel_segments[ch_name].append(sig)

        # Pieces that touch each other (e.g. consecutive sleep stages) become one piece,
        # so the epochs can run across their border.
        for ch_name in channel_segments.keys():
            channel_segments[ch_name] = self.merge_back_to_back_segments(channel_segments[ch_name])

        # --- 3) Cut each channel into epochs ---
        epochs = []
        channels_without_epoch = []
        for ch_name, segments in channel_segments.items():
            if not segments:
                raise NodeRuntimeException(
                    self.identifier, "EpochSignal",
                    f"No segments found for channel '{ch_name}'. This usually means your input signals list was missing data for this channel.")
            em = EpochModel()
            em.sample_rate = segments[0].sample_rate
            em.channel = segments[0].channel
            epoch_samples = []
            start_times = []
            end_times = []
            n_short, short_sec = 0, 0.0
            for segment in segments:
                # A piece of signal shorter than one epoch (e.g. a short selected annotation)
                # has no epoch: skip it and keep the other pieces of the recording.
                if len(segment.samples) < int(epoch_length_sec * segment.sample_rate):
                    n_short += 1
                    short_sec += len(segment.samples) / segment.sample_rate
                    continue
                segmented_samples = self.segment_epochs(segment.samples, segment.sample_rate, epoch_length_sec, overlap_sec, droplast)
                epoch_samples.append(segmented_samples)
                # The epochs start every step (epoch length minus overlap). The step is
                # rounded down to a whole number of samples, as segment_epochs cuts the
                # signal, so the times match the samples of each epoch.
                step_sec = np.floor((epoch_length_sec - overlap_sec) * segment.sample_rate) / segment.sample_rate
                offsets = np.arange(segmented_samples.shape[0]) * step_sec
                start_times += list(offsets + segment.start_time)
                end_times += list(offsets + epoch_length_sec + segment.start_time)
            if n_short > 0:
                self._log_manager.log(self.identifier,
                    f"[EpochSignal] channel '{ch_name}': {n_short} piece(s) of signal shorter than "
                    f"one epoch ({epoch_length_sec:g} s) skipped, {short_sec:.1f} s in total.")
            if not epoch_samples:
                # Every piece of this channel is shorter than one epoch: the channel is left out.
                channels_without_epoch.append(ch_name)
                continue

            em.start_time = start_times
            em.end_time = end_times
            em.samples = np.concatenate(epoch_samples)
            em.num_epochs = em.samples.shape[0]
            em.duration = epoch_length_sec
            em.alias          = getattr(segments[0], 'alias', '')
            em.meta           = getattr(segments[0], 'meta', {}).copy()
            em.is_modified    = getattr(segments[0], 'is_modified', False)
            em.montage_index  = getattr(segments[0], 'montage_index', 0)
            epochs.append(em)

        # --- 4) Recordings and channels without epoch ---
        if not epochs:
            # Problem of this recording only: NodeRuntimeException skips it and the tool
            # continues with the next recording of the cohort.
            raise NodeRuntimeException(self.identifier, "epoch_length_sec",
                f"No epoch: every selected piece of signal is shorter than one epoch "
                f"({epoch_length_sec:g} s). Use a shorter epoch length.")
        if channels_without_epoch:
            self._log_manager.log(self.identifier,
                f"[EpochSignal] channel(s) {', '.join(channels_without_epoch)} left out: "
                f"every selected piece of signal is shorter than one epoch ({epoch_length_sec:g} s).")

        if DEBUG:
            for em in epochs:
                print(f'epoch for channel {em.channel} shape:{em.samples.shape} sample rate:{em.sample_rate} start_time:{em.start_time[:10]} end_time:{em.end_time[:10]} duration:{em.duration}')

        # --- 5) Log and cache for the results view ---
        self._log_manager.log(
            self.identifier,
            f"[EpochSignal] processed {len(epochs)} channels, {epochs[-1].num_epochs} for each channel"
        )

        cache = {
            'n_channels'        : len(epochs),
            'epochs_per_channel': {em.channel: em.num_epochs for em in epochs},
        }
        self._cache_manager.write_mem_cache(self.identifier, cache)

        # --- 6) Return ---
        return {
            'epochs': epochs,
            'events': events
        }


    def merge_back_to_back_segments(self, segments, *, tol=1e-3):
        """ Merge the pieces of signal of one channel that touch each other.

        Two pieces are merged when the second starts where the first ends (within
        tol seconds). Pieces with a gap or an overlap between them stay separate.

        Parameters
        ----------
        segments : list of SignalModel
            The pieces of signal of one channel.
        tol : float
            The tolerance in seconds to consider that two pieces touch.

        Returns
        -------
        list of SignalModel
            The pieces sorted by start time, the touching ones merged.
        """
        if not segments:
            return []

        try:
            segs = sorted(segments, key=lambda s: s.start_time)
        except Exception as e:
            raise NodeRuntimeException(self.identifier, "merge_back_to_back_segments",
                f"Error sorting segments by start_time: {e}")
        merged = [segs[0]]

        for seg in segs[1:]:
            prev = merged[-1]
            prev_end = prev.start_time + prev.duration

            # The new piece must start right where the previous one ends (± tol).
            delta = seg.start_time - prev_end
            if -tol <= delta <= tol:                    # touching: merge
                prev.samples   = np.concatenate([prev.samples, seg.samples])
                prev.duration = prev.duration + seg.duration
            else:                                       # gap or overlap: keep separate
                merged.append(seg)

        return merged


    def segment_epochs(self, sig, sf, window_sec, overlap_sec, droplast):
        """ Cut one piece of signal into epochs.

        A new epoch starts every (window_sec - overlap_sec) seconds, rounded down
        to a whole number of samples.

        Parameters
        ----------
        sig : numpy array
            The samples of one piece of signal of one channel (1D).
        sf : float
            The sample rate in Hz.
        window_sec : float
            The length of one epoch in seconds.
        overlap_sec : float
            The overlap between two consecutive epochs in seconds.
        droplast : bool
            True to drop the last partial epoch (compute always passes True).

        Returns
        -------
        numpy array
            The epochs, one per row (num_epochs x samples per epoch).
        """
        step_sec = window_sec - overlap_sec
        window_size = int(window_sec * sf)     # in samples

        if len(sig) < window_size:
            raise NodeRuntimeException(self.identifier, "segment_epochs",
                f"Signal length {len(sig)} is shorter than window size {window_size}")

        step = np.floor(step_sec * sf)         # in samples

        if droplast:
            iterator = np.arange(0, len(sig)-window_size + 1, step).astype(int)  if (len(sig)-window_size) >= 0 else []
        else:
            iterator = np.arange(0, len(sig), step).astype(int)

        segmented_sig = np.zeros((len(iterator), window_size))
        for index, it in enumerate(iterator):
            segmented_sig[index, :] = sig[it:it+window_size]
        return segmented_sig
