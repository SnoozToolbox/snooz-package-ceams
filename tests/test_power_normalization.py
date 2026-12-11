"""Run with the Snooz environment and its modules, tools and runtime on PYTHONPATH."""

import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import Mock, call, patch
import warnings

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

import numpy as np
import pandas as pd
from qtpy.QtWidgets import QApplication
from scipy import fft
from scipy.signal import welch

from CEAMSModules.IRASAYASA.IRASAYASA import IRASAYASA
from CEAMSModules.PSACompilation.PSACompilation import PSACompilation
from CEAMSModules.PSACompilation import commons as PSA
from CEAMSModules.PSACompilation.PSACompilationDoc import _get_doc
from CEAMSModules.PSACompilationFOOOF.PSACompilationFOOOF import PSACompilationFOOOF
from CEAMSModules.PSAOnEvents.PSAOnEvents import PSAOnEvents
from CEAMSModules.PSGReader.SignalModel import SignalModel
from CEAMSModules.Stft.Stft import Stft
from CEAMSTools.PowerSpectralAnalysis.SpectralSettings.SpectralSettings import SpectralSettings
from commons.NodeInputException import NodeInputException
from commons.NodeRuntimeException import NodeRuntimeException
from flowpipe.ActivationState import ActivationState


ROOT = Path(__file__).resolve().parents[1]


class SpectralNormalizationSettingsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        self.publisher = Mock()
        context = Mock()
        context.__getitem__ = Mock(return_value=0)
        self.view = SpectralSettings(
            parent_node=None, pub_sub_manager=self.publisher,
            context_manager=context, process_manager=Mock(), asset_manager=Mock(),
        )
        self.view.win_len_lineEdit.setText('5')
        self.view.win_step_lineEdit.setText('5')
        self.view.miniband_lineEdit.setText('1')
        self.view.first_freq_lineEdit.setText('1')
        self.view.last_freq_lineEdit.setText('20')

    def tearDown(self):
        self.view.close()

    def test_saves_normalization_for_all_paths_and_restores_selection(self):
        graph = json.loads(
            (ROOT / 'tools' / 'CEAMSTools' / 'PowerSpectralAnalysis'
             / 'PowerSpectralAnalysis.json').read_text(encoding='utf-8')
        )
        nodes = {node['identifier']: node for node in graph['process_params']['nodes']}
        standard = self.view._node_id_stft_std
        event = self.view._node_id_stft_event
        irasa = self.view._node_id_IRASA
        self.assertTrue(self.view.rms_radioButton.isChecked())
        for norm in ('integrate', 'rms'):
            with self.subTest(norm=norm):
                self.view.on_topic_response(self.view._norm_topic, norm, None)
                self.publisher.reset_mock()
                self.view.on_apply_settings()
                for node_id in (standard, event, irasa):
                    self.publisher.publish.assert_any_call(
                        self.view, f'{node_id}.norm', norm
                    )
                self.assertEqual(
                    nodes[self.view._node_id_PSA_std]['inputs']['PSD']['connections'],
                    {standard: 'psd'},
                )
                self.assertEqual(
                    nodes[self.view._node_id_PSA_FOOOF]['inputs']['PSD']['connections'],
                    {standard: 'psd'},
                )
                self.assertEqual(
                    nodes[self.view._node_id_PSA_evt]['inputs']['PSD']['connections'],
                    {event: 'psd'},
                )
        self.publisher.reset_mock()
        self.view.load_settings()
        self.assertIn(call(self.view, self.view._norm_topic, 'ping'),
                      self.publisher.publish.call_args_list)

    def test_rejects_an_unsupported_saved_normalization(self):
        with self.assertRaisesRegex(ValueError, 'Unsupported'):
            self.view.on_topic_response(self.view._norm_topic, 'noise', None)


class SpectralNormalizationComputationTests(unittest.TestCase):
    def setUp(self):
        self.signal = SignalModel()
        self.signal.sample_rate = 100.0
        self.signal.channel = 'C3'
        self.signal.duration = 10.0
        self.signal.end_time = 10.0
        times = np.arange(1000) / self.signal.sample_rate
        self.signal.samples = 10 * np.sin(2 * np.pi * 10.4 * times)

    def stft(self, norm, window_name='hann'):
        node = Stft(graph=None)
        node._cache_manager = Mock()
        node._log_manager = Mock()
        return node.compute(
            [self.signal], 5, 5, False, window_name, True, norm, ''
        )['psd']

    def export_reports(self, spectra, output, compiler):
        node = compiler(graph=None)
        node._log_manager = Mock()
        events = pd.DataFrame({
            'group': ['Events'], 'name': ['event'], 'start_sec': [0.0],
            'duration_sec': [10.0], 'channels': ['C3'],
        })
        stages = pd.DataFrame({
            'name': ['2', '2'], 'start_sec': [0.0, 5.0],
            'duration_sec': [5.0, 5.0],
        })
        subject = {'filename': 'subject', 'id1': '', 'id2': ''}
        cycles = pd.DataFrame({'start_sec': [0.0], 'duration_sec': [10.0]})
        constants = {'N_HOURS': 0, 'N_CYCLES': 0}
        cycle_info = {key: '' for key in _get_doc(0, 0) if key.startswith('cyc_def_')}
        if compiler is PSACompilationFOOOF:
            node.FOOOF = Mock(side_effect=lambda power, *args: (np.ones_like(power), power))
        with patch(
                'CEAMSModules.SleepReport.SleepReport.get_sleep_cycle_parameters',
                return_value=cycle_info), warnings.catch_warnings():
            warnings.simplefilter('ignore', RuntimeWarning)
            if compiler is PSAOnEvents:
                node.compute(
                    subject, spectra, events, {'subject': 'Events'}, {'subject': 'event'},
                    1, 1, 10, 1, 0, 0, {}, '', '', cycles, constants, str(output),
                )
            else:
                node.compute(
                    subject, spectra, events, stages, 1, 1, 10,
                    1, 0, 0, {}, '', '', cycles, constants, str(output),
                )
        if compiler is PSACompilationFOOOF:
            return [
                output.with_name(output.stem + suffix + output.suffix)
                for suffix in ('_periodic', '_aperiodic')
            ]
        return [output]

    def assert_report_metadata(self, path, norm, window_name, compiler):
        report = pd.read_csv(path, sep='\t')
        self.assertFalse(report.empty)
        self.assertEqual(set(report['fft_normalization']), {norm})
        self.assertEqual(set(report['fft_window']), {str(window_name)})
        info_path = path.with_name(path.stem + '_info' + path.suffix)
        info = pd.read_csv(info_path, sep='\t', header=None)
        documented_columns = list(info.iloc[:, 0 if compiler is PSAOnEvents else 1])
        self.assertEqual(
            list(report.columns),
            [column for column in documented_columns if column in report.columns],
        )

    def test_stft_metadata_reaches_standard_event_and_fooof_reports(self):
        with TemporaryDirectory() as folder:
            for norm in ('rms', 'integrate'):
                for window_name in ('hann', 'hamming', ('tukey', 0.25)):
                    spectra = self.stft(norm, window_name)
                    for compiler in (PSACompilation, PSAOnEvents, PSACompilationFOOOF):
                        with self.subTest(norm=norm, window=window_name, compiler=compiler.__name__):
                            output = Path(folder) / f'{compiler.__name__}_{norm}_{window_name}.tsv'
                            for path in self.export_reports(spectra, output, compiler):
                                self.assert_report_metadata(path, norm, window_name, compiler)

    def test_irasa_metadata_reaches_both_component_reports(self):
        self.signal.samples += np.random.default_rng(42).normal(size=1000)
        with TemporaryDirectory() as folder:
            for norm in ('rms', 'integrate'):
                for window_name in ('hann', 'hamming', ('tukey', 0.25)):
                    with self.subTest(norm=norm, window=window_name), warnings.catch_warnings():
                        warnings.filterwarnings('ignore', message='nperseg.*')
                        spectra = IRASAYASA(graph=None).compute(
                            [self.signal], 5, 5, window_name, 1, 10, norm=norm
                        )
                        for component, values in spectra.items():
                            output = Path(folder) / f'{component}_{norm}_{window_name}.tsv'
                            for path in self.export_reports(values, output, PSACompilation):
                                self.assert_report_metadata(path, norm, window_name, PSACompilation)

    def test_missing_spectral_metadata_is_reported_as_unknown(self):
        spectra = self.stft('rms')
        for item in spectra:
            item.pop('norm', None)
            item.pop('window_name', None)
        with TemporaryDirectory() as folder:
            for compiler in (PSACompilation, PSAOnEvents, PSACompilationFOOOF):
                with self.subTest(compiler=compiler.__name__):
                    output = Path(folder) / f'{compiler.__name__}.tsv'
                    for path in self.export_reports(spectra, output, compiler):
                        self.assert_report_metadata(path, 'unknown', 'unknown', compiler)

    def test_mixed_spectral_metadata_for_one_channel_is_rejected(self):
        spectrum = self.stft('rms')[0]
        for field, value in (('norm', 'integrate'), ('window_name', 'hamming')):
            with self.subTest(field=field):
                with self.assertRaises(NodeRuntimeException):
                    PSA.get_PSD_info('test', [spectrum, spectrum | {field: value}], 'C3')
                missing = {key: val for key, val in spectrum.items() if key != field}
                with self.assertRaises(NodeRuntimeException):
                    PSA.get_PSD_info('test', [spectrum, missing], 'C3')

    def test_reports_append_matching_schemas_and_reject_old_headers(self):
        spectra = self.stft('rms')
        with TemporaryDirectory() as folder:
            for compiler in (PSACompilation, PSAOnEvents, PSACompilationFOOOF):
                with self.subTest(compiler=compiler.__name__):
                    output = Path(folder) / f'{compiler.__name__}.tsv'
                    paths = self.export_reports(spectra, output, compiler)
                    original = pd.read_csv(paths[0], sep='\t')
                    self.export_reports(spectra, output, compiler)
                    self.assertEqual(len(pd.read_csv(paths[0], sep='\t')), 2 * len(original))
                    old_report = pd.read_csv(paths[-1], sep='\t').drop(
                        columns=['fft_normalization', 'fft_window']
                    )
                    old_report.to_csv(paths[-1], sep='\t', index=False)
                    before = [path.read_bytes() for path in paths]
                    with self.assertRaisesRegex(NodeRuntimeException, 'new output filename'):
                        self.export_reports(spectra, output, compiler)
                    self.assertEqual([path.read_bytes() for path in paths], before)

    def test_standard_and_event_paths_preserve_band_sums(self):
        band_powers = {}
        for norm in ('rms', 'integrate'):
            psd = self.stft(norm)
            spectrum = psd[0]['psd']
            frequencies = psd[0]['freq_bins']
            band = (frequencies >= 10) & (frequencies < 11)
            standard = PSACompilation(graph=None)
            average, _ = standard.compute_fft_win_div(
                spectrum, np.array(['2'] * len(spectrum)), 'total'
            )
            indices = np.flatnonzero(band)
            standard_power = standard._sum_minibands(
                average, np.array([[indices[0], indices[-1]]]), len(spectrum)
            )[0]
            event = PSAOnEvents(graph=None)
            event.compute_fft_win_event(
                ['event'], event._index_psd_by_start_sample(psd),
                pd.DataFrame({'name': ['event'], 'start_sec': [0.0]}), 'C3',
            )
            event_power = event.PSD_avg_per_event['total_act'][band].sum()
            self.assertAlmostEqual(standard_power, event_power)
            band_powers[norm] = standard_power
        self.assertAlmostEqual(band_powers['rms'], 75.0)
        self.assertAlmostEqual(band_powers['integrate'], 50.0)

    def test_fooof_receives_normalized_power_and_preserves_rhythmic_ratio(self):
        node = PSACompilationFOOOF(graph=None)
        node._log_manager = Mock()
        node._fooof_filename = 'synthetic'
        node._fooof_channel = 'C3'
        node.fooof_fit_quality = {}
        frequencies = np.arange(1, 25, 0.2)
        spectrum = 10 ** (
            2 - np.log10(frequencies) + 0.5 * np.exp(-(frequencies - 10) ** 2 / 2)
        )
        rms_ratio, rms_aperiodic = node.FOOOF(
            spectrum, 1, 24, frequencies, 'total'
        )
        integrated_ratio, integrated_aperiodic = node.FOOOF(
            spectrum * (2 / 3), 1, 24, frequencies, 'total'
        )
        np.testing.assert_allclose(integrated_ratio, rms_ratio, rtol=1e-4)
        np.testing.assert_allclose(
            integrated_aperiodic, rms_aperiodic * (2 / 3), rtol=1e-4
        )

    def test_irasa_scales_aperiodic_power_but_not_the_rhythmic_ratio(self):
        node = IRASAYASA(graph=None)
        self.assertEqual(node.inputs['norm'].value, 'rms')
        for samples_per_window in (500, 503):
            with self.subTest(samples_per_window=samples_per_window):
                window_sec = samples_per_window / self.signal.sample_rate
                rng = np.random.default_rng(42)
                self.signal.samples = rng.normal(size=samples_per_window * 2)
                self.signal.samples[samples_per_window:] = np.nan
                with warnings.catch_warnings():
                    warnings.filterwarnings('ignore', message='nperseg.*')
                    legacy = node.compute(
                        [self.signal], window_sec, window_sec, 'hann', 1, 10
                    )
                    integrated = node.compute(
                        [self.signal], window_sec, window_sec, 'hann', 1, 10,
                        norm='integrate',
                    )
                rms_ratio = legacy['rhythmic_psd'][0]['psd']
                ratio = integrated['rhythmic_psd'][0]['psd']
                aperiodic = integrated['arhythmic_psd'][0]['psd']
                np.testing.assert_allclose(ratio, rms_ratio, equal_nan=True)
                np.testing.assert_array_equal(
                    integrated['arhythmic_psd'][0]['freq_bins'],
                    legacy['arhythmic_psd'][0]['freq_bins'],
                )
                self.assertTrue(np.isnan(aperiodic[1]).all())
                nfft = fft.next_fast_len(samples_per_window, real=True)
                frequencies, density = welch(
                    self.signal.samples[:samples_per_window],
                    self.signal.sample_rate, nperseg=samples_per_window,
                    nfft=nfft, window='hann', detrend=False, average='median',
                    scaling='density',
                )
                band = (frequencies >= 1) & (frequencies <= 10)
                expected_power = density[band] * self.signal.sample_rate / nfft
                np.testing.assert_allclose(
                    ratio[0] * aperiodic[0], expected_power, rtol=1e-10
                )
                if samples_per_window == 500:
                    np.testing.assert_allclose(
                        aperiodic, legacy['arhythmic_psd'][0]['psd'] * (2 / 3),
                        equal_nan=True,
                    )

    def test_irasa_rejects_unsupported_normalization(self):
        with self.assertRaises(NodeInputException):
            IRASAYASA(graph=None).compute(
                [], 5, 5, 'hann', 1, 20, norm='noise'
            )

    def test_irasa_saved_normalization_and_old_workspace_default(self):
        node = IRASAYASA(graph=None)
        node.inputs['norm'].value = 'integrate'
        snapshot = node.to_json()
        snapshot[ActivationState.KEY] = ActivationState.ACTIVATED
        restored = IRASAYASA(graph=None)
        restored.post_deserialize(snapshot)
        self.assertEqual(restored.inputs['norm'].value, 'integrate')

        del snapshot['inputs']['norm']
        legacy = IRASAYASA(graph=None)
        legacy.post_deserialize(snapshot)
        self.assertEqual(legacy.inputs['norm'].value, 'rms')


if __name__ == '__main__':
    unittest.main()
