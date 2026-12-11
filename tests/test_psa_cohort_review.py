"""Run with the Snooz Python environment and modules on PYTHONPATH."""

import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import Mock

import numpy as np
import pandas as pd

from CEAMSModules.PSACohortReview.PSACohortReview import PSACohortReview
from CEAMSModules.PSACohortReview.PSACohortReviewSettingsView import (
    PSACohortReviewSettingsView,
)
from CEAMSModules.Stft.Stft import Stft


class PSACohortReviewBandTests(unittest.TestCase):
    def setUp(self):
        self.node = PSACohortReview(graph=None)
        self.starts = pd.Series([1.0, 2.0, 3.0, 4.0])
        self.stops = pd.Series([2.0, 3.0, 4.0, 5.0])
        self.data = pd.DataFrame({'total_act': [3.0, 6.0, 9.0, 12.0]})

    def band(self, start, stop, den_start=np.nan, den_stop=np.nan):
        return pd.Series([start, stop, den_start, den_stop],
                         index=self.node.freq_band_label)

    def test_absolute_single_and_multiple_bins(self):
        for start, stop, expected in ((1, 2, 2.0), (1, 4, 12.0)):
            with self.subTest(start=start, stop=stop):
                _, _, result = self.node._compute_rel_band_act(
                    self.data, self.band(start, stop), self.starts, self.stops)
                self.assertAlmostEqual(result['total_act'], expected)

    def test_relative_power_and_missing_band_are_unchanged(self):
        _, _, result = self.node._compute_rel_band_act(
            self.data, self.band(1, 3, 1, 5), self.starts, self.stops)
        self.assertAlmostEqual(result['total_act'], 30.0)
        _, _, result = self.node._compute_rel_band_act(
            self.data, self.band(1, 6), self.starts, self.stops)
        self.assertTrue(pd.isna(result['total_act']))

    def test_standard_channel_and_roi_use_corrected_absolute_power(self):
        self.node.PSA_df = pd.DataFrame({
            'filename': ['subject'] * 4,
            'channel_label': ['C3', 'C3', 'C4', 'C4'],
            'freq_low_Hz': [1.0, 2.0, 1.0, 2.0],
            'freq_high_Hz': [2.0, 3.0, 2.0, 3.0],
            'total_act': [3.0, 6.0, 6.0, 12.0],
        })
        data = self.node.PSA_df[['total_act']]
        bands = pd.DataFrame([self.band(1, 3)])
        channels = {'subject': [['C3', 'C4'], ['C3', 'C4'], [True, True]]}
        channel_result = self.node._compile_1subject_std_chan(
            'subject', channels, bands, data)
        roi_result = self.node._compile_1subject_ROIs(
            'subject', {'ROI': [['C3', 'C4'], False]},
            {'subject': [['ROI', True]]}, bands, data)
        self.assertAlmostEqual(channel_result['total_act_abs_C3_1_3'], 6.0)
        self.assertAlmostEqual(channel_result['total_act_abs_C4_1_3'], 12.0)
        self.assertAlmostEqual(roi_result['total_act_abs_ROI_1_3'], 9.0)

    def test_corrected_rms_matches_integrate_for_hann(self):
        fs = 100
        samples = 10 * np.sin(2 * np.pi * 10 * np.arange(400) / fs)
        stft = Stft(graph=None)
        rms, freqs = stft.fft_norm(samples, fs, 4, 4, norm='rms')
        integrated, _ = stft.fft_norm(samples, fs, 4, 4, norm='integrate')
        bins = (freqs >= 8) & (freqs < 12)
        data = pd.DataFrame({'total_act': [
            rms[0, (freqs >= start) & (freqs < start + 1)].sum()
            for start in range(8, 12)
        ]})
        _, _, result = self.node._compute_rel_band_act(
            data, self.band(8, 12),
            pd.Series([8.0, 9.0, 10.0, 11.0]),
            pd.Series([9.0, 10.0, 11.0, 12.0]))
        self.assertAlmostEqual(result['total_act'], integrated[0, bins].sum())
        self.assertAlmostEqual(result['total_act'], 50.0)

    def test_export_corrects_transposed_power_but_not_clean_report(self):
        source = pd.DataFrame({
            'filename': ['subject'] * 4,
            'channel_label': ['C3'] * 4,
            'fft_normalization': ['rms'] * 4,
            'fft_window': ['hann'] * 4,
            'freq_low_Hz': self.starts,
            'freq_high_Hz': self.stops,
            'total_act': self.data['total_act'],
        })
        bands = pd.DataFrame([self.band(1, 3), self.band(1, 3, 1, 5)])
        self.node._log_manager = Mock()
        with TemporaryDirectory() as folder:
            input_path = Path(folder) / 'source.tsv'
            source.to_csv(input_path, sep='\t', index=False)
            output_path = Path(folder) / 'result.tsv'
            self.node.compute(
                repr([str(input_path)]),
                repr({'subject': [['C3'], ['C3'], [True]]}),
                '{}', '{}', bands.to_string(), 'Total', 1, 1, str(output_path))
            clean = pd.read_csv(Path(folder) / 'result_clean.tsv', sep='\t')
            transposed = pd.read_csv(Path(folder) / 'result_transposed.tsv', sep='\t')
        pd.testing.assert_frame_equal(clean, source)
        self.assertAlmostEqual(transposed.loc[0, 'total_act_abs_C3_1_3'], 6.0)
        self.assertAlmostEqual(transposed.loc[0, 'total_act_rel_C3_1_3'], 30.0)


class PSACohortReviewFrequencyBinTests(unittest.TestCase):
    def test_frequency_bin_signature_ignores_row_order_and_duplicates(self):
        first = pd.DataFrame({
            'freq_low_Hz': ['2', '1', '1'],
            'freq_high_Hz': ['3', '2', '2'],
        })
        reordered = pd.DataFrame({
            'freq_low_Hz': ['1.0', '2.0'],
            'freq_high_Hz': ['2.0', '3.0'],
        })
        different = pd.DataFrame({
            'freq_low_Hz': ['1.0', '2.0'],
            'freq_high_Hz': ['2.0', '4.0'],
        })

        first_signature = PSACohortReviewSettingsView._frequency_bin_signature(first)
        self.assertEqual(first_signature,
                         PSACohortReviewSettingsView._frequency_bin_signature(reordered))
        self.assertNotEqual(first_signature,
                            PSACohortReviewSettingsView._frequency_bin_signature(different))

    def test_frequency_bin_signature_rejects_non_numeric_values(self):
        frequency_bins = pd.DataFrame({
            'freq_low_Hz': ['1', 'invalid'],
            'freq_high_Hz': ['2', '3'],
        })

        with self.assertRaises(ValueError):
            PSACohortReviewSettingsView._frequency_bin_signature(frequency_bins)


if __name__ == '__main__':
    unittest.main()
