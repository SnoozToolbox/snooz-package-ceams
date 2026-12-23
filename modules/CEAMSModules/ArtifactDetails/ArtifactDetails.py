"""
Artifact characteristics and cohort reports on the filtered detection EEG.
"""

import ast
from pathlib import Path

import numpy as np
import pandas as pd

from flowpipe import SciNode, InputPlug, OutputPlug
from commons.NodeInputException import NodeInputException
from commons.NodeRuntimeException import NodeRuntimeException
from CEAMSModules.ArtifactDetails.ArtifactDetailsDoc import EVENT_DESCRIPTIONS, write_info_file
from CEAMSModules.ArtifactDetails.ArtifactDetailsStats import compute_quality_stats
from CEAMSModules.ArtifactDetails.ChannelExclusion import (
    EVENT_COLUMNS, CHANNEL_EXCLUSION_LABEL, make_events, parse_settings, prepare_replacements, validate_cycles,
)
from CEAMSModules.PSGReader import commons
from CEAMSModules.PSGReader.encoding_utils import ensure_utf8_string
from CEAMSModules.SleepReport import SleepReport


class ArtifactDetails(SciNode):
    """
    Compute artifact characteristics from filtered EEG and export reports.

    Event DataFrames use the columns group, name, start_sec, duration_sec and
    channels. Starts are in seconds from the recording start; durations are
    in seconds.

    Inputs:
        "recording_path": str
            Path of the recording. Required when exporting individual artifacts.
        "subject_info": dict
            Recording metadata containing filename (without path or extension),
            id1 and id2.
        "signals": list of SignalModel
            Filtered EEG before artifact masking. Each signal supplies samples,
            sample_rate, channel and start_time. Segments for the same channel
            must have the same sampling rate and cover each event without gaps,
            overlaps or non-finite samples.
        "artifact_events": pandas DataFrame
            Detected artifact events to characterize, each associated with one
            channel. Events on channels outside the selected EEG are ignored.
        "stages_cycles": pandas DataFrame
            Sleep stages (group="stage"; name= 0,1,2,3,4,5,9) and cycles (group="cycle"; name="cycle").
        "detection_periods": pandas DataFrame
            Periods selected for artifact detection. Their intersection with
            scored stages and signal coverage defines the analyzed time, before
            subtracting previously excluded events.
        "events": pandas DataFrame
            Recording events.
        "excluded_groups", "excluded_names": str or None
            Comma-separated groups and names selecting previously excluded
            events. When both are provided, they form corresponding group/name
            pairs and must have the same length. When only one is provided, it
            selects all matching groups or names. Exclusions apply to the
            matching channel; empty values select no exclusions.
        "report_constants": dict or str
            Dictionary, or its Python literal representation, containing positive
            integer N_CYCLES and N_HOURS. These limit the detailed cycle and
            clock-hour columns, not the overall totals.
        "sleep_cycle_param": dict or str
            Sleep cycle delimiter parameters, as a dictionary or its Python
            literal representation, included in the cohort report.
        "artifact_parameters": dict or str
            Artifact detector and selection parameters, as a dictionary or its
            Python literal representation, included in the cohort report.
        "cohort_filename": str
            Path of the cohort TSV file. An empty value disables this export.
            An existing file must have the same columns as the new report.
        "export_artifacts": bool or str
            Whether to export one TSV of individual artifact characteristics
            per recording. String values "True" and "False" are also accepted.
            With both exports disabled, detections pass through without analysis.
        "channel_exclusion": dict or str
            Dictionary or Python literal with enabled (bool), threshold (0-100),
            stages (list of stage labels) and cycles (comma-separated positive
            cycle numbers). Requires a cohort report when enabled. Empty cycles
            use only stage totals. Cycle numbers cannot exceed N_CYCLES.

    Outputs:
        "filtered_artifact_events": pandas DataFrame
            Individual detections retained for writing, including annotations
            to preserve on channels outside the analysis.
        "channel_exclusion_events": pandas DataFrame
            Full-channel markers, including existing markers when replacing them.
        "events_to_remove": list of tuples
            Group/name pairs no longer present after filtering, for PSGWriter.
        The cohort TSV contains one row per selected EEG
        channel, with analyzed and artifact durations and percentages by stage,
        cycle and clock hour, plus event-level summary measures. The
        channel_excluded column reports the current automatic decision,
        not prior annotations, and is blank when disabled or unavailable. Overlapping
        artifact time is counted once in the duration and percentage statistics.
        Individual TSV files contain one row per artifact segment and channel,
        including duration, peak-to-peak amplitude, RMS amplitude and RMS times
        duration. Each exported TSV has a companion _info.tsv file describing
        its columns.
    """

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        # Input plugs of the module
        for name in (
            'recording_path', 'subject_info', 'signals', 'artifact_events',
            'stages_cycles', 'detection_periods', 'events',
            'excluded_groups', 'excluded_names', 'report_constants',
            'sleep_cycle_param', 'artifact_parameters', 'cohort_filename',
            'export_artifacts', 'channel_exclusion',
        ):
            InputPlug(name, self)
        OutputPlug('filtered_artifact_events', self)
        OutputPlug('channel_exclusion_events', self)
        OutputPlug('events_to_remove', self)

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
                        max_cycles, max_hours, cycle_info, artifact_parameters):

        """Calculate event measures; select exclusions from recording events."""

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

        #-----------------------------------------------------------------------------------
        # Extract sleep stages and cycles from stages_cycles DataFrame
        #-----------------------------------------------------------------------------------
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

        #-----------------------------------------------------------------------------------
        # Process artifact events and associate with sleep stages and cycles
        #-----------------------------------------------------------------------------------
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
            channel = event.channels.strip()
            if channel not in channel_signals:
                continue
            #---------------------------------------------------------------
            # Extract event samples and compute amplitude statistics
            #---------------------------------------------------------------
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
                #---------------------------------------------------------------
                # Sleep stages and cyles extraction
                # Extract artifact group and name from events
                # Compute statistics for each period and sleep stage
                #---------------------------------------------------------------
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
        """Extract finite EEG samples for an event across contiguous signal segments."""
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
                cohort_filename, export_artifacts, channel_exclusion=None):

        try:
            exclusion, exclusion_cycles = parse_settings(channel_exclusion)
        except ValueError as error:
            self._input_error('channel_exclusion', str(error))
        if exclusion['enabled'] and not cohort_filename:
            self._input_error('channel_exclusion', 'Automatic channel exclusion requires a cohort report.')
        if isinstance(export_artifacts, str) and export_artifacts in ('True', 'False'):
            export_artifacts = export_artifacts == 'True'
        if not isinstance(export_artifacts, bool):
            self._input_error('export_artifacts', "export_artifacts must be True or False.")
        outputs = {
            'filtered_artifact_events': artifact_events,
            'channel_exclusion_events': pd.DataFrame(columns=EVENT_COLUMNS),
            'events_to_remove': [],
        }
        if not cohort_filename and not export_artifacts:
            return outputs
        if export_artifacts and (not isinstance(recording_path, str) or not recording_path):
            self._input_error('recording_path', "The recording path is required for per-recording exports.")

        if not isinstance(subject_info, dict) or not all(
            key in subject_info for key in ('filename', 'id1', 'id2')
        ):
            self._input_error('subject_info', "filename, id1 and id2 are required.")
        if not isinstance(signals, list) or not signals:
            self._input_error('signals', "At least one filtered EEG signal is required.")
        required = {'group', 'name', 'channels', 'start_sec', 'duration_sec'}
        if not isinstance(artifact_events, pd.DataFrame) or not required.issubset(artifact_events.columns):
            self._input_error('artifact_events', "Artifact events must contain group, name, channels, start_sec and duration_sec.")
        if ((artifact_events['group'] == CHANNEL_EXCLUSION_LABEL) & (artifact_events['name'] == CHANNEL_EXCLUSION_LABEL)).any():
            self._input_error('artifact_events', f'The group and name {CHANNEL_EXCLUSION_LABEL} are reserved for channel exclusions.')
        for channel in artifact_events['channels']:
            if not isinstance(channel, str) or not channel.strip() or ',' in channel:
                self._input_error('artifact_events', f"Each artifact must have exactly one channel: {channel!r}.")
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
        try:
            validate_cycles(exclusion_cycles, max_cycles)
        except ValueError as error:
            self._input_error('channel_exclusion', str(error))
        sleep_cycle_param = self._parameters(sleep_cycle_param, 'sleep_cycle_param')
        artifact_parameters = self._parameters(artifact_parameters, 'artifact_parameters')
        artifact_parameters = {
            **artifact_parameters,
            'channel_exclusion_enabled': exclusion['enabled'],
            'channel_exclusion_threshold_percent': exclusion['threshold'] if exclusion['enabled'] else '',
            'channel_exclusion_stages': ', '.join(exclusion['stages']) if exclusion['enabled'] else '',
            'channel_exclusion_cycles': ', '.join(map(str, exclusion_cycles)) if exclusion['enabled'] else '',
        }
        try:
            cycle_info = SleepReport.get_sleep_cycle_parameters(self, sleep_cycle_param)
            cycle_info['cyc_def_include_all_incomplete'] = sleep_cycle_param['Include_all_incompl']
        except KeyError as error:
            self._input_error('sleep_cycle_param', f"Missing sleep cycle parameter: {error}")

        cohort, details = self.compile_reports(
            subject_info, signals, artifact_events, stages_cycles, detection_periods,
            events, excluded_groups, excluded_names, max_cycles, max_hours,
            cycle_info, artifact_parameters,
        )
        try:
            outputs['channel_exclusion_events'], remove_exclusions = make_events(
                cohort, signals, events, exclusion, exclusion_cycles, excluded_groups, excluded_names,
            )
        except (TypeError, ValueError) as error:
            self._input_error('channel_exclusion', str(error))
        if exclusion['enabled']:
            masked = cohort['channel_previously_excluded'] & cohort['total_analyzed_sec'].eq(0)
            excluded = cohort.loc[cohort['channel_excluded'] | masked, 'chan_label']
            if not excluded.empty:
                details = details.loc[~details['channel'].isin(excluded)]
                outputs['filtered_artifact_events'], outputs['events_to_remove'] = prepare_replacements(
                    artifact_events, events, cohort, excluded, artifact_parameters,
                )
        if remove_exclusions:
            outputs['events_to_remove'].append((CHANNEL_EXCLUSION_LABEL, CHANNEL_EXCLUSION_LABEL))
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
        return outputs
