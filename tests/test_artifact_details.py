"""Run with the Snooz Python environment and modules/tools on PYTHONPATH."""

import ast
from copy import deepcopy
import importlib
import json
from pathlib import Path
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import Mock, patch

import numpy as np
import pandas as pd
from qtpy import QtWidgets

from commons.NodeInputException import NodeInputException
from commons.NodeRuntimeException import NodeRuntimeException
from CEAMSModules.AliasSignals import AliasSignals
from CEAMSModules.ArtifactDetails import ArtifactDetails, ArtifactDetailsSettingsView
from CEAMSModules.ArtifactDetails.ChannelExclusion import CHANNEL_EXCLUSION_LABEL, make_events
from CEAMSModules.FilterSignal import FilterSignal
from CEAMSModules.EventCombine import EventCombine
from CEAMSModules.PSGReader.SignalModel import SignalModel
from CEAMSModules.PSGWriter import PSGWriter
from CEAMSModules.Resample import Resample
from CEAMSModules.ResetSignalArtefact import ResetSignalArtefact
from CEAMSModules.SpectralDetector.SpectralDetector import SpectralDetector
from CEAMSTools.DetectArtifacts.HoursCyclesStep.HoursCyclesStep import HoursCyclesStep
from CEAMSTools.DetectArtifacts.OutputFilesStep.OutputFilesStep import (
    OutputFilesStep, DETAILS_ID, CYCLES_ID, DETECTORS, EVENT_OUTPUTS,
)


ROOT = Path(__file__).resolve().parents[1]
TOOL_PATH = ROOT / 'tools' / 'CEAMSTools' / 'DetectArtifacts' / 'DetectArtifacts.json'
TOOL = json.loads(TOOL_PATH.read_text(encoding='utf-8'))
NODES = {node['identifier']: node for node in TOOL['process_params']['nodes']}
CYCLES = ast.literal_eval(NODES[CYCLES_ID]['inputs']['parameters']['value'])


def signal(channel, samples, fs=4, start=0):
    result = SignalModel()
    result.channel = channel
    result.alias = 'EEG'
    result.samples = np.array(samples, dtype=float)
    result.sample_rate = fs
    result.start_time = start
    result.duration = len(samples) / fs
    result.end_time = start + result.duration
    return result


def events(*rows):
    return pd.DataFrame(rows, columns=['group', 'name', 'start_sec', 'duration_sec', 'channels'])


def compute_reports(node, **kwargs):
    reports = []
    compile_reports = node.compile_reports

    def capture(*args):
        result = compile_reports(*args)
        reports.append(result)
        return result

    with tempfile.TemporaryDirectory() as folder:
        with patch.object(node, 'compile_reports', side_effect=capture):
            node.compute(
                recording_path='', cohort_filename=str(Path(folder) / 'cohort.tsv'),
                export_artifacts=False, **kwargs,
            )
    return reports[0]


class AliasSignalsTests(unittest.TestCase):
    def test_selects_shared_signals_in_order(self):
        eeg1 = signal('C3', [1, 2])
        emg = signal('EMG', [3, 4])
        emg.alias = 'EMG'
        eeg2 = signal('C4', [5, 6])
        inputs = [eeg1, emg, eeg2]

        result = AliasSignals(graph=None).compute(inputs, 'EEG')

        self.assertIsNot(result['signals'], inputs)
        self.assertEqual(result['channels_name'], ['C3', 'C4'])
        self.assertIs(result['signals'][0], eeg1)
        self.assertIs(result['signals'][1], eeg2)
        self.assertEqual(AliasSignals(graph=None).compute(inputs, 'EOG')['signals'], [])

    def test_shared_source_is_protected_when_detection_masks_it(self):
        original = signal('C3', [1] * 8)
        selected = AliasSignals(graph=None).compute([original], 'EEG')['signals']
        filt = FilterSignal(graph=None)
        filt.activation_state = 'bypass'
        filt._cache_manager = Mock()
        filt._log_manager = Mock()
        unfiltered = filt.compute(selected, '', '', '', '', '', '')['signals']
        resample = Resample(graph=None)
        resample.activation_state = 'activated'
        resample._cache_manager = Mock()
        resample._log_manager = Mock()
        unresampled = resample.compute(unfiltered, 4, False)['signals']
        self.assertIs(unresampled[0], original)

        reset = ResetSignalArtefact(graph=None)
        reset.activation_state = 'activated'
        reset._cache_manager = Mock()
        reset._log_manager = Mock()
        masked = reset.compute(
            unresampled, events(('art', 'noise', 0, 1, 'C3')), 'art', 'noise', 'NaN',
        )['signals']

        self.assertTrue(np.isnan(masked[0].samples[:4]).all())
        np.testing.assert_array_equal(original.samples, np.ones(8))


class ArtifactDetailsTests(unittest.TestCase):
    def setUp(self):
        self.node = ArtifactDetails(graph=None)
        self.node._log_manager = Mock()
        self.subject = {'filename': 'recording', 'id1': '001', 'id2': '002'}
        self.signals = [signal('C3', [-2, 2, -2, 2, -4, 4, -4, 4]), signal('C4', [1] * 8)]
        self.events = events(('art', 'noise', 0, 1, 'C3'), ('art', 'noise', 1, 1, 'C3'))
        self.stages_cycles = events(('stage', '2', 0, 100, ''))
        self.periods = events(('stage', 'run_det', 0, 100, ''))
        self.report_constants = {'N_CYCLES': 6, 'N_HOURS': 9}

    def compile(self, signals=None, detections=None, stages_cycles=None, periods=None,
                exclusions=None, groups='', names='', report_constants=None):
        return compute_reports(
            self.node, subject_info=self.subject,
            signals=self.signals if signals is None else signals,
            artifact_events=self.events if detections is None else detections,
            stages_cycles=self.stages_cycles if stages_cycles is None else stages_cycles,
            detection_periods=self.periods if periods is None else periods,
            events=events() if exclusions is None else exclusions,
            excluded_groups=groups, excluded_names=names,
            report_constants=self.report_constants if report_constants is None else report_constants,
            sleep_cycle_param=CYCLES,
            artifact_parameters={'flatline_threshold_val': 0.1, 'selection_stages': '1,2,3'},
        )

    def test_compute_rejects_invalid_inputs_before_compiling(self):
        kwargs = dict(
            recording_path='', subject_info=self.subject, signals=self.signals,
            artifact_events=self.events, stages_cycles=self.stages_cycles,
            detection_periods=self.periods, events=events(),
            excluded_groups='', excluded_names='', report_constants=self.report_constants,
            sleep_cycle_param=CYCLES, artifact_parameters={},
            cohort_filename='cohort.tsv', export_artifacts=False,
        )
        cases = (
            ('subject_info', {}, 'subject_info'),
            ('signals', [], 'signals'),
            ('artifact_events', pd.DataFrame(), 'artifact_events'),
            ('stages_cycles', pd.DataFrame(), 'stages_cycles'),
            ('detection_periods', pd.DataFrame(), 'detection_periods'),
            ('events', pd.DataFrame(), 'events'),
            ('excluded_names', [], 'excluded_groups'),
            ('report_constants', {'N_CYCLES': 0, 'N_HOURS': 9}, 'report_constants'),
            ('report_constants', 'not a dictionary', 'report_constants'),
            ('sleep_cycle_param', {}, 'sleep_cycle_param'),
            ('artifact_parameters', '[]', 'artifact_parameters'),
        )
        with patch.object(self.node, 'compile_reports') as compile_reports:
            for name, value, plug in cases:
                with self.subTest(name=name, value=value):
                    with self.assertRaises(NodeInputException) as error:
                        self.node.compute(**{**kwargs, name: value})
                    self.assertEqual(error.exception.param_name, plug)
            compile_reports.assert_not_called()

    def test_compute_accepts_literal_parameter_dictionaries(self):
        cohort, _ = compute_reports(
            self.node, subject_info=self.subject, signals=self.signals,
            artifact_events=self.events, stages_cycles=self.stages_cycles,
            detection_periods=self.periods, events=events(),
            excluded_groups=None, excluded_names=None,
            report_constants="{'N_CYCLES': '2', 'N_HOURS': 1}",
            sleep_cycle_param=repr(CYCLES), artifact_parameters="{'custom': 'value'}",
        )
        self.assertIn('cyc2_analyzed_sec', cohort.columns)
        self.assertNotIn('cyc3_analyzed_sec', cohort.columns)
        self.assertNotIn('clock_h2_analyzed_sec', cohort.columns)
        self.assertEqual(cohort.loc[0, 'custom'], 'value')

    def test_exact_characteristics_and_one_row_per_selected_channel(self):
        cohort, details = self.compile()
        self.assertEqual(cohort['chan_label'].tolist(), ['C3', 'C4'])
        self.assertEqual(cohort['chan_fs'].tolist(), [4, 4])
        self.assertNotIn('channel', cohort.columns)
        self.assertNotIn('channel_sample_rate_Hz', cohort.columns)
        self.assertEqual(cohort['selected_channels'].tolist(), ['C3, C4'] * 2)
        self.assertEqual(details['amp_pkpk_uV'].tolist(), [4, 8])
        self.assertEqual(details['amp_rms_uV'].tolist(), [2, 4])
        self.assertEqual(details['rms_dur_uVsec'].tolist(), [2, 4])
        self.assertEqual(cohort['total_artifact_percent'].tolist(), [100, 0])
        self.assertEqual(cohort.iloc[0]['mean_duration_sec'], 1)
        self.assertEqual(cohort.iloc[0]['mean_amp_pkpk_uV'], 6)
        self.assertEqual(cohort.iloc[0]['mean_amp_rms_uV'], 3)
        self.assertEqual(cohort['sum_rms_dur_uVsec'].tolist(), [6, 0])
        self.assertTrue(pd.isna(cohort.iloc[1]['mean_amp_rms_uV']))
        self.assertEqual(cohort.iloc[0]['cyc_def_option'], CYCLES['defined_option'])
        self.assertEqual(cohort.iloc[0]['cyc_def_include_all_incomplete'], '1')
        self.assertEqual(cohort.iloc[0]['id1'], '001')
        self.assertFalse(any('freq' in column for column in details))
        self.assertEqual(cohort.iloc[0]['flatline_threshold_val'], 0.1)

    def test_channel_events_and_nonzero_segment_offsets(self):
        # A long event spans two contiguous signal blocks.
        signals = [
            signal('C3', [2] * 40, start=10),
            signal('C3', [-2] * 40, start=20),
            signal('C4', [4] * 80, start=10),
        ]
        cohort, details = self.compile(signals, events(
            ('art', 'long', 10, 20, 'C3'), ('art', 'long', 10, 20, 'C4'),
            ('art', 'long', 10, 20, 'Cz'),
        ))
        self.assertEqual(details['amp_rms_uV'].tolist(), [2, 4])
        self.assertEqual(details['amp_pkpk_uV'].tolist(), [4, 0])
        self.assertEqual(cohort['sum_rms_dur_uVsec'].tolist(), [40, 80])

    def test_empty_events(self):
        cohort, details = self.compile(detections=events())
        self.assertTrue(details.empty)
        self.assertEqual(details.columns.tolist(), [
            'filename', 'id1', 'id2', 'group', 'name', 'channel', 'start_sec',
            'duration_sec', 'stage', 'cycle', 'amp_pkpk_uV', 'amp_rms_uV', 'rms_dur_uVsec',
        ])
        self.assertEqual(cohort['total_artifact_percent'].tolist(), [0, 0])

    def test_artifacts_require_one_channel(self):
        for channel in ('', ' ', None, np.nan, 'C3, C4', ['C3', 'C4']):
            with self.subTest(channel=channel):
                with self.assertRaises(NodeInputException) as error:
                    self.compile(detections=events(('art', 'noise', 0, 1, channel)))
                self.assertEqual(error.exception.param_name, 'artifact_events')

        _, details = self.compile(detections=events(('art', 'noise', 0, 1, ' C3 ')))
        self.assertEqual(details['channel'].tolist(), ['C3'])

    def test_event_labels_use_onset_without_splitting(self):
        stages = events(
            ('stage', '2', 0, 10, ''), ('stage', '3', 10, 10, ''),
            ('stage', '5', 25, 10, ''),
            ('cycle', 'cycle', 30, 10, ''), ('cycle', 'cycle', 5, 10, ''),
            ('cycle', 'cycle', 15, 15, ''),
        )
        starts = [0, 5, 10, 19, 20, 25, 30, 35]
        detections = events(*(('art', 'noise', start, 2, 'C3') for start in starts))
        cohort, details = self.compile(
            signals=[signal('C3', [1] * 40, fs=1)], detections=detections,
            stages_cycles=stages, periods=events(('stage', 'run_det', 0, 40, '')),
            report_constants={'N_CYCLES': 1, 'N_HOURS': 1},
        )
        self.assertEqual(details['start_sec'].tolist(), starts)
        self.assertEqual(details['duration_sec'].tolist(), [2] * len(starts))
        self.assertEqual(details['stage'].fillna('').tolist(), ['2', '2', '3', '3', '', '5', '5', ''])
        self.assertEqual(details['cycle'].fillna(0).tolist(), [0, 1, 1, 2, 2, 2, 3, 3])
        self.assertEqual(cohort.loc[0, 'mean_duration_sec'], 2)

    def test_quality_intersections_exclusions_and_split_invariance(self):
        signals = [signal('C3', [1] * 90, fs=1), signal('C4', [1] * 90, fs=1)]
        stages = events(
            ('stage', '2', 0, 30, ''), ('stage', '3', 30, 30, ''),
            ('stage', '5', 60, 30, ''), ('cycle', 'cycle', 0, 45, ''),
            ('cycle', 'cycle', 45, 45, ''),
        )
        exclusions = events(
            ('bad', 'epoch', 25, 10, 'C3'), ('bad', 'epoch', 28, 4, 'C3'),
            ('other', 'epoch', 0, 10, 'C3'),
        )
        kwargs = dict(
            signals=signals, stages_cycles=stages,
            periods=events(('stage', 'run_det', 0, 90, '')),
            exclusions=exclusions, groups='bad', names='epoch',
        )
        unsplit, _ = self.compile(detections=events(('art', 'noise', 20, 50, 'C3')), **kwargs)
        split, _ = self.compile(detections=events(
            ('art', 'noise', 20, 10, 'C3'), ('art', 'noise', 30, 30, 'C3'),
            ('art', 'noise', 60, 10, 'C3'),
        ), **kwargs)
        row = split.iloc[0]
        self.assertEqual((row['total_analyzed_sec'], row['total_artifact_sec'], row['total_artifact_percent']),
                         (80, 40, 50))
        self.assertEqual((row['total_N2_analyzed_sec'], row['total_N2_artifact_sec']), (25, 5))
        self.assertEqual((row['total_N3_analyzed_sec'], row['total_N3_artifact_sec']), (25, 25))
        self.assertEqual((row['total_R_analyzed_sec'], row['total_R_artifact_sec']), (30, 10))
        self.assertEqual((row['cyc1_analyzed_sec'], row['cyc1_artifact_sec']), (35, 15))
        self.assertEqual((row['cyc2_analyzed_sec'], row['cyc2_artifact_sec']), (45, 25))
        self.assertTrue(pd.isna(row['total_N1_artifact_percent']))
        self.assertTrue(pd.isna(row['cyc3_artifact_percent']))
        self.assertEqual(split.iloc[1]['total_analyzed_sec'], 90)
        self.assertEqual(split.iloc[1]['total_artifact_percent'], 0)
        quality_columns = [column for column in split if column.endswith(('_analyzed_sec', '_artifact_sec', '_artifact_percent'))]
        pd.testing.assert_frame_equal(split[quality_columns], unsplit[quality_columns])

    def test_clock_hour_intersects_boundary_and_respects_detection_periods(self):
        signals = [signal('C3', [1] * 7200, fs=1)]
        stages = events(
            ('stage', '2', 0, 3600, ''), ('stage', '3', 3600, 3600, ''),
            ('cycle', 'cycle', 0, 7200, ''),
        )
        cohort, _ = self.compile(
            signals=signals, stages_cycles=stages,
            periods=events(('stage', 'run_det', 0, 3650, '')),
            detections=events(('art', 'noise', 3590, 20, 'C3')),
        )
        row = cohort.iloc[0]
        self.assertEqual((row['clock_h1_analyzed_sec'], row['clock_h1_artifact_sec']), (3600, 10))
        self.assertEqual((row['clock_h2_analyzed_sec'], row['clock_h2_artifact_sec']), (50, 10))
        self.assertEqual((row['clock_h2_N3_analyzed_sec'], row['clock_h2_N3_artifact_percent']), (50, 20))
        self.assertTrue(pd.isna(row['clock_h3_artifact_percent']))

    def test_unconverted_n4_is_not_in_n3_groupings(self):
        cohort, _ = self.compile(
            signals=[signal('C3', [1, 1], fs=1)],
            stages_cycles=events(('stage', '3', 0, 1, ''), ('stage', '4', 1, 1, '')),
            periods=events(('stage', 'run_det', 0, 2, '')),
            detections=events(('art', 'noise', 0, 2, 'C3')),
        )
        row = cohort.iloc[0]
        self.assertEqual(row['total_artifact_sec'], 2)
        for stage in ('N3', 'N2N3', 'NREM'):
            self.assertEqual(row[f'total_{stage}_artifact_sec'], 1)

    def test_extra_cycles_remain_in_total_without_extra_columns(self):
        stages = events(
            ('stage', '2', 0, 2, ''), ('cycle', 'cycle', 0, 1, ''),
            ('cycle', 'cycle', 1, 1, ''),
        )
        cohort, _ = self.compile(
            signals=[signal('C3', [1] * 8)], stages_cycles=stages,
            detections=events(('art', 'noise', 1, 1, 'C3')),
            report_constants={'N_CYCLES': 1, 'N_HOURS': 9},
        )
        row = cohort.iloc[0]
        self.assertEqual(row['sleep_cycle_count'], 2)
        self.assertEqual((row['cyc1_analyzed_sec'], row['cyc1_artifact_sec']), (1, 0))
        self.assertNotIn('cyc2_analyzed_sec', cohort.columns)
        self.assertEqual((row['total_analyzed_sec'], row['total_artifact_sec'], row['total_artifact_percent']),
                         (2, 1, 50))

    def test_discontinuous_signal_and_group_only_exclusion(self):
        signals = [signal('C3', [1] * 4, fs=1), signal('C3', [1] * 4, fs=1, start=6)]
        cohort, _ = self.compile(
            signals=signals, detections=events(('art', 'noise', 0, 4, 'C3')),
            stages_cycles=events(('stage', '2', 0, 10, '')),
            periods=events(('stage', 'run_det', 0, 10, '')),
            exclusions=events(('bad', 'epoch', 2, 6, 'C3')), groups='bad',
        )
        self.assertEqual(cohort.iloc[0]['total_analyzed_sec'], 4)
        self.assertEqual(cohort.iloc[0]['total_artifact_sec'], 2)
        self.assertEqual(cohort.iloc[0]['total_artifact_percent'], 50)

    def test_missing_exclusion_dictionary_entries_mean_no_exclusion(self):
        cohort, _ = self.compile(groups=None, names=None)
        self.assertEqual(cohort['total_artifact_percent'].tolist(), [100, 0])

    def test_extra_clock_hours_remain_in_total_without_extra_columns(self):
        cohort, _ = self.compile(
            signals=[signal('C3', [1] * 3602, fs=1)],
            detections=events(('art', 'noise', 3599, 3, 'C3')),
            stages_cycles=events(('stage', '2', 0, 3602, '')),
            periods=events(('stage', 'run_det', 0, 3602, '')),
            report_constants={'N_CYCLES': 6, 'N_HOURS': 1},
        )
        row = cohort.iloc[0]
        self.assertEqual((row['clock_h1_analyzed_sec'], row['clock_h1_artifact_sec']), (3600, 1))
        self.assertNotIn('clock_h2_analyzed_sec', cohort.columns)
        self.assertEqual((row['total_analyzed_sec'], row['total_artifact_sec']), (3602, 3))
        self.assertAlmostEqual(row['total_artifact_percent'], 300 / 3602)

    def test_bad_signal_coverage_or_samples_are_explicit_errors(self):
        for signals in (
            [signal('C3', [1, 1])],
            [signal('C3', [1, np.nan, 1, 1])],
            [signal('C3', [1, 1]), signal('C3', [1, 1], start=0.75)],
        ):
            with self.subTest(signals=signals):
                with self.assertRaises(NodeInputException):
                    self.compile(signals, events(('art', 'noise', 0, 1, 'C3')))
        self.assertTrue(self.node._log_manager.log.called)

    def test_exports_append_header_once_replace_details_and_reject_wrong_schema(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder)
            cohort_file = path / 'cohort.tsv'
            recording = str(path / 'recording.edf')
            kwargs = dict(
                recording_path=recording, subject_info=self.subject, signals=self.signals,
                artifact_events=self.events, sleep_cycle_param=CYCLES,
                stages_cycles=events(
                    ('stage', '2', 0, 1, ''), ('stage', '3', 1, 1, ''),
                    ('cycle', 'cycle', 0, 1, ''), ('cycle', 'cycle', 1, 1, ''),
                ), detection_periods=self.periods,
                events=events(), excluded_groups='', excluded_names='',
                report_constants=self.report_constants,
                artifact_parameters={'selection_stages': '1,2,3'},
                cohort_filename=str(cohort_file), export_artifacts='True',
            )
            self.node.compute(**kwargs)
            self.node.compute(**kwargs)
            self.assertEqual(len(pd.read_csv(cohort_file, sep='\t')), 4)
            cohort = pd.read_csv(cohort_file, sep='\t', dtype={'filename': str, 'id1': str, 'id2': str})
            for key, value in self.subject.items():
                self.assertEqual(cohort[key].tolist(), [value] * 4)
            text = cohort_file.read_text(encoding='utf-8')
            self.assertEqual(text.count('filename\tid1\tid2'), 1)
            detailed = path / 'artifacts_characteristics' / 'recording_artifacts.tsv'
            self.assertEqual(len(pd.read_csv(detailed, sep='\t')), 2)
            exported = pd.read_csv(detailed, sep='\t', dtype=str, keep_default_na=False)
            self.assertEqual(exported['stage'].tolist(), ['2', '3'])
            self.assertEqual(exported['cycle'].tolist(), ['1', '2'])
            self.assertTrue((path / 'cohort_info.tsv').exists())
            self.assertTrue(detailed.with_name('recording_artifacts_info.tsv').exists())
            cohort_info = pd.read_csv(path / 'cohort_info.tsv', sep='\t')
            detailed_info = pd.read_csv(detailed.with_name('recording_artifacts_info.tsv'), sep='\t')
            self.assertEqual(cohort_info['column'].tolist(), pd.read_csv(cohort_file, sep='\t').columns.tolist())
            self.assertEqual(detailed_info['column'].tolist(), pd.read_csv(detailed, sep='\t').columns.tolist())
            descriptions = cohort_info.set_index('column')['description']
            self.assertEqual(cohort['chan_label'].tolist(), ['C3', 'C4', 'C3', 'C4'])
            self.assertEqual(cohort['chan_fs'].tolist(), [4, 4, 4, 4])
            self.assertEqual(descriptions['chan_label'], 'The label of the channel.')
            self.assertEqual(descriptions['chan_fs'], 'The sampling rate (Hz) of the channel.')
            for info in (cohort_info, detailed_info):
                recording_descriptions = info.set_index('column')['description']
                self.assertEqual(recording_descriptions['filename'], 'Recording filename without path and extension.')
                self.assertEqual(recording_descriptions['id1'], 'First subject identifier.')
                self.assertEqual(recording_descriptions['id2'], 'Second subject identifier.')
            self.assertIn('Percentage of analyzed time', descriptions['total_artifact_percent'])
            self.assertEqual(descriptions['selection_stages'], 'selection stages')
            self.assertEqual(
                detailed_info.set_index('column').loc['amp_rms_uV', 'description'],
                'Root mean square of the filtered EEG samples in uV.',
            )
            self.assertEqual(detailed_info.set_index('column').loc['group', 'description'], 'Artifact event group.')
            self.assertEqual(detailed_info.set_index('column').loc['name', 'description'], 'Artifact event name.')
            self.assertIn('at the start', detailed_info.set_index('column').loc['stage', 'description'])
            self.assertIn('at the start', detailed_info.set_index('column').loc['cycle', 'description'])
            self.node.compute(**{**kwargs, 'artifact_events': events()})
            self.assertTrue(pd.read_csv(detailed, sep='\t').empty)
            before = cohort_file.read_bytes()
            with self.assertRaises(NodeInputException):
                self.node.compute(**{**kwargs, 'artifact_parameters': {'different_column': 1}})
            self.assertEqual(before, cohort_file.read_bytes())
            self.node.compute(**{**kwargs, 'cohort_filename': ''})
            self.assertTrue((path / 'recording_artifacts.tsv').exists())
            self.node.compute(**{**kwargs, 'export_artifacts': 'False'})


class GraphIntegrationTests(unittest.TestCase):
    def test_writer_exclusion_connection_with_and_without_reports(self):
        from ProcessWorker import ProcessWorkerMixin
        from CEAMSModules.PSGReader.PSGReaderManager import PSGReaderManager

        worker = SimpleNamespace(_managers=SimpleNamespace(
            pub_sub_manager=Mock(), cache_manager=Mock(), log_manager=Mock(),
        ))
        for enabled in (False, True):
            with self.subTest(enabled=enabled):
                process = deepcopy(TOOL)
                for node in process['process_params']['nodes']:
                    if node['identifier'] == CYCLES_ID:
                        node['activation_state'] = 'activated' if enabled else 'deactivated'
                with patch.object(PSGReaderManager, '_init_readers'):
                    graph, _ = ProcessWorkerMixin._init_graph(worker, process)
                writer = next(node for node in graph.nodes if node.__class__ is PSGWriter)
                combiner = next(node for node in graph.nodes
                                if node.identifier == '9fc526c1-399b-4efb-82da-86bfb5f918eb')
                self.assertNotIn('append_events', writer.inputs)
                self.assertNotIn('append_only_labels', writer.inputs)
                artifacts = events(('art', 'noise', 0, 1, 'C4'))
                splitter = next(node for node in graph.nodes
                                if node.identifier == '42772d40-9212-42e0-a80f-d71d6188618d')
                splitter.outputs['splitted_events'].value = artifacts
                details = next(node for node in graph.nodes if node.identifier == DETAILS_ID)
                inputs = {name: plug.value for name, plug in details.inputs.items()}
                with tempfile.TemporaryDirectory() as folder:
                    if enabled:
                        inputs.update(
                            subject_info={'filename': 'sample', 'id1': '', 'id2': ''},
                            signals=[signal('C4', [1] * 10, fs=1)], events=events(),
                            stages_cycles=events(('stage', '2', 0, 10, '')),
                            detection_periods=events(('stage', 'run_det', 0, 10, '')),
                            sleep_cycle_param=CYCLES, artifact_parameters={},
                            cohort_filename=str(Path(folder) / 'cohort.tsv'),
                            channel_exclusion={'enabled': True, 'cycles': ''},
                        )
                    for name, value in details.compute(**inputs).items():
                        details.outputs[name].value = value
                    if not enabled:
                        self.assertEqual(list(Path(folder).iterdir()), [])
                expected = events((CHANNEL_EXCLUSION_LABEL, CHANNEL_EXCLUSION_LABEL, 0, 10, 'C4')) if enabled else artifacts
                self.assertEqual(writer.inputs['events_to_remove'].value, [('art', 'noise')] if enabled else [])
                result = combiner.compute(**{name: plug.value for name, plug in combiner.inputs.items()})
                combiner.outputs['events'].value = result['events']
                pd.testing.assert_frame_equal(writer.inputs['new_events'].value, expected, check_dtype=False)

    def test_worker_loads_graph_and_delimiter_supplies_report_parameters(self):
        from ProcessWorker import ProcessWorkerMixin
        from CEAMSModules.PSGReader.PSGReaderManager import PSGReaderManager
        from CEAMSModules.PSGReader import commons

        process = deepcopy(TOOL)
        for node in process['process_params']['nodes']:
            if node['identifier'] in (DETAILS_ID, CYCLES_ID):
                node['activation_state'] = 'activated'
        worker = SimpleNamespace(_managers=SimpleNamespace(
            pub_sub_manager=Mock(), cache_manager=Mock(), log_manager=Mock(),
        ))
        # Reader extensions require the running application; no recording is opened here.
        with patch.object(PSGReaderManager, '_init_readers'):
            graph, _ = ProcessWorkerMixin._init_graph(worker, process)
        self.assertEqual(len(graph.evaluation_sequence), len(process['process_params']['nodes']))
        delimiter = next(node for node in graph.nodes if node.identifier == CYCLES_ID)
        stages = pd.DataFrame({
            'group': commons.sleep_stages_group,
            'name': ['2'] * 40 + ['5'] * 10,
            'start_sec': np.arange(50) * 30.0,
            'duration_sec': 30.0, 'channels': '',
        })
        reader = next(
            node for node in graph.nodes
            if node.identifier == '64feff16-15d2-4acf-b2e5-195412e476ba'
        )
        with tempfile.TemporaryDirectory() as folder:
            reader.outputs['filename'].value = str(Path(folder) / 'synthetic.edf')
            result = delimiter.compute(
                stages, delimiter.inputs['parameters'].value, delimiter.inputs['label'].value,
            )
            self.assertEqual(list(Path(folder).iterdir()), [])
        worker._managers.log_manager.log.assert_any_call(
            delimiter.identifier, 'WARNING : Sleep-Onset REM Period (SOREMP).',
        )
        self.assertTrue(result['sleep_cycles_epoch'])
        self.assertEqual(result['parameters_cycle']['defined_option'], 'Aeschbach 1993')
        node = next(node for node in graph.nodes if node.identifier == DETAILS_ID)
        self.assertIn('events', node.inputs)
        self.assertNotIn('excluded_events', node.inputs)
        self.assertEqual(NODES[DETAILS_ID]['inputs']['events']['connections'],
                         {'64feff16-15d2-4acf-b2e5-195412e476ba': 'events'})
        cohort, _ = compute_reports(
            node, subject_info={'filename': 'synthetic', 'id1': '', 'id2': ''},
            signals=[signal('C3', [1] * 4)], artifact_events=events(),
            stages_cycles=result['events_out'],
            detection_periods=events(('stage', 'run_det', 0, 1500, '')),
            events=events(), excluded_groups='', excluded_names='',
            report_constants={'N_CYCLES': 6, 'N_HOURS': 9},
            sleep_cycle_param=result['parameters_cycle'], artifact_parameters={},
        )
        self.assertEqual(cohort.iloc[0]['cyc_def_option'], 'Aeschbach 1993')

    def test_new_graph_edges_are_reciprocal_and_writer_receives_combined_events(self):
        combine_id = '9fc526c1-399b-4efb-82da-86bfb5f918eb'
        new_ids = {DETAILS_ID, CYCLES_ID, 'e58f1d51-195c-40a7-93bc-549321ecf3fd', combine_id}
        for source in NODES.values():
            for output, plug in source['outputs'].items():
                for target, inputs in plug['connections'].items():
                    if source['identifier'] in new_ids or target in new_ids:
                        for input_name in inputs:
                            self.assertEqual(
                                NODES[target]['inputs'][input_name]['connections'][source['identifier']], output,
                            )
        for target in new_ids:
            for input_name, plug in NODES[target]['inputs'].items():
                for source, output in plug['connections'].items():
                    self.assertIn(input_name, NODES[source]['outputs'][output]['connections'][target])
        writer = next(node for node in NODES.values() if node['cls'] == 'PSGWriter')
        self.assertEqual(writer['inputs']['new_events']['connections'], {combine_id: 'events'})
        self.assertEqual(NODES[combine_id]['inputs']['events1']['connections'],
                         {DETAILS_ID: 'filtered_artifact_events'})
        self.assertEqual(writer['inputs']['events_to_remove']['connections'], {DETAILS_ID: 'events_to_remove'})

    def test_reset_preserves_unmasked_filtered_eeg(self):
        reset_id = 'e58f1d51-195c-40a7-93bc-549321ecf3fd'
        source = NODES[DETAILS_ID]['inputs']['signals']['connections']
        self.assertEqual(NODES[reset_id]['inputs']['signals']['connections'], source)
        self.assertNotIn('a1e45d38-7bb0-4011-8bee-48bc27326634', NODES)
        reset = ResetSignalArtefact(graph=None)
        reset.activation_state = 'activated'
        reset._cache_manager = Mock()
        reset._log_manager = Mock()
        for value in ('NaN', '0'):
            with self.subTest(value=value):
                original = signal('C3', [1, -1, 2, -2, 3, -3, 4, -4])
                unaffected = signal('C4', [1] * 8)
                result = reset.compute(
                    [original, unaffected],
                    events(('art', 'noise', 0, 0.5, 'C3'), ('art', 'noise', 1, 1, 'C3')),
                    'art', 'noise', value,
                )['signals']
                self.assertIsNot(result[0], original)
                self.assertIs(result[1], unaffected)
                np.testing.assert_array_equal(original.samples, [1, -1, 2, -2, 3, -3, 4, -4])
                if value == 'NaN':
                    self.assertTrue(np.isnan(result[0].samples[:2]).all())
                    self.assertTrue(np.isnan(result[0].samples[4:]).all())
                else:
                    self.assertFalse(np.array_equal(result[0].samples, original.samples))
                np.testing.assert_array_equal(result[0].samples[2:4], original.samples[2:4])

    def test_sequential_resets_preserve_each_input(self):
        reset = ResetSignalArtefact(graph=None)
        reset.activation_state = 'activated'
        reset._cache_manager = Mock()
        reset._log_manager = Mock()
        original = [signal('C3', [1] * 8)]
        first = reset.compute(
            original, events(('art', 'noise', 0, 0.5, 'C3')), 'art', 'noise', 'NaN',
        )['signals']
        second = reset.compute(
            first, events(('art', 'noise', 1, 1, 'C3')), 'art', 'noise', 'NaN',
        )['signals']
        np.testing.assert_array_equal(original[0].samples, np.ones(8))
        self.assertTrue(np.isnan(first[0].samples[:2]).all())
        np.testing.assert_array_equal(first[0].samples[2:], np.ones(6))
        self.assertTrue(np.isnan(second[0].samples[:2]).all())
        self.assertTrue(np.isnan(second[0].samples[4:]).all())

    def test_full_signal_reset_preserves_input(self):
        reset = ResetSignalArtefact(graph=None)
        reset.activation_state = 'activated'
        reset._cache_manager = Mock()
        reset._log_manager = Mock()
        for value in ('0', 'NaN'):
            with self.subTest(value=value):
                original = signal('C3', [1] * 8)
                result = reset.compute(
                    [original], events(('art', 'noise', 0, 2, 'C3')), 'art', 'noise', value,
                )['signals'][0]
                np.testing.assert_array_equal(original.samples, np.ones(8))
                if value == '0':
                    np.testing.assert_array_equal(result.samples, np.zeros(8))
                else:
                    self.assertTrue(np.isnan(result.samples).all())

    def test_reset_without_modifications_reuses_input(self):
        reset = ResetSignalArtefact(graph=None)
        reset._cache_manager = Mock()
        reset._log_manager = Mock()
        original = [signal('C3', [1] * 8)]
        for state, detections in (
            ('bypass', events(('art', 'noise', 0, 1, 'C3'))),
            ('activated', events()),
            ('activated', events(('art', 'noise', 0, 1, 'C4'))),
        ):
            with self.subTest(state=state, detections=len(detections)):
                reset.activation_state = state
                result = reset.compute(original, detections, 'art', 'noise', 'NaN')
                self.assertIs(result['signals'], original)


class ChannelExclusionTests(unittest.TestCase):
    def setUp(self):
        self.node = ArtifactDetails(graph=None)
        self.node._log_manager = Mock()
        self.signals = [signal(channel, [1] * 100, fs=1) for channel in ('C3', 'C4', 'C5', 'C6')]
        self.stages_cycles = events(
            ('stage', '2', 0, 100, ''), ('cycle', 'cycle', 0, 20, ''),
            ('cycle', 'cycle', 20, 10, ''), ('cycle', 'cycle', 30, 10, ''),
        )
        self.artifacts = events(
            ('art', 'noise', 0, 10, 'C3'), ('art', 'noise', 20, 2, 'C4'),
            ('art', 'noise', 30, 2, 'C5'),
        )
        self.existing = events((CHANNEL_EXCLUSION_LABEL, CHANNEL_EXCLUSION_LABEL, 0, 100, 'C6'))

    def run_exclusion(self, settings, path, *, export=False, mask=True,
                      excluded_groups=None, excluded_names=None):
        return self.node.compute(
            recording_path=str(path.with_name('sample.edf')), subject_info={'filename': 'sample', 'id1': '', 'id2': ''},
            signals=self.signals, artifact_events=self.artifacts, stages_cycles=self.stages_cycles,
            detection_periods=events(('stage', 'run_det', 0, 100, '')),
            events=self.existing,
            excluded_groups=excluded_groups if excluded_groups is not None else (CHANNEL_EXCLUSION_LABEL if mask else ''),
            excluded_names=excluded_names if excluded_names is not None else (CHANNEL_EXCLUSION_LABEL if mask else ''),
            report_constants={'N_CYCLES': 3, 'N_HOURS': 1}, sleep_cycle_param=CYCLES,
            artifact_parameters={'artifact_output_new_event_group': 'art', 'artifact_output_new_event_name': 'noise'},
            cohort_filename=str(path), export_artifacts=export,
            channel_exclusion=settings,
        )

    def test_selected_cycles_within_report_and_masked_channel(self):
        settings = {'enabled': True, 'threshold': 10, 'stages': ['N2'], 'cycles': '2, 3'}
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'cohort.tsv'
            result = self.run_exclusion(settings, path)
            cohort = pd.read_csv(path, sep='\t').set_index('chan_label')
            self.assertEqual(result['channel_exclusion_events']['channels'].tolist(), ['C6', 'C3', 'C4', 'C5'])
            self.assertEqual(result['channel_exclusion_events']['duration_sec'].tolist(), [100] * 4)
            self.assertEqual(cohort.loc['C3', 'total_N2_artifact_percent'], 10)
            self.assertEqual(cohort.loc['C4', 'total_N2_artifact_percent'], 2)
            self.assertEqual(cohort.loc['C6', 'total_analyzed_sec'], 0)
            self.assertTrue(pd.isna(cohort.loc['C6', 'total_N2_artifact_percent']))
            self.assertEqual(cohort.loc['C4', 'cyc2_N2_artifact_percent'], 20)
            self.assertEqual(cohort.loc['C5', 'cyc3_N2_artifact_percent'], 20)
            self.assertEqual(cohort['channel_excluded'].iloc[:3].tolist(), [True] * 3)
            self.assertTrue(pd.isna(cohort.loc['C6', 'channel_excluded']))
            self.assertEqual(cohort['channel_previously_excluded'].tolist(), [False, False, False, True])
            self.assertEqual(cohort.loc['C3', 'channel_exclusion_threshold_percent'], 10)
            self.assertEqual(cohort.loc['C3', 'channel_exclusion_stages'], 'N2')
            self.assertEqual(cohort.loc['C3', 'channel_exclusion_cycles'], '2, 3')
            info = pd.read_csv(path.with_name('cohort_info.tsv'), sep='\t').set_index('column')
            self.assertIn('threshold', info.loc['channel_exclusion_threshold_percent', 'description'])
            self.assertIn('Blank when disabled', info.loc['channel_excluded', 'description'])
            disabled = self.run_exclusion({**settings, 'enabled': False}, path)
            self.assertTrue(disabled['channel_exclusion_events'].empty)
            appended = pd.read_csv(path, sep='\t', keep_default_na=False)
            self.assertEqual(appended['channel_excluded'].tolist()[4:], [''] * 4)

    def test_filter_after_cohort_statistics_and_reevaluate_previous_marker(self):
        self.signals = [signal(channel, [1] * 100, fs=1) for channel in ('T6', 'C3')]
        self.artifacts = events(('art', 'noise', 0, 10, 'T6'), ('art', 'noise', 20, 1, 'C3'))
        self.existing = events((CHANNEL_EXCLUSION_LABEL, CHANNEL_EXCLUSION_LABEL, 0, 100, 'C3'), (CHANNEL_EXCLUSION_LABEL, CHANNEL_EXCLUSION_LABEL, 0, 100, 'C9'),
                               ('art', 'noise', 2, 1, 'C9'))
        combiner = EventCombine(graph=None)
        combiner._cache_manager = Mock()
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'cohort.tsv'
            detail_path = path.parent / 'artifacts_characteristics' / 'sample_artifacts.tsv'
            for enabled in (False, True):
                result = self.run_exclusion({'enabled': enabled, 'cycles': ''}, path, export=True, mask=False)
                details = pd.read_csv(detail_path, sep='\t')
                self.assertEqual(details['channel'].tolist(), ['C3'] if enabled else ['T6', 'C3'])
            cohort = pd.read_csv(path, sep='\t')
            for column in ('total_N2_artifact_percent', 'mean_duration_sec', 'mean_amp_rms_uV'):
                self.assertEqual(cohort[column].tolist()[:2], cohort[column].tolist()[2:])
            self.assertEqual(cohort['channel_previously_excluded'].tolist(), [False, True] * 2)
            combined = combiner.compute(result['filtered_artifact_events'], '', result['channel_exclusion_events'], '',
                                        '', '', 'append', '', '', '')['events']
            self.assertEqual(combined.loc[combined.group == 'art', 'channels'].tolist(), ['C9', 'C3'])
            self.assertEqual(combined.loc[combined.group == CHANNEL_EXCLUSION_LABEL, 'channels'].tolist(), ['C9', 'T6'])
            self.assertEqual(result['events_to_remove'], [])
            self.existing = combined
            repeated = self.run_exclusion({'enabled': True, 'cycles': ''}, path, export=True, mask=False)
            self.assertFalse((repeated['channel_exclusion_events']['group'] == CHANNEL_EXCLUSION_LABEL).any())
            self.assertEqual(pd.read_csv(detail_path, sep='\t')['channel'].tolist(), ['C3'])

    def test_reevaluated_last_exclusion_is_removed_by_writer(self):
        self.signals = [signal('C3', [1] * 100, fs=1)]
        self.artifacts = events(('art', 'noise', 0, 1, 'C3'))
        self.existing = events((CHANNEL_EXCLUSION_LABEL, CHANNEL_EXCLUSION_LABEL, 0, 100, 'C3'))
        with tempfile.TemporaryDirectory() as folder:
            result = self.run_exclusion({'enabled': True, 'cycles': ''}, Path(folder) / 'cohort.tsv',
                                        mask=False)
        self.assertTrue(result['channel_exclusion_events'].empty)
        self.assertEqual(result['events_to_remove'], [(CHANNEL_EXCLUSION_LABEL, CHANNEL_EXCLUSION_LABEL)])
        self.assertEqual(result['filtered_artifact_events']['channels'].tolist(), ['C3'])
        with patch.object(sys.modules[PSGWriter.__module__], 'PSGReaderManager') as manager_class:
            writer = PSGWriter(graph=None)
        manager = manager_class.return_value
        manager.open_file.return_value = (True, None)
        manager.add_event.return_value = True
        writer._cache_manager = Mock()
        writer.compute('sample.edf', 'sample.edf', self.signals, result['filtered_artifact_events'],
                       result['events_to_remove'], True, False)
        manager.remove_events_by_name.assert_any_call(CHANNEL_EXCLUSION_LABEL, CHANNEL_EXCLUSION_LABEL)

    def test_selected_partial_exclusion_is_not_removed(self):
        self.signals = [signal('C6', [1] * 100, fs=1)]
        self.artifacts = events()
        self.existing = events((CHANNEL_EXCLUSION_LABEL, CHANNEL_EXCLUSION_LABEL, 0, 20, 'C6'))
        for groups, names in ((CHANNEL_EXCLUSION_LABEL, CHANNEL_EXCLUSION_LABEL), (CHANNEL_EXCLUSION_LABEL, ''), ('', CHANNEL_EXCLUSION_LABEL)):
            with self.subTest(groups=groups, names=names), tempfile.TemporaryDirectory() as folder:
                path = Path(folder) / 'cohort.tsv'
                result = self.run_exclusion({'enabled': True, 'cycles': ''}, path,
                                            excluded_groups=groups, excluded_names=names)
                cohort = pd.read_csv(path, sep='\t')
                self.assertFalse(cohort.loc[0, 'channel_excluded'])
                self.assertTrue(result['channel_exclusion_events'].empty)
                self.assertEqual(result['events_to_remove'], [])

    def test_unevaluable_or_disabled_exclusion_is_preserved(self):
        self.signals = [signal('C6', [1] * 100, fs=1)]
        self.artifacts = events()
        for settings in ({'enabled': False, 'cycles': ''},
                         {'enabled': True, 'stages': ['N3'], 'cycles': ''}):
            with self.subTest(settings=settings), tempfile.TemporaryDirectory() as folder:
                result = self.run_exclusion(settings, Path(folder) / 'cohort.tsv', mask=False)
                self.assertTrue(result['channel_exclusion_events'].empty)
                self.assertEqual(result['events_to_remove'], [])

    def test_masked_channel_without_detections_preserves_other_channels(self):
        self.existing = events((CHANNEL_EXCLUSION_LABEL, CHANNEL_EXCLUSION_LABEL, 0, 100, 'C6'), ('art', 'noise', 20, 1, 'C6'),
                               ('art', 'noise', 5, 1, 'C3'))
        self.artifacts = events()
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'cohort.tsv'
            result = self.run_exclusion({'enabled': True, 'cycles': ''}, path)
            cohort = pd.read_csv(path, sep='\t').set_index('chan_label')
            self.assertTrue(pd.isna(cohort.loc['C6', 'channel_excluded']))
            self.assertTrue(cohort.loc['C6', 'channel_previously_excluded'])
            self.assertFalse(cohort.loc['C3', 'channel_excluded'])
            self.assertEqual(result['filtered_artifact_events']['channels'].tolist(), ['C3'])
            self.assertTrue(result['channel_exclusion_events'].empty)
            self.assertEqual(result['events_to_remove'], [])

    def test_all_excluded_replaces_stale_artifacts_and_writes_empty_details(self):
        self.signals = [signal('T6', [1] * 100, fs=1)]
        self.artifacts = events(('art', 'noise', 0, 10, 'T6'))
        self.existing = events(('art', 'noise', 20, 2, 'T6'))
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'cohort.tsv'
            result = self.run_exclusion({'enabled': True, 'cycles': ''}, path, export=True)
            details = pd.read_csv(path.parent / 'artifacts_characteristics' / 'sample_artifacts.tsv', sep='\t')
            self.assertTrue(details.empty)
            self.assertIn('channel', details)
        combiner = EventCombine(graph=None)
        combiner._cache_manager = Mock()
        batch = combiner.compute(result['filtered_artifact_events'], '', result['channel_exclusion_events'], '',
                                 '', '', 'append', '', '', '')['events']
        pd.testing.assert_frame_equal(batch, events((CHANNEL_EXCLUSION_LABEL, CHANNEL_EXCLUSION_LABEL, 0, 100, 'T6')), check_dtype=False)
        with patch.object(sys.modules[PSGWriter.__module__], 'PSGReaderManager') as manager:
            writer = PSGWriter(graph=None)
        writer._cache_manager = Mock()
        manager.return_value.open_file.return_value = (True, None)
        writer.compute('sample.edf', 'sample.edf', None, batch, result['events_to_remove'], True, False)
        manager.return_value.remove_events_by_name.assert_any_call('noise', 'art')
        manager.return_value.add_event.assert_called_once_with(
            group=CHANNEL_EXCLUSION_LABEL, name=CHANNEL_EXCLUSION_LABEL, channels='T6', start_sec=0, duration_sec=100, montage_index=-1)

    def test_decision_ignores_unselected_stages_and_subthreshold_percentages(self):
        self.stages_cycles = events(('stage', '2', 0, 50, ''), ('stage', '3', 50, 50, ''))
        self.signals = [signal(channel, [1] * 2000, fs=20) for channel in ('C3', 'C4')]
        self.artifacts = events(('art', 'noise', 0, 4.95, 'C3'), ('art', 'noise', 50, 5, 'C4'))
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'cohort.tsv'
            settings = {'enabled': True, 'stages': ['N2'], 'cycles': ''}
            result = self.run_exclusion(settings, path)
            self.assertTrue(result['channel_exclusion_events'].empty)
            result = self.run_exclusion({**settings, 'stages': ['N2', 'N3']}, path)
            cohort = pd.read_csv(path, sep='\t')
            self.assertAlmostEqual(cohort.loc[0, 'total_N2_artifact_percent'], 9.9)
            self.assertEqual(cohort['channel_excluded'].tolist(), [False, False, False, True])
            self.assertEqual(result['channel_exclusion_events']['channels'].tolist(), ['C6', 'C4'])

    def test_empty_cycles_uses_totals_and_exact_threshold(self):
        with tempfile.TemporaryDirectory() as folder:
            result = self.run_exclusion(
                {'enabled': True, 'threshold': 10, 'stages': ['N2'], 'cycles': ''},
                Path(folder) / 'cohort.tsv',
            )
        self.assertEqual(result['channel_exclusion_events']['channels'].tolist(), ['C6', 'C3'])

    def test_combined_stages_and_missing_cycle(self):
        self.stages_cycles = events(
            ('stage', '2', 0, 50, ''), ('stage', '3', 50, 50, ''),
            ('cycle', 'cycle', 0, 100, ''),
        )
        self.artifacts = events(('art', 'noise', 50, 10, 'C3'))
        for stage in ('N2N3', 'NREM'):
            with self.subTest(stage=stage), tempfile.TemporaryDirectory() as folder:
                result = self.run_exclusion(
                    {'enabled': True, 'threshold': 10, 'stages': [stage], 'cycles': '3'},
                    Path(folder) / 'cohort.tsv',
                )
                self.assertEqual(result['channel_exclusion_events']['channels'].tolist(), ['C6', 'C3'])

    def test_cycles_beyond_report_are_rejected_before_computation_or_export(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'cohort.tsv'
            with patch.object(self.node, 'compile_reports') as compile_reports:
                with self.assertRaisesRegex(NodeInputException, 'report limit'):
                    self.run_exclusion(
                        {'enabled': True, 'threshold': 10, 'stages': ['N2'], 'cycles': '4'},
                        path,
                    )
                compile_reports.assert_not_called()
            self.assertFalse(path.exists())

    def test_zero_threshold_does_not_exclude_missing_data(self):
        with tempfile.TemporaryDirectory() as folder:
            result = self.run_exclusion(
                {'enabled': True, 'threshold': 0, 'stages': ['N2'], 'cycles': ''},
                Path(folder) / 'cohort.tsv',
            )
        self.assertEqual(result['channel_exclusion_events']['channels'].tolist(), ['C6', 'C3', 'C4', 'C5'])

    def test_invalid_settings_and_cohort_requirement(self):
        for settings in (
            {'enabled': True, 'threshold': 10, 'stages': [], 'cycles': ''},
            {'enabled': True, 'threshold': 10, 'stages': ['N2'], 'cycles': '1, 0'},
            {'enabled': True, 'threshold': 101, 'stages': ['N2'], 'cycles': ''},
        ):
            with self.subTest(settings=settings), tempfile.TemporaryDirectory() as folder:
                with self.assertRaises(NodeInputException):
                    self.run_exclusion(settings, Path(folder) / 'cohort.tsv')
        with self.assertRaises(NodeInputException):
            self.node.compute(
                '', {'filename': 's', 'id1': '', 'id2': ''}, self.signals, self.artifacts,
                self.stages_cycles, self.stages_cycles, self.existing, '', '',
                {'N_CYCLES': 1, 'N_HOURS': 1}, CYCLES, {}, '', True,
                {'enabled': True, 'threshold': 10, 'stages': ['N2'], 'cycles': ''},
            )

    def test_artifact_label_cannot_replace_channel_exclusions(self):
        self.artifacts = events((CHANNEL_EXCLUSION_LABEL, CHANNEL_EXCLUSION_LABEL, 0, 10, 'C3'))
        with tempfile.TemporaryDirectory() as folder:
            with self.assertRaisesRegex(NodeInputException, 'reserved'):
                self.run_exclusion({'enabled': False}, Path(folder) / 'cohort.tsv')

    def test_no_new_exclusions_does_not_rewrite_existing_annotations(self):
        with tempfile.TemporaryDirectory() as folder:
            result = self.run_exclusion(
                {'enabled': True, 'threshold': 100, 'stages': ['N2'], 'cycles': ''},
                Path(folder) / 'cohort.tsv',
            )
        self.assertTrue(result['channel_exclusion_events'].empty)

    def test_reserved_marker_identifies_previous_exclusion_regardless_of_duration(self):
        cohort = pd.DataFrame([
            {'chan_label': 'C3', 'total_N2_artifact_percent': 20},
            {'chan_label': 'C4', 'total_N2_artifact_percent': 20},
        ])
        previous = events((CHANNEL_EXCLUSION_LABEL, CHANNEL_EXCLUSION_LABEL, 0, 20, 'C3'), ('art', 'art_snooz_set1_NREM', 0, 100, 'C4'))
        result, remove = make_events(cohort, self.signals, previous,
                                     {'enabled': True, 'threshold': 10, 'stages': ['N2']}, [])
        self.assertFalse(remove)
        self.assertEqual(result['channels'].tolist(), ['C3', 'C4'])
        self.assertEqual(cohort['channel_previously_excluded'].tolist(), [True, False])
        self.assertEqual(result['duration_sec'].tolist(), [20, 100])
        repeated, remove = make_events(cohort, self.signals, result,
                                       {'enabled': True, 'threshold': 10, 'stages': ['N2']}, [])
        self.assertTrue(repeated.empty)
        self.assertFalse(remove)


class ExclusionWriterTests(unittest.TestCase):
    def test_edf_reinstatement_persists_with_and_without_other_exclusions(self):
        import config
        import pyedflib.highlevel
        from CEAMSModules.PSGReader.PSGReaderManager import PSGReaderManager

        platform = {'win32': 'windows', 'darwin': 'mac', 'linux': 'linux'}[sys.platform]
        reader_path = (Path(config.__file__).resolve().parents[1] / 'resources' / platform /
                       'extension' / 'PSGReader' / 'EdfReader.py')
        spec = importlib.util.spec_from_file_location('test_edf_reader', reader_path)
        reader_module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(reader_module)
        with patch.object(PSGReaderManager, '_init_readers'):
            writer = PSGWriter(graph=None)
        writer._cache_manager = Mock()
        manager = writer._psg_reader_manager
        manager.extensions['edf'] = reader_module.EdfReader
        c3 = signal('C3', [1] * 100, fs=1)
        for keep_other in (False, True):
            with self.subTest(keep_other=keep_other), tempfile.TemporaryDirectory() as folder:
                filename = str(Path(folder) / 'sample.edf')
                headers = pyedflib.highlevel.make_signal_headers(['C3', 'C9'], sample_frequency=1)
                pyedflib.highlevel.write_edf(filename, [np.zeros(100), np.zeros(100)], headers)
                initial = events((CHANNEL_EXCLUSION_LABEL, CHANNEL_EXCLUSION_LABEL, 0, 100, 'C3'))
                if keep_other:
                    initial = pd.concat([initial, events((CHANNEL_EXCLUSION_LABEL, CHANNEL_EXCLUSION_LABEL, 0, 100, 'C9'))], ignore_index=True)
                writer.compute(filename, filename, [c3], initial, [], True, False)
                self.assertTrue(manager.open_file(filename)[0])
                previous = manager.get_events()
                manager.close_file()
                cohort = pd.DataFrame([{'chan_label': 'C3', 'total_N2_artifact_percent': 1}])
                replacement, remove = make_events(
                    cohort, [c3], previous, {'enabled': True, 'threshold': 10, 'stages': ['N2']}, [],
                )
                writer.compute(filename, filename, [c3], replacement,
                               [(CHANNEL_EXCLUSION_LABEL, CHANNEL_EXCLUSION_LABEL)] if remove else [], True, False)
                self.assertTrue(manager.open_file(filename)[0])
                saved = manager.get_events()
                manager.close_file()
                self.assertEqual(saved['channels'].tolist(), ['C9'] if keep_other else [])
                if not keep_other:
                    writer.compute(filename, filename, [c3], events(('art', 'noise', 0, 1, 'C3')),
                                   [], True, False)
                    self.assertTrue(manager.open_file(filename)[0])
                    self.assertEqual(manager.get_events()['name'].tolist(), ['noise'])
                    manager.close_file()

    def test_external_append_preserves_old_annotations_and_replaces_artifacts(self):
        with patch.object(sys.modules[PSGWriter.__module__], 'PSGReaderManager') as manager_class:
            writer = PSGWriter(graph=None)
        manager = manager_class.return_value
        manager.open_file.return_value = (True, None)
        manager.add_event.return_value = True
        writer._cache_manager = Mock()
        existing = [
            {'group': CHANNEL_EXCLUSION_LABEL, 'name': CHANNEL_EXCLUSION_LABEL, 'start_sec': 0, 'duration_sec': 100, 'channels': 'C3'},
            {'group': CHANNEL_EXCLUSION_LABEL, 'name': CHANNEL_EXCLUSION_LABEL, 'start_sec': 0, 'duration_sec': 100, 'channels': 'C9'},
            {'group': 'art', 'name': 'noise', 'start_sec': 0, 'duration_sec': 1, 'channels': 'C3'},
        ]
        previous = events(*[tuple(event[column] for column in
                                 ('group', 'name', 'start_sec', 'duration_sec', 'channels'))
                            for event in existing])
        def remove(name, group):
            existing[:] = [event for event in existing if (event['group'], event['name']) != (group, name)]
        manager.remove_events_by_name.side_effect = remove
        manager.add_event.side_effect = lambda **event: existing.append(event) or True
        c4 = signal('C4', [1] * 100, fs=1)
        c4.montage_index = 4
        cohort = pd.DataFrame([{'chan_label': 'C4', 'total_N2_artifact_percent': 20}])
        exclusions, remove = make_events(cohort, [c4], previous,
                                         {'enabled': True, 'threshold': 10, 'stages': ['N2']}, [])
        self.assertFalse(remove)
        combiner = EventCombine(graph=None)
        combiner._cache_manager = Mock()
        combined = combiner.compute(events(('art', 'noise', 0, 1, 'C4')), '', exclusions, '',
                                    '', '', 'append', '', '', '')['events']
        writer.compute(
            'sample.edf', 'sample.edf', [c4], combined, [], True, False,
        )
        manager.save_file.assert_called_once()
        self.assertEqual([event['channels'] for event in existing if event['group'] == CHANNEL_EXCLUSION_LABEL],
                         ['C3', 'C9', 'C4'])
        self.assertEqual([(event['channels'], event['duration_sec']) for event in existing
                          if event['group'] == CHANNEL_EXCLUSION_LABEL], [('C3', 100), ('C9', 100), ('C4', 100)])
        self.assertEqual({call.args for call in manager.remove_events_by_name.call_args_list},
                         {('noise', 'art'), (CHANNEL_EXCLUSION_LABEL, CHANNEL_EXCLUSION_LABEL)})
        before = deepcopy(existing)
        manager.remove_events_by_name.reset_mock()
        writer.compute('sample.edf', 'sample.edf', [c4], events(), [], True, False)
        self.assertEqual(existing, before)
        manager.remove_events_by_name.assert_not_called()


class ExcludedSpectralWindowsTests(unittest.TestCase):
    def test_too_few_unmasked_windows_raise_explicit_error(self):
        detector = SpectralDetector(graph=None)
        detector.activation_state = 'activated'
        detector._cache_manager = Mock()
        detector._log_manager = Mock()
        psd = {'psd': np.ones((10, 2)), 'freq_bins': np.array([1, 2]),
               'start_time': 0, 'end_time': 10, 'win_step': 1, 'win_len': 1}
        with patch.object(detector, 'extract_psd_from_event',
                          return_value=(np.full(10, np.nan), np.arange(10))):
            with self.assertRaisesRegex(NodeRuntimeException, 'valid spectral windows'):
                detector.compute(
                    [psd], 'art', 'noise', '1', '2', '0', '', '', '2',
                    'x epochs STD', 'above', events(('stage', '2', 0, 10, '')),
                    '', events(), '',
                )


class GraphBus:
    """Synchronous input-port ping behavior used by Snooz's pub/sub manager."""

    def __init__(self):
        self.nodes = deepcopy(NODES)
        self.subscribers = {}

    def subscribe(self, subscriber, topic):
        self.subscribers.setdefault(topic, []).append(subscriber)

    def publish(self, sender, topic, message):
        identifier, field = topic.split('.', 1)
        if field == 'get_report_cycle_limit':
            for subscriber in self.subscribers.get(topic, []):
                if subscriber is not sender:
                    subscriber.on_topic_update(topic, message, sender)
        elif field == 'get_activation_state':
            sender.on_topic_response(topic, self.nodes[identifier]['activation_state'], self)
        elif field == 'activation_state_change':
            self.nodes[identifier]['activation_state'] = message
        elif message == 'ping':
            sender.on_topic_response(topic, self.nodes[identifier]['inputs'][field]['value'], self)
        else:
            self.nodes[identifier]['inputs'][field]['value'] = message


class HoursCyclesTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QtWidgets.QApplication.instance() or QtWidgets.QApplication([])

    def setUp(self):
        self.bus = GraphBus()
        self.step = self.make_step()

    def make_step(self):
        return HoursCyclesStep(
            parent_node=None, pub_sub_manager=self.bus,
            context_manager=SimpleNamespace(topic='context'), process_manager=None,
            asset_manager=None,
        )

    def tearDown(self):
        self.step.close()

    def test_output_config_discovers_page_and_loads_defaults(self):
        output = next(step for step in TOOL['tool_params']['steps'] if step['name'] == 'Output Files')
        config = next(item for item in output['configs']['list'] if item['name'] == 'Hours and Cycles')
        name = config['custom_step_name']
        module = importlib.import_module(f'CEAMSTools.DetectArtifacts.{name}.{name}')
        self.assertIs(getattr(module, name), HoursCyclesStep)
        self.step.load_settings()
        self.assertEqual((self.step.spinBox_cycles.value(), self.step.spinBox_hours.value()), (6, 9))

    def test_applied_limits_reload_and_control_report_columns_not_totals(self):
        self.step.load_settings()
        self.step.spinBox_cycles.setValue(2)
        self.step.spinBox_hours.setValue(3)
        self.step.on_apply_settings()
        inputs = self.bus.nodes[DETAILS_ID]['inputs']
        constants = inputs['report_constants']['value']
        self.assertEqual(constants, {'N_CYCLES': 2, 'N_HOURS': 3})

        inputs['report_constants']['value'] = json.loads(json.dumps(constants))
        reloaded = self.make_step()
        try:
            reloaded.load_settings()
            self.assertEqual((reloaded.spinBox_cycles.value(), reloaded.spinBox_hours.value()), (2, 3))
        finally:
            reloaded.close()

        node = ArtifactDetails(graph=None)
        node._log_manager = Mock()
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'cohort.tsv'
            node.compute(
                recording_path='', subject_info={'filename': 'recording', 'id1': '', 'id2': ''},
                signals=[signal('C3', [1] * 10802, fs=1)],
                artifact_events=events(('art', 'noise', 10800, 2, 'C3')),
                stages_cycles=events(
                    ('stage', '2', 0, 10802, ''), ('cycle', 'cycle', 0, 1, ''),
                    ('cycle', 'cycle', 1, 1, ''), ('cycle', 'cycle', 2, 10800, ''),
                ),
                detection_periods=events(('stage', 'run_det', 0, 10802, '')),
                events=events(), excluded_groups='', excluded_names='',
                report_constants=inputs['report_constants']['value'], sleep_cycle_param=CYCLES,
                artifact_parameters={}, cohort_filename=str(path), export_artifacts=False,
            )
            cohort = pd.read_csv(path, sep='\t')
        self.assertIn('cyc2_analyzed_sec', cohort.columns)
        self.assertNotIn('cyc3_analyzed_sec', cohort.columns)
        self.assertIn('clock_h3_analyzed_sec', cohort.columns)
        self.assertNotIn('clock_h4_analyzed_sec', cohort.columns)
        self.assertEqual((cohort.loc[0, 'total_analyzed_sec'], cohort.loc[0, 'total_artifact_sec']),
                         (10802, 2))

    def test_existing_large_limits_are_not_silently_clamped(self):
        inputs = self.bus.nodes[DETAILS_ID]['inputs']
        inputs['report_constants']['value'] = repr({'N_CYCLES': 13, 'N_HOURS': 49})
        self.step.load_settings()
        self.assertEqual((self.step.spinBox_cycles.value(), self.step.spinBox_hours.value()), (13, 49))
        self.step.on_apply_settings()
        self.assertEqual(inputs['report_constants']['value'], {'N_CYCLES': 13, 'N_HOURS': 49})

    def test_invalid_saved_limits_are_rejected(self):
        inputs = self.bus.nodes[DETAILS_ID]['inputs']
        for constants in (
            {'N_CYCLES': 6, 'N_HOURS': 0},
            {'N_CYCLES': 1.5, 'N_HOURS': 9},
        ):
            with self.subTest(constants=constants):
                inputs['report_constants']['value'] = constants
                with self.assertRaises(ValueError):
                    self.step.load_settings()


class OutputFilesTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QtWidgets.QApplication.instance() or QtWidgets.QApplication([])

    def setUp(self):
        self.bus = GraphBus()
        parent = SimpleNamespace(
            create_settings_view=lambda: ArtifactDetailsSettingsView(
                SimpleNamespace(identifier=DETAILS_ID), self.bus,
            ),
        )
        manager = SimpleNamespace(get_node_by_id=lambda identifier: parent)
        self.step = OutputFilesStep(
            parent_node=None, pub_sub_manager=self.bus,
            context_manager=SimpleNamespace(topic='context'), process_manager=manager,
            asset_manager=None,
        )
        self.step.load_settings()

    def tearDown(self):
        self.step.close()

    def test_channel_exclusion_requires_cohort_report(self):
        exclusion = self.step._exclusion_view
        self.assertFalse(exclusion.exclude_channels_checkBox.isEnabled())
        self.assertFalse(exclusion.exclude_channels_checkBox.isChecked())
        self.assertFalse(exclusion.exclusion_settings.isEnabled())
        self.assertEqual(exclusion.threshold_spinBox.value(), 10)
        self.assertEqual(exclusion.cycles_lineEdit.text(), '1, 2')
        self.assertEqual(
            [exclusion.stage_w_checkBox.isChecked(), exclusion.stage_n1_checkBox.isChecked(),
             exclusion.stage_n2_checkBox.isChecked(), exclusion.stage_n3_checkBox.isChecked(),
             exclusion.stage_r_checkBox.isChecked(), exclusion.stage_unscored_checkBox.isChecked(),
             exclusion.stage_n2n3_checkBox.isChecked(), exclusion.stage_nrem_checkBox.isChecked()],
            [False, False, True, False, False, False, False, False],
        )
        self.step._view.checkBox_artifact_file.setChecked(True)
        exclusion.exclude_channels_checkBox.click()
        self.assertFalse(exclusion.exclude_channels_checkBox.isChecked())
        self.assertFalse(exclusion.exclude_channels_checkBox.isEnabled())
        self.step._view.checkBox_cohort_file.setChecked(True)
        self.assertTrue(exclusion.exclude_channels_checkBox.isEnabled())
        exclusion.exclude_channels_checkBox.click()
        self.assertTrue(exclusion.exclusion_settings.isEnabled())
        exclusion.stage_n2n3_checkBox.setChecked(True)
        exclusion.stage_nrem_checkBox.setChecked(True)
        self.assertTrue(exclusion.stage_n2n3_checkBox.isChecked())
        self.assertTrue(exclusion.stage_nrem_checkBox.isChecked())
        exclusion.threshold_spinBox.setValue(20)
        exclusion.cycles_lineEdit.setText('2, 4')
        self.step._view.checkBox_cohort_file.setChecked(False)
        self.assertFalse(exclusion.exclude_channels_checkBox.isEnabled())
        self.assertFalse(exclusion.exclude_channels_checkBox.isChecked())
        self.assertFalse(exclusion.exclusion_settings.isEnabled())
        self.step._view.checkBox_cohort_file.setChecked(True)
        self.assertFalse(exclusion.exclude_channels_checkBox.isChecked())
        self.assertEqual(exclusion.threshold_spinBox.value(), 20)
        self.assertEqual(exclusion.cycles_lineEdit.text(), '2, 4')

    def test_cohort_help_mark_remains_available_when_exclusion_disabled(self):
        from commons.tooltip_help_decorator import decorate_tooltip_help_marks

        self.step.show()
        decorate_tooltip_help_marks(self.step)
        QtWidgets.QApplication.processEvents()
        label = self.step._exclusion_view.cohort_required_label
        mark = label._snooz_help_mark
        self.assertTrue(mark.isVisible())
        self.assertTrue(mark.isEnabled())
        self.assertIs(mark.parentWidget(), label)
        self.assertGreaterEqual(mark.x(), label.fontMetrics().horizontalAdvance(label.text()))
        self.assertLessEqual(mark.x() + mark.width(), label.width())
        self.assertLessEqual(mark.y() + mark.height(), label.height())
        self.assertIn('Export cohort report', mark.toolTip())
        self.assertTrue(self.step._exclusion_view.annotation_writing_warning.isVisible())
        self.assertIn('art_snooz_channel', self.step._exclusion_view.excluded_annotation_help.text())

    def test_loading_cohort_report_enables_channel_exclusion(self):
        self.bus.nodes[DETAILS_ID]['inputs']['cohort_filename']['value'] = 'cohort.tsv'
        self.step.load_settings()
        self.assertTrue(self.step._exclusion_view.exclude_channels_checkBox.isEnabled())

    def test_exclusion_settings_round_trip_and_empty_cycles(self):
        self.step._view.checkBox_cohort_file.setChecked(True)
        self.step._view.cohort_lineedit.setText('cohort.tsv')
        view = self.step._exclusion_view
        view.exclude_channels_checkBox.setChecked(True)
        view.threshold_spinBox.setValue(12.5)
        view.stage_nrem_checkBox.setChecked(True)
        view.cycles_lineEdit.clear()
        self.assertTrue(self.step.on_validate_settings())
        self.step.on_apply_settings()
        saved = ast.literal_eval(self.bus.nodes[DETAILS_ID]['inputs']['channel_exclusion']['value'])
        self.assertEqual(saved, {'enabled': True, 'threshold': 12.5, 'stages': ['N2', 'NREM'], 'cycles': ''})
        view.exclude_channels_checkBox.setChecked(False)
        view.threshold_spinBox.setValue(5)
        view.stage_nrem_checkBox.setChecked(False)
        view.cycles_lineEdit.setText('3')
        self.step.load_settings()
        self.assertTrue(view.exclude_channels_checkBox.isChecked())
        self.assertEqual(view.threshold_spinBox.value(), 12.5)
        self.assertTrue(view.stage_nrem_checkBox.isChecked())
        self.assertEqual(view.cycles_lineEdit.text(), '')

    def test_invalid_exclusion_settings_are_rejected(self):
        self.step._view.checkBox_cohort_file.setChecked(True)
        self.step._view.cohort_lineedit.setText('cohort.tsv')
        view = self.step._exclusion_view
        view.exclude_channels_checkBox.setChecked(True)
        with patch.object(sys.modules[OutputFilesStep.__module__], 'WarningDialog'):
            view.cycles_lineEdit.setText('1, 0')
            self.assertFalse(self.step.on_validate_settings())
            view.cycles_lineEdit.clear()
            view.stage_n2_checkBox.setChecked(False)
            self.assertFalse(self.step.on_validate_settings())

    def test_exclusion_cycles_are_limited_by_report_before_run(self):
        self.step.load_settings()
        self.step._view.checkBox_cohort_file.setChecked(True)
        self.step._view.cohort_lineedit.setText('cohort.tsv')
        view = self.step._exclusion_view
        view.exclude_channels_checkBox.setChecked(True)
        view.cycles_lineEdit.setText('1, 2')
        constants = self.bus.nodes[DETAILS_ID]['inputs']['report_constants']
        constants['value'] = {'N_CYCLES': 1, 'N_HOURS': 9}
        with patch.object(sys.modules[OutputFilesStep.__module__], 'WarningDialog') as warning:
            self.assertFalse(self.step.on_validate_settings())
            self.assertIn('report limit (1)', warning.call_args.args[0])
        constants['value'] = "{'N_CYCLES': 2, 'N_HOURS': 9}"
        self.assertTrue(self.step.on_validate_settings())
        view.cycles_lineEdit.clear()
        constants['value'] = {'N_CYCLES': 1, 'N_HOURS': 9}
        self.assertTrue(self.step.on_validate_settings())
        view.cycles_lineEdit.setText('99')
        view.exclude_channels_checkBox.setChecked(False)
        self.assertTrue(self.step.on_validate_settings())

    def test_exclusion_validation_uses_unapplied_hours_cycles_limit(self):
        hours_step = HoursCyclesStep(
            parent_node=None, pub_sub_manager=self.bus,
            context_manager=SimpleNamespace(topic='context'), process_manager=None,
            asset_manager=None,
        )
        try:
            hours_step.load_settings()
            self.step.load_settings()
            self.step._view.checkBox_cohort_file.setChecked(True)
            self.step._view.cohort_lineedit.setText('cohort.tsv')
            self.step._exclusion_view.exclude_channels_checkBox.setChecked(True)
            self.step._exclusion_view.cycles_lineEdit.setText('1, 2')
            hours_step.spinBox_cycles.setValue(1)
            with patch.object(sys.modules[OutputFilesStep.__module__], 'WarningDialog'):
                self.assertFalse(self.step.on_validate_settings())
            hours_step.spinBox_cycles.setValue(2)
            self.assertTrue(self.step.on_validate_settings())
            self.assertEqual(
                self.bus.nodes[DETAILS_ID]['inputs']['report_constants']['value']['N_CYCLES'], 6,
            )
        finally:
            hours_step.close()

    def test_reserved_exclusion_label_is_rejected_without_reports(self):
        inputs = self.bus.nodes[EVENT_OUTPUTS['artifact_output']]['inputs']
        inputs['new_event_group']['value'] = CHANNEL_EXCLUSION_LABEL
        inputs['new_event_name']['value'] = CHANNEL_EXCLUSION_LABEL
        with self.assertRaisesRegex(RuntimeError, 'reserved'):
            self.step.on_apply_settings()

    def test_saved_settings_real_thresholds_and_independent_exports(self):
        self.step._view.checkBox_cohort_file.setChecked(True)
        self.step._view.cohort_lineedit.setText('cohort')
        self.step._view.checkBox_artifact_file.setChecked(True)
        flatline = self.bus.nodes[DETECTORS['flatline']]
        flatline['inputs']['threshold_val']['value'] = '0.123'
        self.bus.nodes[DETECTORS['power_line_relative']]['activation_state'] = 'bypass'
        self.step.on_apply_settings()
        inputs = self.bus.nodes[DETAILS_ID]['inputs']
        self.assertEqual(inputs['cohort_filename']['value'], 'cohort.tsv')
        params = ast.literal_eval(inputs['artifact_parameters']['value'])
        self.assertEqual(params['flatline_threshold_val'], '0.123')
        self.assertEqual(params['power_line_activation'], 'bypass')
        self.assertEqual(self.bus.nodes[CYCLES_ID]['activation_state'], 'activated')
        self.step._view.checkBox_cohort_file.setChecked(False)
        self.step.on_apply_settings()
        self.assertEqual(inputs['cohort_filename']['value'], '')
        self.assertEqual(self.bus.nodes[DETAILS_ID]['activation_state'], 'activated')
        self.step._view.checkBox_artifact_file.setChecked(False)
        self.step.on_apply_settings()
        self.assertEqual(self.bus.nodes[DETAILS_ID]['activation_state'], 'activated')
        self.assertEqual(self.bus.nodes[CYCLES_ID]['activation_state'], 'deactivated')
        self.step._view.checkBox_cohort_file.setChecked(True)
        self.step._view.cohort_lineedit.setText('restored.tsv')
        self.step.on_apply_settings()
        self.step._view.cohort_lineedit.clear()
        self.step.load_settings()
        self.assertEqual(self.step._view.cohort_lineedit.text(), 'restored.tsv')

    def test_detector_report_uses_ui_thresholds_and_event_labels(self):
        self.step._view.checkBox_cohort_file.setChecked(True)
        self.step._view.cohort_lineedit.setText('cohort')
        thresholds = {
            'flatline': ('flatline_threshold_val', '0.21'),
            'high_freq_absolute': ('high_freq_burst_thresholdA', '1'),
            'high_freq_relative': ('high_freq_burst_thresholdB', '2'),
            'high_freq_ratio': ('high_freq_burst_thresholdC', '3'),
            'persistent_noise': ('persistent_noise_thresholdA', '4'),
            'persistent_noise_ratio': ('persistent_noise_thresholdB', '5'),
            'power_line_absolute': ('power_line_thresholdA', '6'),
            'power_line_relative': ('power_line_thresholdB', '7'),
            'baseline_variation': ('baseline_variation_threshold_val', '8'),
            'muscle_eeg_alone': ('muscle_thresholdA', '9'),
            'muscle_emg': ('muscle_thresholdB', '10'),
            'muscle_eeg': ('muscle_thresholdC', '11'),
        }
        expected = {}
        for detector, (column, value) in thresholds.items():
            self.bus.nodes[DETECTORS[detector]]['inputs']['threshold_val']['value'] = value
            expected[column] = value
        labels = (
            ('flatline', DETECTORS['flatline'], 'event_group', 'event_name'),
            ('high_freq_burst', EVENT_OUTPUTS['high_freq_output'], 'new_event_group', 'new_event_name'),
            ('persistent_noise', EVENT_OUTPUTS['persistent_noise_output'], 'new_event_group', 'new_event_name'),
            ('power_line', EVENT_OUTPUTS['power_line_output'], 'new_event_group', 'new_event_name'),
            ('baseline_variation', DETECTORS['baseline_variation'], 'event_group', 'event_name'),
        )
        for prefix, identifier, group_field, name_field in labels:
            inputs = self.bus.nodes[identifier]['inputs']
            inputs[group_field]['value'] = f'{prefix}_group'
            inputs[name_field]['value'] = f'{prefix}_name'
            expected[f'{prefix}_event_group'] = f'{prefix}_group'
            expected[f'{prefix}_event_name'] = f'{prefix}_name'
        muscle = self.bus.nodes[DETECTORS['muscle_eeg_alone']]['inputs']
        muscle['event_group']['value'] = 'muscle_group'
        muscle['event_name']['value'] = 'muscle_eeg_name'
        self.bus.nodes[EVENT_OUTPUTS['muscle_output']]['inputs']['new_event_name']['value'] = 'muscle_combined_name'
        expected.update({
            'muscle_event_group': 'muscle_group',
            'muscle_event_name_eeg': 'muscle_eeg_name',
            'muscle_event_name_eeg_emg': 'muscle_combined_name',
        })
        for prefix, detector in (
            ('flatline', 'flatline'), ('high_freq_burst', 'high_freq_absolute'),
            ('persistent_noise', 'persistent_noise'), ('power_line', 'power_line_relative'),
            ('baseline_variation', 'baseline_variation'), ('muscle', 'muscle_eeg_alone'),
        ):
            self.bus.nodes[DETECTORS[detector]]['activation_state'] = 'bypass'
            expected[f'{prefix}_activation'] = 'bypass'
        self.bus.nodes[DETECTORS['power_line_relative']]['inputs']['low_freq']['value'] = '49'
        expected['power_line_frequency'] = 50

        self.step.on_apply_settings()
        params = ast.literal_eval(self.bus.nodes[DETAILS_ID]['inputs']['artifact_parameters']['value'])
        other_columns = {
            'artifact_output_new_event_group', 'artifact_output_new_event_name',
            'bandpass_activation_state', 'bandpass_type', 'bandpass_cutoff',
            'notch_activation_state', 'notch_type', 'notch_cutoff',
            'selection_stages', 'selection_in_cycle', 'selection_exclude_nremp', 'selection_exclude_remp',
        }
        self.assertEqual(set(params), set(expected) | other_columns)
        self.assertEqual({key: params[key] for key in expected}, expected)
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'cohort.tsv'
            node = ArtifactDetails(graph=None)
            node._log_manager = Mock()
            node.compute(
                recording_path='', subject_info={'filename': 'sample', 'id1': '', 'id2': ''},
                signals=[signal('C3', [1] * 8)], artifact_events=events(),
                stages_cycles=events(('stage', '2', 0, 2, '')),
                detection_periods=events(('stage', 'run_det', 0, 2, '')),
                events=events(), excluded_groups='', excluded_names='',
                report_constants={'N_CYCLES': 6, 'N_HOURS': 9},
                sleep_cycle_param=CYCLES, artifact_parameters=params,
                cohort_filename=str(path), export_artifacts=False,
            )
            cohort = pd.read_csv(path, sep='\t', dtype=str, keep_default_na=False)
            self.assertEqual({key: cohort.loc[0, key] for key in expected},
                             {key: str(value) for key, value in expected.items()})
            info = pd.read_csv(path.with_name('cohort_info.tsv'), sep='\t').set_index('column')
            for column in expected:
                self.assertNotEqual(info.loc[column, 'description'], column.replace('_', ' '))
            self.assertIn('25-64 Hz', info.loc['high_freq_burst_thresholdC', 'description'])

        self.bus.nodes[DETECTORS['power_line_relative']]['inputs']['low_freq']['value'] = '59'
        self.step.on_apply_settings()
        params = ast.literal_eval(self.bus.nodes[DETAILS_ID]['inputs']['artifact_parameters']['value'])
        self.assertEqual(params['power_line_frequency'], 60)
        self.bus.nodes[DETECTORS['power_line_relative']]['inputs']['low_freq']['value'] = 'invalid'
        with self.assertRaisesRegex(RuntimeError, 'Invalid power line detector frequency'):
            self.step.on_apply_settings()

    def test_missing_cohort_path_is_rejected(self):
        self.step._view.checkBox_cohort_file.setChecked(True)
        with patch.object(sys.modules[ArtifactDetailsSettingsView.__module__], 'WarningDialog'):
            self.assertFalse(self.step.on_validate_settings())


if __name__ == '__main__':
    unittest.main()
