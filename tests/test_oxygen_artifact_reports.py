"""Run with the Snooz Python environment and modules/tools on PYTHONPATH."""

import ast
from copy import deepcopy
import importlib
import json
from pathlib import Path
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import Mock, patch

import numpy as np
import pandas as pd

from commons.NodeInputException import NodeInputException
from commons.NodeRuntimeException import NodeRuntimeException
from CEAMSModules.OxygenDesatDetector import OxygenDesatDetector
from CEAMSModules.OxygenDesatDetector.OxygenArtifactReports import (
    COHORT_DESCRIPTIONS, EVENT_DESCRIPTIONS, compile_artifact_reports, write_artifact_reports,
)
from CEAMSModules.PSGReader.SignalModel import SignalModel


ROOT = Path(__file__).resolve().parents[1]
TOOL = json.loads((ROOT / 'tools' / 'CEAMSTools' / 'OxygenSaturationReport'
                   / 'OxygenSaturationReport.json').read_text(encoding='utf-8'))
CYCLES = ast.literal_eval(next(
    node['inputs']['parameters']['value'] for node in TOOL['process_params']['nodes']
    if node['cls'] == 'SleepCyclesDelimiter'
))


def events(*rows):
    return pd.DataFrame(rows, columns=['group', 'name', 'start_sec', 'duration_sec', 'channels'])


class OxygenArtifactDetectionTests(unittest.TestCase):
    def setUp(self):
        self.node = OxygenDesatDetector(graph=None)
        self.node._log_manager = Mock()
        self.filter = patch.object(
            self.node, 'filter_nan_filtfilt', side_effect=lambda samples, *args: np.zeros_like(samples),
        )
        self.filter.start()
        self.addCleanup(self.filter.stop)

    def test_accumulates_artifacts_from_every_signal_segment(self):
        samples = np.full(120, 98.0)
        samples[20:40] = 0
        cleaned, artifacts, _ = self.node.detect_artifact_SpO2([samples, samples], [0, 100], 2)
        self.assertEqual(artifacts, [(9, 12), (109, 12)])
        self.assertTrue(np.isnan(cleaned[0][18:42]).all())
        self.assertTrue(np.isnan(cleaned[1][18:42]).all())
        self.assertEqual(samples[20], 0)

    def test_interpolates_exactly_five_seconds_unless_slope_is_too_steep(self):
        samples = np.full(120, 100.0)
        samples[10:16] = 0
        cleaned, artifacts, _ = self.node.detect_artifact_SpO2([samples], [0], 2)
        self.assertEqual(artifacts, [])
        np.testing.assert_array_equal(cleaned[0], np.full(120, 100.0))

        samples[16:] = 50
        cleaned, artifacts, _ = self.node.detect_artifact_SpO2([samples], [0], 2)
        self.assertEqual(artifacts, [(4, 5)])
        self.assertTrue(np.isnan(cleaned[0][8:18]).all())

    def test_retains_short_artifact_when_interpolation_is_impossible_at_signal_edge(self):
        samples = np.full(120, 98.0)
        samples[:4] = 0
        cleaned, artifacts, _ = self.node.detect_artifact_SpO2([samples], [10], 2)
        self.assertEqual(artifacts, [(10, 3)])
        self.assertTrue(np.isnan(cleaned[0][:6]).all())

    def test_does_not_redetect_or_interpolate_preselected_sections(self):
        samples = np.full(120, 98.0)
        samples[20:40] = np.nan
        cleaned, artifacts, _ = self.node.detect_artifact_SpO2(
            [samples], [0], 2, excluded_intervals=[(10, 20)],
        )
        self.assertEqual(artifacts, [])
        self.assertTrue(np.isnan(cleaned[0][20:40]).all())

    def test_masks_channel_independent_presel_without_modifying_input_signal(self):
        samples = np.full(120, 98.0)
        cleaned, artifacts, _ = self.node.detect_artifact_SpO2(
            [samples], [0], 2, excluded_intervals=[(10, 12)],
        )
        self.assertEqual(artifacts, [])
        self.assertTrue(np.isnan(cleaned[0][20:24]).all())
        self.assertTrue(np.isfinite(samples).all())

    def test_masks_exclusion_across_discontinuity_and_still_detects_new_artifacts(self):
        first = np.full(120, 98.0)
        second = np.full(120, 98.0)
        second[40:60] = 0
        cleaned, artifacts, _ = self.node.detect_artifact_SpO2(
            [first, second], [0, 100], 2, excluded_intervals=[(55, 105)],
        )
        self.assertTrue(np.isnan(cleaned[0][110:]).all())
        self.assertTrue(np.isnan(cleaned[1][:10]).all())
        self.assertTrue(np.isfinite(cleaned[0][:110]).all())
        self.assertTrue(np.isfinite(cleaned[1][10:38]).all())
        self.assertEqual(artifacts, [(119, 12)])
        self.assertTrue(np.isfinite(first).all())
        self.assertTrue(np.isfinite(second).all())


class OxygenArtifactReportsTests(unittest.TestCase):
    def setUp(self):
        self.subject = {'filename': 'recording', 'id1': '001'}
        self.stages_cycles = events(
            ('stage', '2', 0, 50, ''), ('stage', '5', 50, 50, ''),
            ('cycle', 'cycle', 0, 60, ''), ('cycle', 'cycle', 60, 40, ''),
        )
        self.coverage = [(0, 40), (60, 100)]

    def compile(self, selected=None, detected=None):
        return compile_artifact_reports(
            self.subject, 'OSAT', 2, events() if selected is None else selected,
            events() if detected is None else detected, self.stages_cycles, self.coverage,
        )

    def test_overlaps_discontinuities_channels_and_annotation_labels(self):
        cohort, details = self.compile(
            events(
                ('SpO2', 'art_SpO2', 10, 20, ''),
                ('custom', 'bad', 25, 20, 'OSAT'),
                ('custom', 'bad', 25, 20, 'OSAT'),
                ('custom', 'bad', 0, 100, 'other'),
            ),
            events(('SpO2', 'det_art_SpO2', 35, 35, 'OSAT')),
        )
        self.assertEqual(details['name'].tolist(), ['art_SpO2', 'bad', 'det_art_SpO2', 'det_art_SpO2'])
        self.assertEqual(details['group'].tolist(), ['SpO2', 'custom', 'SpO2', 'SpO2'])
        self.assertEqual(details['duration_sec'].tolist(), [20, 15, 5, 10])
        self.assertEqual(details['channels'].tolist(), ['OSAT'] * 4)
        self.assertEqual(details['stage'].tolist(), ['2', '2', '2', '5'])
        self.assertEqual(details['cycle'].tolist(), [1, 1, 1, 2])
        row = cohort.iloc[0]
        self.assertEqual(row['preselected_artifact_count'], 2)
        self.assertEqual(row['detected_artifact_count'], 2)
        self.assertEqual(row['artifact_count'], 4)
        self.assertEqual(row['analyzed_sec'], 80)
        self.assertEqual(row['artifact_sec'], 40)
        self.assertEqual(row['artifact_percent'], 50)
        self.assertNotIn('slope', details.columns)

    def test_clips_boundaries_without_splitting_at_stage_changes(self):
        cohort, details = self.compile(
            events(('SpO2', 'art_SpO2', -10, 25, 'OSAT')),
            events(('SpO2', 'det_art_SpO2', 95, 10, 'OSAT')),
        )
        self.assertEqual(details['start_sec'].tolist(), [0, 95])
        self.assertEqual(details['duration_sec'].tolist(), [15, 5])
        self.assertEqual(cohort.loc[0, 'artifact_sec'], 20)

        self.coverage = [(0, 100)]
        _, details = self.compile(events(('SpO2', 'art_SpO2', 45, 30, 'OSAT')))
        self.assertEqual(details['duration_sec'].tolist(), [30])
        self.assertEqual(details['stage'].tolist(), ['2'])
        self.assertEqual(details['cycle'].tolist(), [1])

    def test_no_artifacts_and_fully_corrupted_signal(self):
        cohort, details = self.compile()
        self.assertTrue(details.empty)
        self.assertEqual(cohort.loc[0, 'artifact_count'], 0)
        self.assertEqual(cohort.loc[0, 'artifact_sec'], 0)
        self.assertEqual(cohort.loc[0, 'artifact_percent'], 0)

        cohort, _ = self.compile(events(('SpO2', 'art_SpO2', 0, 100, 'OSAT')))
        self.assertEqual(cohort.loc[0, 'artifact_percent'], 100)

    def test_export_conditions_info_append_and_stale_list_cleanup(self):
        cohort, details = self.compile(events(('SpO2', 'art_SpO2', 10, 20, 'OSAT')))
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder)
            saturation = path / 'cohort.tsv'
            cohort_path = path / 'cohort_artifacts.tsv'
            detail_path = path / 'recording_oxygen_saturation_artifacts.tsv'
            write_artifact_reports(cohort, details, str(saturation), '')
            self.assertTrue(cohort_path.exists())
            self.assertFalse(detail_path.exists())
            write_artifact_reports(cohort, details, str(saturation), folder)
            exported_cohort = pd.read_csv(cohort_path, sep='\t')
            self.assertEqual(len(exported_cohort), 2)
            self.assertNotIn('mean_duration_sec', exported_cohort.columns)
            self.assertNotIn('max_duration_sec', exported_cohort.columns)
            self.assertEqual(pd.read_csv(detail_path, sep='\t')['name'].tolist(), ['art_SpO2'])
            for report, descriptions in ((cohort_path, COHORT_DESCRIPTIONS), (detail_path, EVENT_DESCRIPTIONS)):
                info = pd.read_csv(report.with_name(f'{report.stem}_info.tsv'), sep='\t')
                self.assertEqual(info['column'].tolist(), list(descriptions))
                self.assertTrue(info['description'].str.len().gt(10).all())
            empty_cohort, empty_details = self.compile()
            write_artifact_reports(empty_cohort, empty_details, str(saturation), folder)
            self.assertFalse(detail_path.exists())
            self.assertFalse(detail_path.with_name(f'{detail_path.stem}_info.tsv').exists())
            self.assertEqual(len(pd.read_csv(cohort_path, sep='\t')), 3)
            self.assertFalse(saturation.exists())

    def test_rejects_mismatched_cohort_and_reports_write_errors(self):
        cohort, details = self.compile(events(('SpO2', 'art_SpO2', 10, 20, 'OSAT')))
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'cohort_artifacts.tsv'
            path.write_text('wrong_column\n1\n', encoding='utf-8')
            before = path.read_bytes()
            with self.assertRaisesRegex(ValueError, 'different columns'):
                write_artifact_reports(cohort, details, str(Path(folder) / 'cohort.tsv'), folder)
            self.assertEqual(path.read_bytes(), before)
            with self.assertRaises(OSError):
                write_artifact_reports(cohort, details, '', str(Path(folder) / 'missing'))

    def test_artifact_list_cannot_overwrite_or_delete_another_report(self):
        cohort, details = self.compile(events(('SpO2', 'art_SpO2', 10, 20, 'OSAT')))
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder)
            for name in ('recording_oxygen_saturation.tsv', 'recording_oxygen_saturation_artifacts.tsv'):
                with self.subTest(cohort_filename=name):
                    saturation_path = path / name
                    saturation_path.write_text('existing saturation report', encoding='utf-8')
                    for exported_details in (details, details.iloc[0:0]):
                        with self.assertRaisesRegex(ValueError, 'overlap'):
                            write_artifact_reports(cohort, exported_details, str(saturation_path), folder)
                    self.assertEqual(saturation_path.read_text(encoding='utf-8'), 'existing saturation report')


class OxygenArtifactIntegrationTests(unittest.TestCase):
    def setUp(self):
        self.node = OxygenDesatDetector(graph=None)
        self.node._cache_manager = Mock()
        self.node._log_manager = Mock()
        self.signal = SignalModel()
        self.signal.channel = 'OSAT'
        self.signal.samples = np.full(1200, 98.0)
        self.signal.sample_rate = 4
        self.signal.start_time = 0
        self.signal.end_time = 300
        self.signal.duration = 300
        self.stages = events(
            *(('stage', '2', index * 30, 30, '') for index in range(10)),
            ('cycle', 'cycle', 0, 300, ''),
        )

    def compute(self, folder, selected=None, output_folder=None):
        with patch.object(self.node, '_plot_oxygen_saturation'):
            return self.node.compute(
                artifact_group='SpO2', artifact_name='art_SpO2', arousal_group='', arousal_name='',
                signals=[self.signal], events=events() if selected is None else selected,
                stages_cycles=self.stages, subject_info={'filename': 'recording', 'id1': '001'},
                parameters_oxy={'desaturation_drop_percent': 3, 'max_slope_drop_sec': 180, 'min_hold_drop_sec': 5},
                parameters_cycle=CYCLES, report_constants={'N_CYCLES': 2, 'N_HOURS': 1},
                cohort_filename=str(Path(folder) / 'cohort.tsv'),
                picture_dir=folder if output_folder is None else output_folder,
            )

    def test_compute_exports_distinct_labels_and_preserves_saturation_report_schema(self):
        self.signal.samples[200:240] = 0
        self.signal.samples[400:480] = 0
        original_samples = self.signal.samples.copy()
        with tempfile.TemporaryDirectory() as folder:
            result = self.compute(folder, events(('SpO2', 'art_SpO2', 50, 10, 'OSAT')))
            path = Path(folder)
            artifacts = pd.read_csv(path / 'recording_oxygen_saturation_artifacts.tsv', sep='\t')
            self.assertEqual(set(artifacts['name']), {'art_SpO2', 'det_art_SpO2'})
            self.assertEqual(len(artifacts[artifacts['name'] == 'art_SpO2']), 1)
            self.assertEqual(set(result['desat_events']['name']), {'art_SpO2', 'det_art_SpO2'})
            cohort = pd.read_csv(path / 'cohort_artifacts.tsv', sep='\t').iloc[0]
            saturation = pd.read_csv(path / 'cohort.tsv', sep='\t').iloc[0]
            self.assertEqual(cohort['preselected_artifact_count'], 1)
            self.assertEqual(cohort['detected_artifact_count'], 1)
            self.assertAlmostEqual(cohort['artifact_sec'], saturation['total_invalid_min'] * 60)
            self.assertNotIn('artifact_count', saturation.index)
            self.assertFalse(any('slope' in column for column in artifacts))
            saturation_events = pd.read_csv(path / 'recording_oxygen_saturation_events.tsv', sep='\t')
            events_info = pd.read_csv(path / 'recording_oxygen_saturation_events_info.tsv', sep='\t')
            self.assertEqual(events_info['column'].tolist(), saturation_events.columns.tolist())
        np.testing.assert_array_equal(self.signal.samples, original_samples)

    def test_simplified_graph_loads_and_masks_selected_sections_without_upstream_reset(self):
        from ProcessWorker import ProcessWorkerMixin
        from CEAMSModules.PSGReader.PSGReaderManager import PSGReaderManager
        from CEAMSTools.OxygenSaturationReport.NonValidAnnot.NonValidAnnot import NonValidAnnot

        process = deepcopy(TOOL)
        specifications = {node['identifier']: node for node in process['process_params']['nodes']}
        for identifier, specification in specifications.items():
            for output, plug in specification['outputs'].items():
                for target, inputs in plug['connections'].items():
                    for input_name in inputs:
                        self.assertEqual(
                            specifications[target]['inputs'][input_name]['connections'][identifier], output,
                        )
            for input_name, plug in specification['inputs'].items():
                for source, output in plug['connections'].items():
                    self.assertIn(input_name, specifications[source]['outputs'][output]['connections'][identifier])

        worker = SimpleNamespace(_managers=SimpleNamespace(
            pub_sub_manager=Mock(), cache_manager=Mock(), log_manager=Mock(),
        ))
        with patch.object(PSGReaderManager, '_init_readers'):
            graph, _ = ProcessWorkerMixin._init_graph(worker, process)
        self.assertEqual(len(graph.evaluation_sequence), len(specifications))
        reader = next(node for node in graph.nodes if node.__class__.__name__ == 'PSGReader')
        detector = next(node for node in graph.nodes if isinstance(node, OxygenDesatDetector))
        reader.outputs['signals'].value = [self.signal]
        reader.outputs['events'].value = events(('SpO2', 'art_SpO2', 50, 10, 'OSAT'))
        reader.outputs['subject_info'].value = {'filename': 'recording', 'id1': '001'}
        reader.outputs['filename'].value = 'recording.edf'
        self.assertIs(detector.inputs['signals'].value[0], self.signal)
        for identifier, label in (
            (NonValidAnnot.node_id_Dictionary_group, 'SpO2'),
            (NonValidAnnot.node_id_Dictionary_name, 'art_SpO2'),
        ):
            dictionary = next(node for node in graph.nodes if node.identifier == identifier)
            dictionary.inputs['dictionary'].value = {'recording.edf': label}
            dictionary.outputs['value'].value = dictionary.compute(
                **{name: plug.value for name, plug in dictionary.inputs.items()},
            )['value']
        self.assertEqual(detector.inputs['artifact_group'].value, 'SpO2')
        self.assertEqual(detector.inputs['artifact_name'].value, 'art_SpO2')
        delimiter = next(node for node in graph.nodes if node.__class__.__name__ == 'SleepCyclesDelimiter')
        delimiter.outputs['events_out'].value = self.stages
        delimiter.outputs['parameters_cycle'].value = CYCLES

        self.signal.samples[200:240] = 0
        original_samples = self.signal.samples.copy()
        with tempfile.TemporaryDirectory() as folder:
            detector.inputs['cohort_filename'].value = str(Path(folder) / 'cohort.tsv')
            detector.inputs['picture_dir'].value = folder
            with patch.object(detector, '_plot_oxygen_saturation'):
                detector.compute(**{name: plug.value for name, plug in detector.inputs.items()})
            row = pd.read_csv(Path(folder) / 'cohort_artifacts.tsv', sep='\t').iloc[0]
            saturation = pd.read_csv(Path(folder) / 'cohort.tsv', sep='\t').iloc[0]
            self.assertEqual(row['preselected_artifact_count'], 1)
            self.assertEqual(row['detected_artifact_count'], 0)
            self.assertEqual(row['artifact_sec'], 10)
            self.assertAlmostEqual(row['artifact_percent'], 100 / 30)
            self.assertAlmostEqual(saturation['total_saturation_avg'], 98)
            self.assertAlmostEqual(saturation['total_invalid_min'] * 60, 10)
        np.testing.assert_array_equal(self.signal.samples, original_samples)

    def test_preselected_sections_alone_are_not_detected_again(self):
        with tempfile.TemporaryDirectory() as folder:
            self.compute(folder, events(('SpO2', 'art_SpO2', 50, 10, '')), output_folder='')
            row = pd.read_csv(Path(folder) / 'cohort_artifacts.tsv', sep='\t').iloc[0]
            self.assertEqual(row['detected_artifact_count'], 0)
            self.assertEqual(row['artifact_sec'], 10)
            self.assertAlmostEqual(row['artifact_percent'], 100 / 30)
            self.assertFalse((Path(folder) / 'recording_oxygen_saturation_artifacts.tsv').exists())

    def test_healthy_signal_still_gets_cohort_row_but_no_artifact_list(self):
        with tempfile.TemporaryDirectory() as folder:
            self.compute(folder)
            row = pd.read_csv(Path(folder) / 'cohort_artifacts.tsv', sep='\t').iloc[0]
            self.assertEqual(row['artifact_percent'], 0)
            self.assertEqual(row['artifact_count'], 0)
            self.assertFalse((Path(folder) / 'recording_oxygen_saturation_artifacts.tsv').exists())

    def test_export_failures_are_surfaced_with_node_exceptions(self):
        with tempfile.TemporaryDirectory() as folder:
            with patch.object(importlib.import_module(OxygenDesatDetector.__module__),
                              'write_artifact_reports', side_effect=PermissionError('locked')):
                with self.assertRaises(NodeRuntimeException):
                    self.compute(folder)
            self.node._log_manager.log.assert_any_call(
                self.node.identifier,
                'Cannot write oxygen artifact reports. Check the output path and whether the file is open: locked',
            )
            (Path(folder) / 'cohort_artifacts.tsv').write_text('wrong\n', encoding='utf-8')
            with self.assertRaises(NodeInputException) as error:
                self.compute(folder)
            self.assertEqual(error.exception.param_name, 'cohort_filename')


if __name__ == '__main__':
    unittest.main()
