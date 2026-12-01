"""Run with the Snooz Python environment and modules/tools on PYTHONPATH."""

import ast
from copy import deepcopy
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
from CEAMSModules.ArtifactDetails import ArtifactDetails, ArtifactDetailsSettingsView
from CEAMSModules.AliasSignals import AliasSignals
from CEAMSModules.PSGReader.SignalModel import SignalModel
from CEAMSModules.ResetSignalArtefact import ResetSignalArtefact
from CEAMSTools.DetectArtifacts.OutputFilesStep.OutputFilesStep import (
    OutputFilesStep, DETAILS_ID, CYCLES_ID, DETECTORS, DETECTOR_FIELDS,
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


class ArtifactDetailsTests(unittest.TestCase):
    def setUp(self):
        self.node = ArtifactDetails(graph=None)
        self.node._log_manager = Mock()
        self.subject = {'filename': 'recording', 'id1': '001', 'id2': '002'}
        self.signals = [signal('C3', [-2, 2, -2, 2, -4, 4, -4, 4]), signal('C4', [1] * 8)]
        self.events = events(('art', 'noise', 0, 1, 'C3'), ('art', 'noise', 1, 1, 'C3'))

    def compile(self, signals=None, detections=None):
        return self.node.compile_reports(
            self.subject, self.signals if signals is None else signals,
            self.events if detections is None else detections, CYCLES,
            {'flatline_threshold_val': 0.1, 'selection_stages': '1,2,3'},
        )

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
        self.assertEqual(cohort['event_count'].tolist(), [2, 0])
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

    def test_long_multichannel_event_and_nonzero_segment_offsets(self):
        # A long event spans two contiguous signal blocks and two channel tags.
        signals = [
            signal('C3', [2] * 40, start=10),
            signal('C3', [-2] * 40, start=20),
            signal('C4', [4] * 80, start=10),
        ]
        cohort, details = self.compile(signals, events(('art', 'long', 10, 20, 'C3, C4')))
        self.assertEqual(details['amp_rms_uV'].tolist(), [2, 4])
        self.assertEqual(details['amp_pkpk_uV'].tolist(), [4, 0])
        self.assertEqual(cohort['sum_rms_dur_uVsec'].tolist(), [40, 80])

    def test_empty_events_and_global_event(self):
        cohort, details = self.compile(detections=events())
        self.assertTrue(details.empty)
        self.assertEqual(details.columns.tolist(), ArtifactDetails.EVENT_COLUMNS)
        self.assertEqual(cohort['event_count'].tolist(), [0, 0])
        _, details = self.compile(detections=events(('art', 'global', 0, 1, '')))
        self.assertEqual(details['channel'].tolist(), ['C3', 'C4'])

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
            self.assertTrue((path / 'cohort_info.tsv').exists())
            self.assertTrue(detailed.with_name('recording_artifacts_info.tsv').exists())
            cohort_info = pd.read_csv(path / 'cohort_info.tsv', sep='\t')
            detailed_info = pd.read_csv(detailed.with_name('recording_artifacts_info.tsv'), sep='\t')
            self.assertEqual(cohort_info['column'].tolist(), pd.read_csv(cohort_file, sep='\t').columns.tolist())
            self.assertEqual(detailed_info['column'].tolist(), ArtifactDetails.EVENT_COLUMNS)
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
            self.assertEqual(descriptions['event_count'], 'Number of final detected events on this channel.')
            self.assertEqual(descriptions['selection_stages'], 'selection stages')
            self.assertEqual(
                detailed_info.set_index('column').loc['amp_rms_uV', 'description'],
                'Root mean square of the filtered EEG samples in uV.',
            )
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
        result = delimiter.compute(stages, delimiter.inputs['parameters'].value, 'synthetic')
        self.assertEqual(result['parameters_cycle']['defined_option'], 'Aeschbach 1993')
        node = next(node for node in graph.nodes if node.identifier == DETAILS_ID)
        cohort, _ = node.compile_reports(
            {'filename': 'synthetic', 'id1': '', 'id2': ''},
            [signal('C3', [1] * 4)], events(),
            result['parameters_cycle'], {},
        )
        self.assertEqual(cohort.iloc[0]['cyc_def_option'], 'Aeschbach 1993')

    def test_new_graph_edges_are_reciprocal_and_writer_still_receives_same_events(self):
        new_ids = {DETAILS_ID, CYCLES_ID, 'a1e45d38-7bb0-4011-8bee-48bc27326634'}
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

    def test_detection_copy_preserves_unmasked_filtered_eeg(self):
        original = signal('C3', [1, -1, 2, -2, 3, -3, 4, -4])
        copy_id = next(iter(NODES['e58f1d51-195c-40a7-93bc-549321ecf3fd']['inputs']['signals']['connections']))
        self.assertEqual(NODES[copy_id]['cls'], 'AliasSignals')
        source = NODES[DETAILS_ID]['inputs']['signals']['connections']
        self.assertEqual(NODES[copy_id]['inputs']['signals']['connections'], source)
        copied = AliasSignals(graph=None).compute([original], 'EEG')['signals']
        reset = ResetSignalArtefact(graph=None)
        reset.activation_state = 'activated'
        reset._cache_manager = Mock()
        reset._log_manager = Mock()
        reset.compute(copied, events(('art', 'noise', 0, 1, 'C3')), 'art', 'noise', 'NaN')
        self.assertTrue(np.isnan(copied[0].samples[:4]).all())
        np.testing.assert_array_equal(original.samples, [1, -1, 2, -2, 3, -3, 4, -4])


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
        self.assertEqual(params['power_line_relative_activation_state'], 'bypass')
        for prefix in DETECTORS:
            for field in DETECTOR_FIELDS:
                self.assertIn(f'{prefix}_{field}', params)
        self.assertEqual(
            set(DETECTORS.values()),
            {identifier for identifier, node in NODES.items() if node['cls'] == 'SpectralDetector'},
        )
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

    def test_missing_cohort_path_is_rejected(self):
        self.step._view.checkBox_cohort_file.setChecked(True)
        with patch.object(sys.modules[ArtifactDetailsSettingsView.__module__], 'WarningDialog'):
            self.assertFalse(self.step.on_validate_settings())


if __name__ == '__main__':
    unittest.main()
