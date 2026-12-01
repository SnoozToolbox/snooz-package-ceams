"""
Artifact characteristics and cohort reports on the filtered detection EEG.
"""

import ast
from pathlib import Path

import numpy as np
import pandas as pd

from flowpipe import SciNode, InputPlug
from commons.NodeInputException import NodeInputException
from commons.NodeRuntimeException import NodeRuntimeException
from CEAMSModules.ArtifactDetails.ArtifactDetailsDoc import EVENT_DESCRIPTIONS, write_info_file
from CEAMSModules.ArtifactDetails.ArtifactDetailsStats import compute_quality_stats
from CEAMSModules.PSGReader import commons
from CEAMSModules.PSGReader.encoding_utils import ensure_utf8_string
from CEAMSModules.SleepReport import SleepReport


class ArtifactDetails(SciNode):
    """Export one cohort row per EEG channel and optional per-recording events."""

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        for name in (
            'recording_path', 'subject_info', 'signals', 'artifact_events',
            'stages_cycles', 'detection_periods', 'events',
            'excluded_groups', 'excluded_names', 'report_constants',
            'sleep_cycle_param', 'artifact_parameters', 'cohort_filename',
            'export_artifacts',
        ):
            InputPlug(name, self)

    def _input_error(self, plug, message):
        self._log_manager.log(self.identifier, message)
        raise NodeInputException(self.identifier, plug, message)

    def _parameters(self, value, plug):
        if isinstance(value, str):
            try:
                value = ast.literal_eval(value)
            except (ValueError, SyntaxError) as error:
                self._input_error(plug, f"Invalid {plug}: {error}")
        if not isinstance(value, dict):
            self._input_error(plug, f"{plug} must be a dictionary.")
        return value

    def compile_reports(self, subject_info, signals, artifact_events, stages_cycles,
                        detection_periods, events, excluded_groups, excluded_names,
                        report_constants, sleep_cycle_param, artifact_parameters):
        """Calculate event measures; select exclusions from recording events."""
        if not isinstance(subject_info, dict) or not all(
            key in subject_info for key in ('filename', 'id1', 'id2')
        ):
            self._input_error('subject_info', "filename, id1 and id2 are required.")
        if not isinstance(signals, list) or not signals:
            self._input_error('signals', "At least one filtered EEG signal is required.")
        required = {'group', 'name', 'channels', 'start_sec', 'duration_sec'}
        if not isinstance(artifact_events, pd.DataFrame) or not required.issubset(artifact_events.columns):
            self._input_error('artifact_events', "Artifact events must contain group, name, channels, start_sec and duration_sec.")
        for plug, value in (('stages_cycles', stages_cycles), ('detection_periods', detection_periods),
                            ('events', events)):
            if not isinstance(value, pd.DataFrame) or not required.issubset(value.columns):
                self._input_error(plug, f"{plug} must contain group, name, channels, start_sec and duration_sec.")
        if excluded_groups is None:
            excluded_groups = ''
        if excluded_names is None:
            excluded_names = ''
        if not isinstance(excluded_groups, str) or not isinstance(excluded_names, str):
            self._input_error('excluded_groups', "Excluded event groups and names must be strings.")

        report_constants = self._parameters(report_constants, 'report_constants')
        try:
            cycle_value = float(report_constants['N_CYCLES'])
            hour_value = float(report_constants['N_HOURS'])
            if (not np.isfinite(cycle_value) or not np.isfinite(hour_value)
                    or not cycle_value.is_integer() or not hour_value.is_integer()
                    or cycle_value < 1 or hour_value < 1):
                raise ValueError('N_CYCLES and N_HOURS must be positive integers.')
            max_cycles = int(cycle_value)
            max_hours = int(hour_value)
        except (KeyError, TypeError, ValueError) as error:
            self._input_error('report_constants', f"Invalid report constants: {error}")
        sleep_cycle_param = self._parameters(sleep_cycle_param, 'sleep_cycle_param')
        artifact_parameters = self._parameters(artifact_parameters, 'artifact_parameters')
        try:
            cycle_info = SleepReport.get_sleep_cycle_parameters(self, sleep_cycle_param)
            cycle_info['cyc_def_include_all_incomplete'] = sleep_cycle_param['Include_all_incompl']
        except KeyError as error:
            self._input_error('sleep_cycle_param', f"Missing sleep cycle parameter: {error}")

        subject = {
            key: ensure_utf8_string(subject_info[key]) if subject_info[key] is not None else ''
            for key in ('filename', 'id1', 'id2')
        }
        channels = list(dict.fromkeys(signal.channel for signal in signals))
        channel_signals = {
            channel: sorted(
                (signal for signal in signals if signal.channel == channel),
                key=lambda signal: signal.start_time,
            )
            for channel in channels
        }
        for channel, segments in channel_signals.items():
            rates = {segment.sample_rate for segment in segments}
            if len(rates) != 1 or not np.isfinite(segments[0].sample_rate) or segments[0].sample_rate <= 0:
                self._input_error('signals', f"Invalid or inconsistent sample rate for {channel}.")

        stages = stages_cycles[stages_cycles['group'] == commons.sleep_stages_group]
        cycles = stages_cycles[stages_cycles['group'] == commons.sleep_cycle_group].sort_values('start_sec')
        try:
            stage_starts = stages['start_sec'].to_numpy(dtype=float)
            stage_ends = stage_starts + stages['duration_sec'].to_numpy(dtype=float)
            cycle_starts = cycles['start_sec'].to_numpy(dtype=float)
            cycle_ends = cycle_starts + cycles['duration_sec'].to_numpy(dtype=float)
        except (TypeError, ValueError) as error:
            self._input_error('stages_cycles', f"Cannot determine event stage or cycle: {error}")
        stage_names = stages['name'].to_numpy()

        rows = []
        for event in artifact_events.itertuples(index=False):
            try:
                start = float(event.start_sec)
                duration = float(event.duration_sec)
            except (TypeError, ValueError) as error:
                self._input_error('artifact_events', f"Invalid event time: {error}")
            if not np.isfinite(start) or not np.isfinite(duration) or duration <= 0:
                self._input_error('artifact_events', "Event starts must be finite and durations must be positive and finite.")
            stage_matches = np.flatnonzero((stage_starts <= start) & (start < stage_ends))
            cycle_matches = np.flatnonzero((cycle_starts <= start) & (start < cycle_ends))
            stage = stage_names[stage_matches[0]] if len(stage_matches) else None
            cycle = int(cycle_matches[0]) + 1 if len(cycle_matches) else None
            if isinstance(event.channels, str):
                event_channels = [channel.strip() for channel in event.channels.split(',') if channel.strip()]
            elif isinstance(event.channels, (list, tuple)):
                event_channels = list(event.channels)
            elif pd.isna(event.channels):
                event_channels = []
            else:
                self._input_error('artifact_events', f"Invalid event channels: {event.channels!r}")
            for channel in channels:
                if event_channels and channel not in event_channels:
                    continue
                samples = self._event_samples(channel_signals[channel], start, duration)
                rms = float(np.sqrt(np.mean(np.square(samples))))
                rows.append({
                    **subject, 'group': event.group, 'name': event.name,
                    'channel': channel, 'start_sec': start, 'duration_sec': duration,
                    'stage': stage, 'cycle': cycle,
                    'amp_pkpk_uV': float(np.ptp(samples)), 'amp_rms_uV': rms,
                    'rms_dur_uVsec': rms * duration,
                })
        details = pd.DataFrame(rows, columns=list(EVENT_DESCRIPTIONS)).sort_values(
            ['start_sec', 'channel'], ignore_index=True,
        )
        details['cycle'] = pd.array(details['cycle'], dtype='Int64')
        general = {
            **subject, 'selected_channels': ', '.join(channels),
            **cycle_info, **artifact_parameters,
        }
        cohort_rows = []
        for channel in channels:
            channel_events = details.loc[details['channel'] == channel]
            try:
                quality = compute_quality_stats(
                    stages_cycles, detection_periods, events, excluded_groups,
                    excluded_names, channel_signals[channel], channel_events, max_cycles, max_hours,
                )
            except (TypeError, ValueError) as error:
                self._input_error('stages_cycles', f"Cannot compute artifact quality statistics: {error}")
            cohort_rows.append({
                **general, 'chan_label': channel,
                'chan_fs': channel_signals[channel][0].sample_rate,
                **quality,
                'mean_duration_sec': channel_events['duration_sec'].mean(),
                'mean_amp_pkpk_uV': channel_events['amp_pkpk_uV'].mean(),
                'mean_amp_rms_uV': channel_events['amp_rms_uV'].mean(),
                'sum_rms_dur_uVsec': channel_events['rms_dur_uVsec'].sum(),
            })
        return pd.DataFrame(cohort_rows), details

    def _event_samples(self, segments, start, duration):
        fs = segments[0].sample_rate
        event_start = int(round(start * fs))
        event_stop = event_start + int(round(duration * fs))
        cursor = event_start
        parts = []
        for segment in segments:
            signal_start = int(round(segment.start_time * fs))
            signal_stop = signal_start + len(segment.samples)
            left = max(event_start, signal_start)
            right = min(event_stop, signal_stop)
            if right <= left:
                continue
            if left != cursor:
                self._input_error('signals', f"Gap or overlap in {segment.channel} during event at {start} s.")
            parts.append(np.asarray(segment.samples[left - signal_start:right - signal_start], dtype=float))
            cursor = right
        if not parts or cursor != event_stop:
            self._input_error('signals', f"Incomplete EEG coverage for event at {start} s on {segments[0].channel}.")
        samples = np.concatenate(parts)
        if not np.all(np.isfinite(samples)):
            self._input_error('signals', f"Non-finite EEG samples for event at {start} s on {segments[0].channel}. Use filtered EEG before artifact masking.")
        return samples

    def compute(self, recording_path, subject_info, signals, artifact_events,
                stages_cycles, detection_periods, events, excluded_groups,
                excluded_names, report_constants, sleep_cycle_param, artifact_parameters,
                cohort_filename, export_artifacts):
        if isinstance(export_artifacts, str) and export_artifacts in ('True', 'False'):
            export_artifacts = export_artifacts == 'True'
        if not isinstance(export_artifacts, bool):
            self._input_error('export_artifacts', "export_artifacts must be True or False.")
        if not cohort_filename and not export_artifacts:
            self._input_error('cohort_filename', "Select at least one artifact report to export.")
        if export_artifacts and (not isinstance(recording_path, str) or not recording_path):
            self._input_error('recording_path', "The recording path is required for per-recording exports.")
        cohort, details = self.compile_reports(
            subject_info, signals, artifact_events, stages_cycles, detection_periods,
            events, excluded_groups, excluded_names, report_constants,
            sleep_cycle_param, artifact_parameters,
        )
        try:
            if cohort_filename:
                path = Path(cohort_filename)
                write_header = not path.exists() or path.stat().st_size == 0
                if not write_header:
                    columns = pd.read_csv(path, sep='\t', nrows=0).columns.tolist()
                    if columns != cohort.columns.tolist():
                        self._input_error('cohort_filename', "The existing cohort report has different columns. Choose a new TSV file.")
                cohort.to_csv(path, sep='\t', index=False, mode='a', header=write_header, encoding='utf-8')
                write_info_file(path, cohort.columns)
                self._log_manager.log(self.identifier, f"{subject_info['filename']} is added to {path}.")
            if export_artifacts:
                if cohort_filename:
                    folder = Path(cohort_filename).parent / 'artifacts_characteristics'
                    folder.mkdir(exist_ok=True)
                else:
                    folder = Path(recording_path).parent
                path = folder / f"{Path(recording_path).stem}_artifacts.tsv"
                details.to_csv(path, sep='\t', index=False, encoding='utf-8')
                write_info_file(path, details.columns)
                self._log_manager.log(self.identifier, f"The file {path} has been created.")
        except (OSError, pd.errors.ParserError, UnicodeError) as error:
            message = f"Cannot write artifact reports. Check the output path and whether the file is open: {error}"
            self._log_manager.log(self.identifier, message)
            raise NodeRuntimeException(self.identifier, 'ArtifactDetails', message) from error
        return {}
