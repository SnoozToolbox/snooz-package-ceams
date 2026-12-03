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
from CEAMSModules.AliasSignals import AliasSignals
from CEAMSModules.ArtifactDetails import ArtifactDetails, ArtifactDetailsSettingsView
from CEAMSModules.FilterSignal import FilterSignal
from CEAMSModules.PSGReader.SignalModel import SignalModel
from CEAMSModules.Resample import Resample
from CEAMSModules.ResetSignalArtefact import ResetSignalArtefact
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

    def test_new_graph_edges_are_reciprocal_and_writer_still_receives_same_events(self):
        new_ids = {DETAILS_ID, CYCLES_ID, 'e58f1d51-195c-40a7-93bc-549321ecf3fd'}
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
        self.assertEqual(writer['inputs']['new_events']['connections'], NODES[DETAILS_ID]['inputs']['artifact_events']['connections'])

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


class GraphBus:
    """Synchronous input-port ping behavior used by Snooz's pub/sub manager."""

    def __init__(self):
        self.nodes = deepcopy(NODES)

    def subscribe(self, *args):
        pass

    def publish(self, sender, topic, message):
        identifier, field = topic.split('.', 1)
        if field == 'get_activation_state':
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
        self.assertEqual(self.bus.nodes[DETAILS_ID]['activation_state'], 'deactivated')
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
