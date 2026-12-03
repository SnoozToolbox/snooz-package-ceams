"""Optional cohort and event exports for DetectArtifacts.

2.9.1: Preview channel exclusion settings without changing processing.
"""

from qtpy import QtWidgets

from commons.BaseStepView import BaseStepView
from flowpipe.ActivationState import ActivationState
from CEAMSTools.DetectArtifacts.OutputFilesStep.Ui_ChannelExclusion import Ui_ChannelExclusion


DETAILS_ID = 'd960b844-0e61-4c0a-a583-65fa1d716377'
CYCLES_ID = 'f79b13a3-4fe3-4385-bc99-cad844551903'

DETECTORS = {
    'flatline': 'bb852d74-45b5-4bd3-9e8b-73ae5ef93f7f',
    'high_freq_relative': '55ca6e02-e2b3-469e-b5f9-a878d1b3ec2c',
    'high_freq_absolute': '787ab295-8f3b-4a76-91b6-4d0303261d73',
    'high_freq_ratio': '28ae29a0-a8bb-4c74-b8de-ede9f8a80a73',
    'persistent_noise': '3c2ea592-fbbd-4d95-9be9-c2414157ddc0',
    'persistent_noise_ratio': '2ced22e1-d8b3-433d-a391-3825a8c78e9a',
    'power_line_relative': 'eb5f8c18-de1e-4bef-a747-2888c774c878',
    'power_line_absolute': 'ff04ef89-738b-46be-a8d4-0a5f2fd3aa31',
    'baseline_variation': 'ea6060df-a4da-4ec1-a75c-399ece7a3c1b',
    'muscle_emg': 'a64a02ed-d17b-493d-8175-2c85c48731d9',
    'muscle_eeg': '77e5dad4-f76e-46a0-bf68-6f0d3c677318',
    'muscle_eeg_alone': '060cb108-2c37-4fc9-9e89-83b777133d01',
}
EVENT_OUTPUTS = {
    'high_freq_output': '7ce07ce2-8bf7-4f06-90e7-8ae711a95b17',
    'persistent_noise_output': '2ef4219f-6bac-434c-8f1b-4e5663a31caf',
    'power_line_output': '4e80b8d8-9152-4b8b-b0e7-58e2ca385ac2',
    'muscle_output': '7086f99a-7774-468d-ae49-a707a60ae645',
    'artifact_output': 'ac5efd3e-15f4-428c-a5d7-5b5ac3fce300',
}


class OutputFilesStep(BaseStepView, QtWidgets.QWidget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        node = self.process_manager.get_node_by_id(DETAILS_ID)
        self._view = node.create_settings_view()
        self._view.title_label.setText('Output Files')
        self._view.title_label.show()
        self._view.subtitle_label.setText(
            'Choose optional reports and settings for artifact annotations and channel exclusion.'
        )
        self._exclusion_widget = QtWidgets.QWidget(self._view.content_widget)
        self._exclusion_view = Ui_ChannelExclusion()
        self._exclusion_view.setupUi(self._exclusion_widget)
        self._view.content_layout.addWidget(self._exclusion_widget)
        self._view.checkBox_cohort_file.toggled.connect(self._set_exclusion_available)
        self._set_exclusion_available(self._view.checkBox_cohort_file.isChecked())
        layout = QtWidgets.QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.addWidget(self._view)
        self._parameter_topics = {}
        self._parameters = {}
        detector_topics = {
            'flatline_activation': (DETECTORS['flatline'], 'get_activation_state'),
            'flatline_event_group': (DETECTORS['flatline'], 'event_group'),
            'flatline_event_name': (DETECTORS['flatline'], 'event_name'),
            'flatline_threshold_val': (DETECTORS['flatline'], 'threshold_val'),
            'high_freq_burst_activation': (DETECTORS['high_freq_absolute'], 'get_activation_state'),
            'high_freq_burst_event_group': (EVENT_OUTPUTS['high_freq_output'], 'new_event_group'),
            'high_freq_burst_event_name': (EVENT_OUTPUTS['high_freq_output'], 'new_event_name'),
            'high_freq_burst_thresholdA': (DETECTORS['high_freq_absolute'], 'threshold_val'),
            'high_freq_burst_thresholdB': (DETECTORS['high_freq_relative'], 'threshold_val'),
            'high_freq_burst_thresholdC': (DETECTORS['high_freq_ratio'], 'threshold_val'),
            'persistent_noise_activation': (DETECTORS['persistent_noise'], 'get_activation_state'),
            'persistent_noise_event_group': (EVENT_OUTPUTS['persistent_noise_output'], 'new_event_group'),
            'persistent_noise_event_name': (EVENT_OUTPUTS['persistent_noise_output'], 'new_event_name'),
            'persistent_noise_thresholdA': (DETECTORS['persistent_noise'], 'threshold_val'),
            'persistent_noise_thresholdB': (DETECTORS['persistent_noise_ratio'], 'threshold_val'),
            'power_line_activation': (DETECTORS['power_line_relative'], 'get_activation_state'),
            'power_line_event_group': (EVENT_OUTPUTS['power_line_output'], 'new_event_group'),
            'power_line_event_name': (EVENT_OUTPUTS['power_line_output'], 'new_event_name'),
            'power_line_thresholdA': (DETECTORS['power_line_absolute'], 'threshold_val'),
            'power_line_thresholdB': (DETECTORS['power_line_relative'], 'threshold_val'),
            'power_line_frequency': (DETECTORS['power_line_relative'], 'low_freq'),
            'baseline_variation_activation': (DETECTORS['baseline_variation'], 'get_activation_state'),
            'baseline_variation_event_group': (DETECTORS['baseline_variation'], 'event_group'),
            'baseline_variation_event_name': (DETECTORS['baseline_variation'], 'event_name'),
            'baseline_variation_threshold_val': (DETECTORS['baseline_variation'], 'threshold_val'),
            'muscle_activation': (DETECTORS['muscle_eeg_alone'], 'get_activation_state'),
            'muscle_event_group': (DETECTORS['muscle_eeg_alone'], 'event_group'),
            'muscle_event_name_eeg': (DETECTORS['muscle_eeg_alone'], 'event_name'),
            'muscle_event_name_eeg_emg': (EVENT_OUTPUTS['muscle_output'], 'new_event_name'),
            'muscle_thresholdA': (DETECTORS['muscle_eeg_alone'], 'threshold_val'),
            'muscle_thresholdB': (DETECTORS['muscle_emg'], 'threshold_val'),
            'muscle_thresholdC': (DETECTORS['muscle_eeg'], 'threshold_val'),
        }
        for column, (identifier, field) in detector_topics.items():
            self._parameter_topics[f'{identifier}.{field}'] = column
        artifact_output = EVENT_OUTPUTS['artifact_output']
        for field in ('new_event_group', 'new_event_name'):
            self._parameter_topics[f'{artifact_output}.{field}'] = f'artifact_output_{field}'
        self._add_parameters('bandpass', 'e5120882-ba1a-48c6-8414-a51b2286ce65', ('type', 'cutoff'))
        self._add_parameters('notch', 'd5bec732-c479-4928-aea5-75484116f972', ('type', 'cutoff'))
        stages_id = 'd7196198-e2f9-432c-9134-c825e7a19193'
        for field in ('stages', 'in_cycle', 'exclude_nremp', 'exclude_remp'):
            self._parameter_topics[f'{stages_id}.{field}'] = f'selection_{field}'

    def _set_exclusion_available(self, enabled):
        if not enabled:
            self._exclusion_view.exclude_channels_checkBox.setChecked(False)
        self._exclusion_view.exclude_channels_checkBox.setEnabled(enabled)

    def _add_parameters(self, prefix, identifier, fields):
        self._parameter_topics[f'{identifier}.get_activation_state'] = f'{prefix}_activation_state'
        for field in fields:
            self._parameter_topics[f'{identifier}.{field}'] = f'{prefix}_{field}'

    def load_settings(self):
        self._view.load_settings()

    def on_topic_response(self, topic, message, sender):
        if topic in self._parameter_topics:
            column = self._parameter_topics[topic]
            if column == 'power_line_frequency':
                try:
                    low_freq = float(message)
                except (TypeError, ValueError) as error:
                    raise RuntimeError(f"Invalid power line detector frequency: {message!r}") from error
                if low_freq not in (49, 59):
                    raise RuntimeError(f"Invalid power line detector frequency: {message!r}")
                message = int(low_freq + 1)
            self._parameters[column] = message

    def on_validate_settings(self):
        return self._view.on_validate_settings()

    def on_apply_settings(self):
        self._view.on_apply_settings()
        enabled = self._view.checkBox_cohort_file.isChecked() or self._view.checkBox_artifact_file.isChecked()
        state = ActivationState.ACTIVATED if enabled else ActivationState.DEACTIVATED
        if enabled:
            # This is the last step: all detector sub-steps have applied their settings.
            self._parameters = {}
            for topic in self._parameter_topics:
                message = None if topic.endswith('.get_activation_state') else 'ping'
                self._pub_sub_manager.publish(self, topic, message)
            missing = set(self._parameter_topics.values()) - self._parameters.keys()
            if missing:
                raise RuntimeError(f"Cannot collect artifact report parameters: {sorted(missing)}")
            self._pub_sub_manager.publish(self, f'{DETAILS_ID}.artifact_parameters', repr(self._parameters))
        for identifier in (DETAILS_ID, CYCLES_ID):
            self._pub_sub_manager.publish(self, f'{identifier}.activation_state_change', state)
