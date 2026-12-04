"""Run with the Snooz Python environment and modules on PYTHONPATH."""

import importlib
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import Mock, patch
import warnings

import numpy as np
import pandas as pd

from CEAMSModules.PSACompilation.PSACompilation import PSACompilation
from CEAMSModules.PSACompilationFOOOF.PSACompilationFOOOF import PSACompilationFOOOF
from commons.NodeRuntimeException import NodeRuntimeException


compilation_module = importlib.import_module(
    'CEAMSModules.PSACompilation.PSACompilation')
fooof_module = importlib.import_module(
    'CEAMSModules.PSACompilationFOOOF.PSACompilationFOOOF')


class PSACompilationTests(unittest.TestCase):
    def setUp(self):
        self.node = PSACompilation(graph=None)
        self.node._log_manager = Mock()

    def test_stage_hour_valid_counts_follow_selected_windows(self):
        data = np.array([
            [np.nan, np.nan], [np.nan, np.nan],
            [0.0, 0.0], [3.0, 6.0],
        ])
        stages = np.array(['2', '3', '2', '3'])
        stage_data, counts, valid_counts = self.node.collect_fft_windows_by_stage(
            data, stages, 1800)

        with warnings.catch_warnings():
            warnings.simplefilter('ignore', RuntimeWarning)
            for hour, expected in ((0, 0), (1, 2)):
                self.node.compute_stage_hour_statistics(
                    data, stage_data, counts, valid_counts, 1800, hour)
                self.assertEqual(
                    self.node.PSD_act_param[f'stage_h{hour+1}_fft_win_valid_count'],
                    expected)
                self.assertEqual(
                    self.node.PSD_act_param[f'stage_h{hour+1}_N2N3_fft_win_valid_count'],
                    expected)
                self.assertEqual(
                    self.node.PSD_act_param[f'stage_h{hour+1}_N2_fft_win_valid_count'],
                    1 if hour == 0 else 0)

    def test_export_preserves_missing_and_zero_power_across_distributions(self):
        data = np.array([
            [np.nan, np.nan, np.nan], [np.nan, np.nan, np.nan],
            [0.0, 0.0, 0.0], [6.0, 12.0, 18.0],
        ])
        stages = np.array(['2'] * 4)
        starts = np.array([0.0, 1800.0, 3600.0, 5400.0])
        freq = np.array([1.0, 2.0, 3.0])
        events = pd.DataFrame(columns=['group', 'name', 'start_sec', 'duration_sec', 'channels'])
        cycles = pd.DataFrame({
            'start_sec': starts,
            'duration_sec': [1800.0] * 4,
        })
        columns = [
            'freq_low_Hz', 'freq_high_Hz',
            'total_act', 'total_N2_act',
            'clock_h1_act', 'clock_h2_act',
            'stage_h1_act', 'stage_h2_act',
            'stage_h1_N2_act', 'stage_h2_N2_act',
            'stage_h1_fft_win_valid_count', 'stage_h2_fft_win_valid_count',
            'cyc1_act', 'cyc2_act',
        ]
        with TemporaryDirectory() as folder, \
                patch.object(compilation_module.PSA, 'get_attribute',
                             side_effect=lambda psd, attr: ['C3'] if attr == 'chan_label' else [1800.0]), \
                patch.object(compilation_module.PSA, 'get_channel_info',
                             return_value=({'channel_label': 'C3'}, 100.0)), \
                patch.object(compilation_module.PSA, 'get_PSD_info',
                             return_value={'fft_win_sec': 1800.0, 'fft_step_sec': 1800.0}), \
                patch.object(compilation_module.PSA, 'get_PSD_attribute_chan_stage',
                             return_value=(freq, starts, stages, data)) as extract_psd, \
                patch.object(compilation_module.SleepReport, 'get_sleep_cycle_parameters',
                             return_value={}), \
                patch.object(self.node, 'get_artefact_info', return_value=({}, events)), \
                patch.object(self.node, 'get_n_artefact_sel', return_value=0), \
                patch.object(compilation_module, '_get_doc', return_value=dict.fromkeys(columns)), \
                patch.object(compilation_module, 'write_doc_file'), \
                warnings.catch_warnings():
            warnings.simplefilter('ignore', RuntimeWarning)
            output = str(Path(folder) / 'report.tsv')
            self.node.compute(
                {'filename': 'subject', 'id1': '', 'id2': ''}, [{}], events, events,
                1.0, 1.0, 3.0, 1, 1, 1, {}, '', '', cycles,
                {'N_HOURS': 2, 'N_CYCLES': 2}, output)
            report = pd.read_csv(output, sep='\t')
            extra_reports = []
            for name, samples in (
                    ('invalid', np.full_like(data, np.nan)),
                    ('zero', np.zeros_like(data))):
                extract_psd.return_value = (freq, starts, stages, samples)
                path = str(Path(folder) / f'{name}.tsv')
                self.node.compute(
                    {'filename': 'subject', 'id1': '', 'id2': ''}, [{}], events, events,
                    1.0, 1.0, 3.0, 1, 1, 1, {}, '', '', cycles,
                    {'N_HOURS': 2, 'N_CYCLES': 2}, path)
                extra_reports.append(pd.read_csv(path, sep='\t'))

        for column in ('clock_h1_act', 'stage_h1_act', 'stage_h1_N2_act', 'cyc1_act'):
            with self.subTest(column=column):
                self.assertTrue(report[column].isna().all())
        for column in ('total_act', 'total_N2_act', 'clock_h2_act',
                       'stage_h2_act', 'stage_h2_N2_act', 'cyc2_act'):
            with self.subTest(column=column):
                np.testing.assert_allclose(report[column], [3.0, 6.0])
        self.assertEqual(report.loc[0, 'stage_h1_fft_win_valid_count'], 0)
        self.assertEqual(report.loc[0, 'stage_h2_fft_win_valid_count'], 2)
        for column in ('total_act', 'total_N2_act', 'clock_h1_act', 'stage_h1_act',
                       'stage_h1_N2_act', 'cyc1_act'):
            with self.subTest(column=column):
                self.assertTrue(extra_reports[0][column].isna().all())
                np.testing.assert_array_equal(extra_reports[1][column], [0.0, 0.0])

    def test_export_uses_fft_step_for_stage_hours_with_overlap(self):
        data = np.arange(1.0, 9.0).reshape(-1, 1)
        stages = np.array(['2', '3'] * 4)
        starts = np.arange(8) * 900.0
        freq = np.array([1.0, 2.0])
        events = pd.DataFrame(columns=['group', 'name', 'start_sec', 'duration_sec', 'channels'])
        cycles = pd.DataFrame({'start_sec': [0.0], 'duration_sec': [7200.0]})
        columns = [
            'freq_low_Hz', 'clock_h1_N2_act', 'clock_h2_N2_act',
            'stage_h1_N2_act', 'stage_h2_N2_act', 'stage_h1_N2N3_act',
            'stage_h1_fft_win_count', 'stage_h1_N2_fft_win_count',
            'stage_h2_fft_win_count',
        ]
        with TemporaryDirectory() as folder, \
                patch.object(compilation_module.PSA, 'get_attribute',
                             side_effect=lambda psd, attr: ['C3'] if attr == 'chan_label' else [1800.0]), \
                patch.object(compilation_module.PSA, 'get_channel_info',
                             return_value=({'channel_label': 'C3'}, 100.0)), \
                patch.object(compilation_module.PSA, 'get_PSD_info',
                             return_value={'fft_win_sec': 1800.0, 'fft_step_sec': 900.0}), \
                patch.object(compilation_module.PSA, 'get_PSD_attribute_chan_stage',
                             return_value=(freq, starts, stages, data)), \
                patch.object(compilation_module.SleepReport, 'get_sleep_cycle_parameters',
                             return_value={}), \
                patch.object(self.node, 'get_artefact_info', return_value=({}, events)), \
                patch.object(self.node, 'get_n_artefact_sel', return_value=0), \
                patch.object(compilation_module, '_get_doc', return_value=dict.fromkeys(columns)), \
                patch.object(compilation_module, 'write_doc_file'):
            output = str(Path(folder) / 'overlap.tsv')
            self.node.compute(
                {'filename': 'subject', 'id1': '', 'id2': ''}, [{}], events, events,
                1.0, 1.0, 2.0, 1, 1, 0, {}, '', '', cycles,
                {'N_HOURS': 2, 'N_CYCLES': 0}, output)
            report = pd.read_csv(output, sep='\t').iloc[0]

        self.assertAlmostEqual(report['clock_h1_N2_act'], 2.0)
        self.assertAlmostEqual(report['clock_h2_N2_act'], 6.0)
        self.assertAlmostEqual(report['stage_h1_N2_act'], 4.0)
        self.assertTrue(pd.isna(report['stage_h2_N2_act']))
        self.assertAlmostEqual(report['stage_h1_N2N3_act'], 2.5)
        self.assertEqual(report['stage_h1_fft_win_count'], 4)
        self.assertEqual(report['stage_h1_N2_fft_win_count'], 4)
        self.assertEqual(report['stage_h2_fft_win_count'], 4)

    def test_stage_hour_non_integer_step_counts_actual_windows(self):
        data = np.arange(1030, dtype=float).reshape(-1, 1)
        data[0] = np.nan
        stages = np.array(['2'] * len(data))
        stage_data, counts, valid_counts = self.node.collect_fft_windows_by_stage(
            data, stages, 10.0)
        for hour, expected_count, expected_valid in ((0, 515, 514), (1, 514, 514), (2, 1, 1)):
            with self.subTest(hour=hour):
                self.node.compute_stage_hour_statistics(
                    data, stage_data, counts, valid_counts, 7.0, hour)
                for label in ('', 'N2_'):
                    prefix = f'stage_h{hour+1}_{label}'
                    self.assertEqual(self.node.PSD_act_param[prefix + 'fft_win_count'], expected_count)
                    self.assertEqual(self.node.PSD_act_param[prefix + 'fft_win_valid_count'], expected_valid)

    def test_zero_and_all_invalid_total_power_are_distinct(self):
        for data, expected_valid in (
                (np.zeros((2, 2)), 2),
                (np.full((2, 2), np.nan), 0),
                (np.array([[np.nan, 1.0], [1.0, np.nan]]), 0)):
            with self.subTest(expected_valid=expected_valid), warnings.catch_warnings():
                warnings.simplefilter('ignore', RuntimeWarning)
                avg, _ = self.node.compute_fft_win_div(data, ['2', '2'], 'total')
                self.assertEqual(self.node.PSD_act_param['total_fft_win_valid_count'],
                                 expected_valid)
                if expected_valid:
                    np.testing.assert_array_equal(avg, [0.0, 0.0])
                else:
                    self.assertTrue(np.isnan(avg).all())


class PSACompilationFOOOFTests(unittest.TestCase):
    def setUp(self):
        self.node = PSACompilationFOOOF(graph=None)
        self.node._log_manager = Mock()
        self.node.FOOOF = Mock(side_effect=lambda psd, *args: (psd, psd * 2))

    def test_export_uses_fft_step_for_stage_hours_with_overlap(self):
        data = np.arange(1.0, 9.0).reshape(-1, 1)
        stages = np.array(['2', '3'] * 4)
        starts = np.arange(8) * 900.0
        freq = np.array([1.0, 2.0])
        events = pd.DataFrame(columns=['group', 'name', 'start_sec', 'duration_sec', 'channels'])
        cycles = pd.DataFrame({'start_sec': [0.0], 'duration_sec': [7200.0]})
        columns = [
            'freq_low_Hz', 'clock_h1_N2_act', 'clock_h2_N2_act',
            'stage_h1_N2_act', 'stage_h2_N2_act', 'stage_h1_N2N3_act',
            'stage_h1_fft_win_count', 'stage_h1_N2_fft_win_count', 'stage_h2_fft_win_count',
        ]
        attributes = {'chan_label': ['C3'], 'win_len': [1800.0], 'freq_bins': freq}
        with TemporaryDirectory() as folder, \
                patch.object(fooof_module.PSA, 'get_attribute',
                             side_effect=lambda psd, attr: attributes[attr]), \
                patch.object(fooof_module.PSA, 'get_channel_info',
                             return_value=({'channel_label': 'C3'}, 100.0)), \
                patch.object(fooof_module.PSA, 'get_PSD_info',
                             return_value={'fft_win_sec': 1800.0, 'fft_step_sec': 900.0}), \
                patch.object(fooof_module.PSA, 'get_PSD_attribute_chan_stage',
                             return_value=(freq, starts, stages, data)), \
                patch.object(fooof_module.SleepReport, 'get_sleep_cycle_parameters', return_value={}), \
                patch.object(self.node, 'get_artefact_info', return_value=({}, events)), \
                patch.object(self.node, 'get_n_artefact_sel', return_value=0), \
                patch.object(fooof_module, '_get_doc', return_value=dict.fromkeys(columns)), \
                patch.object(fooof_module, 'write_doc_file'):
            output = str(Path(folder) / 'overlap.tsv')
            self.node.compute(
                {'filename': 'subject', 'id1': '', 'id2': ''}, [{}], events, events,
                1.0, 1.0, 2.0, 0, 1, 0, {}, '', '', cycles,
                {'N_HOURS': 2, 'N_CYCLES': 0}, output)
            periodic = pd.read_csv(Path(folder) / 'overlap_periodic.tsv', sep='\t').iloc[0]
            aperiodic = pd.read_csv(Path(folder) / 'overlap_aperiodic.tsv', sep='\t').iloc[0]

        for report, factor in ((periodic, 1), (aperiodic, 2)):
            self.assertAlmostEqual(report['clock_h1_N2_act'], 2.0 * factor)
            self.assertAlmostEqual(report['clock_h2_N2_act'], 6.0 * factor)
            self.assertAlmostEqual(report['stage_h1_N2_act'], 4.0 * factor)
            self.assertTrue(pd.isna(report['stage_h2_N2_act']))
            self.assertAlmostEqual(report['stage_h1_N2N3_act'], 2.5 * factor)
            self.assertEqual(report['stage_h1_fft_win_count'], 4)
            self.assertEqual(report['stage_h1_N2_fft_win_count'], 4)
            self.assertEqual(report['stage_h2_fft_win_count'], 4)

    def test_stage_hour_counts_valid_windows_in_each_slice(self):
        data = np.arange(1030, dtype=float).reshape(-1, 1)
        data[:515] = np.nan
        stages = np.array(['2'] * len(data))
        stage_data, counts, valid_counts = self.node.collect_fft_windows_by_stage(data, stages, 10.0)
        for hour, expected_count, expected_valid in ((0, 515, 0), (1, 514, 514), (2, 1, 1)):
            with self.subTest(hour=hour):
                rhythmic, aperiodic = {}, {}
                self.node.compute_stage_hour_statistics(
                    data, stage_data, counts, valid_counts, 7.0, hour, 1.0, 2.0,
                    np.array([1.0]), rhythmic, aperiodic)
                for report in (rhythmic, aperiodic):
                    for label in ('', 'N2_'):
                        prefix = f'stage_h{hour+1}_{label}'
                        self.assertEqual(report[prefix + 'fft_win_count'], expected_count)
                        self.assertEqual(report[prefix + 'fft_win_valid_count'], expected_valid)

    def test_invalid_fft_step_is_rejected(self):
        for step in (0.0, -1.0, np.nan, np.inf):
            with self.subTest(step=step), self.assertRaises(NodeRuntimeException):
                self.node.compute_stage_hour_statistics(
                    np.empty((0, 1)), {}, {}, {}, step, 0, 1.0, 2.0, np.array([1.0]), {}, {})


if __name__ == '__main__':
    unittest.main()
