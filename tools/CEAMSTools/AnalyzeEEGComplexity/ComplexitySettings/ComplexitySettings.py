#! /usr/bin/env python3
"""
@ Valorisation Recherche HSCM, Societe en Commandite – 2025
See the file LICENCE for full license details.

    ComplexitySettings
    Settings step for the complexity measure, the epoching and the output files.

    Two complexity measures are available, one module each :
        - Lempel-Ziv complexity (LempZiv Complexity module) and its mode
          (univariate, joint or concat);
        - statistical complexity (Statistical Complexity module) : the
          permutation entropy and the statistical complexity of the ordinal
          patterns, with the embedding dimension (D) and the embedding delay
          (tau).
    The widgets of a measure are enabled only when the measure is selected.

    The pipeline holds two chains, one for the sleep stages scope and one for
    the annotations or unscored scope (see FilterStep). Each chain ends with
    one module of each measure. The Filter step activates the chain of the
    scope (events and epoching), this step activates the module of the
    selected measure in that chain and deactivates the three other complexity
    modules. The scope is read from the context shared by the Filter step.

    The settings are sent to the modules of both chains, so the saved process
    holds the same settings in both chains whatever the scope.
"""

import os

from qtpy import QtCore, QtWidgets

from CEAMSModules.StatisticalComplexity.StatisticalComplexity import (
    n_patterns_per_epoch, pattern_count_warning,
)
from CEAMSTools.AnalyzeEEGComplexity.ComplexitySettings.Ui_ComplexitySettings import Ui_ComplexitySettings
from CEAMSTools.AnalyzeEEGComplexity.FilterStep.FilterStep import FilterStep
from commons.BaseStepView import BaseStepView
from flowpipe.ActivationState import ActivationState
from widgets.WarningDialog import WarningDialog
from widgets.WarningDialogWithButtons import WarningDialogWithButtons


class ComplexitySettings(BaseStepView, Ui_ComplexitySettings, QtWidgets.QWidget):
    """
        ComplexitySettings
        Class to send messages between the step-by-step interface and the plugins.
        The goal is to activate the complexity module of the selected measure,
        to inform it of its settings and of the output files, and to inform the
        Epoch Signal module of the epoch length and of the overlap.
    """

    # Complexity measures : key of the measure -> key of its module in a chain
    MEASURE_LZC = "lzc"
    MEASURE_SC = "sc"

    # Sampling rate used when the Resample module can not be read (Hz).
    DEFAULT_SAMPLE_RATE = 250.0

    def __init__(self, **kwargs):
        # The process is modified only once the saved settings are restored.
        self._settings_loaded = False
        self._restore_errors = []
        self._activation_states = {}
        # False when the process has no Statistical Complexity module
        # (process saved before the module was added to the tool).
        self._sc_modules_found = True
        self._sample_rate = ComplexitySettings.DEFAULT_SAMPLE_RATE
        super().__init__(**kwargs)

        # init UI
        self.setupUi(self)

        # Chain analysing the selected sleep stages.
        self._sleep_chain = {
            "epoch": "332c530d-6115-4b6b-82c6-6e9e739430d5",   # Epoch Signal
            "lzc": "7ab4b952-e314-420d-b70c-a52f1b3febc6",     # LempZiv Complexity
            "sc": "eeadd52e-eac3-4e07-870e-39e34a678eee",      # Statistical Complexity
        }
        # Chain analysing the selected annotations or the unscored recording.
        self._annotation_chain = {
            "epoch": "4397e29a-9dd8-46d4-83a4-798d45af21eb",   # Epoch Signal
            "lzc": "7799144a-6620-45c7-bcd4-015d270c9c68",     # LempZiv Complexity
            "sc": "b9949bfe-bd6c-4f80-ab82-043d07874a53",      # Statistical Complexity
        }
        self._chains = [self._sleep_chain, self._annotation_chain]
        # Constant holding the sampling rate of the Resample module.
        self._node_id_sample_rate = "c900cd4f-b94a-4c78-821c-012b207eff60"

        # Topics used to read back the settings already stored in the pipeline.
        # The sleep chain is used as the reference since both chains always hold
        # the same settings.
        sleep_lzc, sleep_sc = self._sleep_chain["lzc"], self._sleep_chain["sc"]
        self._mode_topic = f'{sleep_lzc}.mode'
        self._embedding_dimension_topic = f'{sleep_sc}.embedding_dimension'
        self._embedding_delay_topic = f'{sleep_sc}.embedding_delay'
        # The output files are read from the module of the restored measure.
        self._cohort_file_topics = {
            ComplexitySettings.MEASURE_LZC: f'{sleep_lzc}.cohort_filename',
            ComplexitySettings.MEASURE_SC: f'{sleep_sc}.cohort_filename',
        }
        self._export_details_topics = {
            ComplexitySettings.MEASURE_LZC: f'{sleep_lzc}.export_details',
            ComplexitySettings.MEASURE_SC: f'{sleep_sc}.export_details',
        }
        self._epoch_length_topic = f'{self._sleep_chain["epoch"]}.epoch_length_sec'
        self._overlap_topic = f'{self._sleep_chain["epoch"]}.overlap_sec'
        self._sample_rate_topic = f'{self._node_id_sample_rate}.constant'
        self._topics = [
            self._mode_topic, self._embedding_dimension_topic, self._embedding_delay_topic,
            *self._cohort_file_topics.values(), *self._export_details_topics.values(),
            self._epoch_length_topic, self._overlap_topic, self._sample_rate_topic,
        ]
        for topic in self._topics:
            self._pub_sub_manager.subscribe(self, topic)

        # Radio button of the interface for each measure and each LZC mode.
        self._measure_radio_buttons = {
            ComplexitySettings.MEASURE_LZC: self.lzc_radioButton,
            ComplexitySettings.MEASURE_SC: self.sc_radioButton,
        }
        self._mode_radio_buttons = {
            "univariate": self.univariate_radioButton,
            "joint": self.joint_radioButton,
            "concat": self.concat_radioButton,
        }

        self.cohort_pushButton.clicked.connect(self.on_choose_cohort_file)
        self.lzc_radioButton.toggled.connect(self.on_measure_toggled)
        self.sc_radioButton.toggled.connect(self.on_measure_toggled)
        self.embedding_delay_spinBox.valueChanged.connect(self.update_embedding_delay_ms)

        # Only the widgets are initialized here : the process may already hold
        # saved settings, they are read in load_settings.
        self.enable_measure_widgets()
        self.update_embedding_delay_ms()

    # -------------------------------------------------------------------------
    # Complexity measure
    # -------------------------------------------------------------------------
    def get_current_measure(self):
        """ Return the complexity measure currently selected by the user. """
        for measure, radio_button in self._measure_radio_buttons.items():
            if radio_button.isChecked():
                return measure
        return ""

    def get_current_mode(self):
        """ Return the LZC mode currently selected by the user. """
        for mode, radio_button in self._mode_radio_buttons.items():
            if radio_button.isChecked():
                return mode
        return ""

    def select_mode(self, mode):
        """ Check the radio button matching the mode read from the pipeline. """
        mode = str(mode).strip().lower() if mode is not None else ""
        if mode in self._mode_radio_buttons:
            self._mode_radio_buttons[mode].setChecked(True)
        else:
            self._restore_errors.append(
                f"the Lempel-Ziv complexity mode '{mode}' must be univariate, joint or concat")

    def enable_measure_widgets(self):
        """ Enable the settings of the selected measure only (the LZC modes or
            D and tau), show the warning about the number of patterns and the
            content of the cohort report of the selected measure. Only the
            interface is updated.
        """
        lzc = self.lzc_radioButton.isChecked()
        sc = self.sc_radioButton.isChecked()
        for widget in (*self._mode_radio_buttons.values(), self.univariate_help_label,
                       self.joint_help_label, self.concat_help_label):
            widget.setEnabled(lzc)
        for widget in (self.embedding_dimension_label, self.embedding_dimension_spinBox,
                       self.embedding_dimension_unit_label, self.embedding_delay_label,
                       self.embedding_delay_spinBox, self.embedding_delay_unit_label):
            widget.setEnabled(sc)
        self.patterns_warning.setVisible(sc)
        if sc:
            self.cohort_help_label.setText(
                "One row per recording and per channel, with the permutation entropy "
                "and the statistical complexity.")
        else:
            self.cohort_help_label.setText(
                "One row per recording, and per channel in the univariate mode, with "
                "the Lempel-Ziv complexity.")

    def update_embedding_delay_ms(self):
        """ Show the embedding delay in ms at the sampling rate of the tool, in
            the unit of the embedding delay.
        """
        delay = self.embedding_delay_spinBox.value()
        delay_ms = 1000.0 * delay / self._sample_rate
        self.embedding_delay_unit_label.setText(
            f"{'sample' if delay == 1 else 'samples'} "
            f"({delay_ms:g} ms at {self._sample_rate:g} Hz)")

    # Called when the user selects a measure
    def on_measure_toggled(self, checked):
        if not checked:
            return
        self.enable_measure_widgets()
        # Nothing is sent to the process while the saved settings are restored.
        if self._settings_loaded:
            self.route_complexity_modules()

    # -------------------------------------------------------------------------
    # Activation state of the complexity modules
    # -------------------------------------------------------------------------
    def _scope_chain(self):
        """ Return the chain of the recording scope shared by the Filter step,
            None while the scope is not restored.
        """
        scope = self._context_manager.get(FilterStep.context_Con_scope)
        if scope is None:
            return None
        return self._sleep_chain if scope == "sleep_stages" else self._annotation_chain

    def route_complexity_modules(self):
        """ Activate the module of the selected measure in the chain of the
            scope, and deactivate the three other complexity modules. The
            process is not modified while the scope or the measure is unknown.
        """
        active_chain = self._scope_chain()
        measure = self.get_current_measure()
        if active_chain is None or measure == "":
            return
        for chain in self._chains:
            for key in (ComplexitySettings.MEASURE_LZC, ComplexitySettings.MEASURE_SC):
                state = ActivationState.ACTIVATED \
                    if (chain is active_chain and key == measure) else ActivationState.DEACTIVATED
                self._pub_sub_manager.publish(
                    self, f"{chain[key]}.activation_state_change", state)

    def _restore_measure(self):
        """ Return the measure of the complexity module activated in the
            process, None when the process is not consistent.
        """
        self._activation_states = dict.fromkeys(
            f"{chain[key]}.get_activation_state" for chain in self._chains
            for key in (ComplexitySettings.MEASURE_LZC, ComplexitySettings.MEASURE_SC))
        # NodeGraphicsItem replies synchronously through on_topic_response.
        for topic in self._activation_states:
            self._pub_sub_manager.publish(self, topic, None)
        activated = {key for chain in self._chains
                     for key in (ComplexitySettings.MEASURE_LZC, ComplexitySettings.MEASURE_SC)
                     if self._activation_states[f"{chain[key]}.get_activation_state"]
                     == ActivationState.ACTIVATED}
        # A module that does not answer is not in the process.
        self._sc_modules_found = all(
            self._activation_states[f"{chain[ComplexitySettings.MEASURE_SC]}.get_activation_state"]
            is not None for chain in self._chains)
        if len(activated) != 1:
            return None
        return activated.pop()

    # -------------------------------------------------------------------------
    # Output files
    # -------------------------------------------------------------------------
    def on_choose_cohort_file(self):
        """ Slot called when the user presses Choose to define the cohort report.

        The user types a new file name or selects an existing report. The file
        is not created here, the complexity module creates it during the run.
        The overwrite warning is turned off since an existing report is not
        replaced, the new results are appended to it (as in PSA).
        """
        filename, _ = QtWidgets.QFileDialog.getSaveFileName(
            self, 'Save file as', self.cohort_lineEdit.text(), 'TSV (*.tsv)',
            options=QtWidgets.QFileDialog.DontConfirmOverwrite)
        if filename:
            if not filename.endswith('.tsv'):
                filename = filename + '.tsv'
            self.cohort_lineEdit.setText(filename)

    # -------------------------------------------------------------------------
    # BaseStepView interface
    # -------------------------------------------------------------------------
    def load_settings(self):
        """ Ask the pipeline for the settings already stored in the modules.
            The answers (on_topic_response) only update the interface.
        """
        self._settings_loaded = False
        self._restore_errors = []

        # The measure is the one of the complexity module activated in the process.
        measure = self._restore_measure()
        if measure is None:
            self._pub_sub_manager.publish(
                self, "show_error_message",
                "Could not restore the complexity settings : exactly one complexity "
                "module (LempZiv Complexity or Statistical Complexity) must be "
                "activated in the process.")
            return
        with QtCore.QSignalBlocker(self.lzc_radioButton), \
                QtCore.QSignalBlocker(self.sc_radioButton):
            self._measure_radio_buttons[measure].setChecked(True)

        self._pub_sub_manager.publish(self, self._sample_rate_topic, 'ping')
        self._pub_sub_manager.publish(self, self._mode_topic, 'ping')
        if self._sc_modules_found:
            self._pub_sub_manager.publish(self, self._embedding_dimension_topic, 'ping')
            self._pub_sub_manager.publish(self, self._embedding_delay_topic, 'ping')
        self._pub_sub_manager.publish(self, self._cohort_file_topics[measure], 'ping')
        self._pub_sub_manager.publish(self, self._export_details_topics[measure], 'ping')
        self._pub_sub_manager.publish(self, self._epoch_length_topic, 'ping')
        self._pub_sub_manager.publish(self, self._overlap_topic, 'ping')
        self.enable_measure_widgets()
        self.update_embedding_delay_ms()
        # Invalid saved values are reported instead of being silently replaced
        # by the default values of the interface.
        if self._restore_errors:
            self._pub_sub_manager.publish(
                self, "show_error_message",
                "Could not restore the complexity settings : "
                + "; ".join(self._restore_errors) + ".")
            return
        self._settings_loaded = True

    def on_topic_update(self, topic, message, sender):
        # The recording scope changed in the Filter step : the complexity
        # module follows the chain of the new scope.
        if topic == self._context_manager.topic and message == FilterStep.context_Con_scope:
            if self._settings_loaded:
                self.route_complexity_modules()

    def on_topic_response(self, topic, message, sender):
        """ Update the interface with the settings stored in the pipeline. """
        if topic in self._activation_states:
            self._activation_states[topic] = message
        elif topic == self._mode_topic:
            self.select_mode(message)
        elif topic == self._embedding_dimension_topic:
            self._restore_number(message, self.embedding_dimension_spinBox,
                                 "embedding dimension", int)
        elif topic == self._embedding_delay_topic:
            self._restore_number(message, self.embedding_delay_spinBox,
                                 "embedding delay", int)
        elif topic in self._cohort_file_topics.values():
            self.cohort_lineEdit.setText(str(message).strip() if message is not None else "")
        elif topic in self._export_details_topics.values():
            self.export_details_checkBox.setChecked(
                str(message).strip().lower() in ('true', '1'))
        elif topic == self._epoch_length_topic:
            self._restore_number(message, self.epoch_length_doubleSpinBox, "epoch length")
        elif topic == self._overlap_topic:
            self._restore_number(message, self.overlap_length_doubleSpinBox, "overlap length")
        elif topic == self._sample_rate_topic:
            try:
                self._sample_rate = float(message)
            except (TypeError, ValueError):
                self._sample_rate = ComplexitySettings.DEFAULT_SAMPLE_RATE

    def _restore_number(self, message, spin_box, label, number_type=float):
        """ Show a saved number in a spin box. An empty value was never set :
            the default value of the interface is kept. A value out of the
            range of the spin box is reported.
        """
        if message is None or str(message).strip() == "":
            return
        try:
            value = number_type(float(message))
        except (TypeError, ValueError):
            self._restore_errors.append(f"invalid {label} '{message}'")
            return
        if not spin_box.minimum() <= value <= spin_box.maximum():
            self._restore_errors.append(
                f"the {label} '{message}' must be between {spin_box.minimum():g} "
                f"and {spin_box.maximum():g}")
            return
        spin_box.setValue(value)

    def on_validate_settings(self):
        """ Validate the settings selected by the user. """
        if not self._settings_loaded:
            self._pub_sub_manager.publish(
                self, "show_error_message",
                "The complexity settings could not be restored. "
                "Please check the complexity modules in the process.")
            return False
        measure = self.get_current_measure()
        if measure == "":
            WarningDialog('In "Complexity Settings", choose the complexity measure.')
            return False
        if measure == ComplexitySettings.MEASURE_LZC and self.get_current_mode() == "":
            WarningDialog('In "Complexity Settings", choose the mode of the '
                          'Lempel-Ziv complexity.')
            return False
        if measure == ComplexitySettings.MEASURE_SC and not self._sc_modules_found:
            WarningDialog('The process of this workspace has no Statistical Complexity '
                          'module. Open the tool again to compute the statistical complexity.')
            return False

        epoch_length = self.epoch_length_doubleSpinBox.value()
        overlap = self.overlap_length_doubleSpinBox.value()
        if epoch_length <= 0:
            WarningDialog("The epoch length must be greater than 0 s.")
            return False
        if overlap < 0:
            WarningDialog("The epoch overlap must be greater than or equal to 0 s.")
            return False
        if overlap >= epoch_length:
            WarningDialog("The epoch overlap must be shorter than the epoch length.")
            return False
        # A trimmed window (Filter step) shorter than an epoch gives no epoch.
        trim_duration = self._context_manager.get(FilterStep.context_Con_trim_duration)
        if trim_duration is not None and 0 < trim_duration < epoch_length:
            WarningDialog(
                f'The window to analyse ("Duration" in "Filter Settings", {trim_duration:g} s) '
                f'is shorter than the "Epoch length" ({epoch_length:g} s). It must hold at '
                'least one epoch.')
            return False

        if measure == ComplexitySettings.MEASURE_SC and not self._validate_patterns(epoch_length):
            return False

        # The cohort report is mandatory, as in PSA, it is the main output of
        # the tool.
        cohort_filename = self.cohort_lineEdit.text().strip()
        if cohort_filename == "":
            WarningDialog('In "Complexity Settings", choose the file of the cohort report.')
            return False
        if not os.path.isdir(os.path.dirname(cohort_filename)):
            WarningDialog("The folder of the cohort report does not exist : "
                          f"{os.path.dirname(cohort_filename)}")
            return False
        return True

    def _validate_patterns(self, epoch_length):
        """ Check that the epochs hold enough ordinal patterns for D and tau,
            at the sampling rate of the tool. Too few patterns : the user
            chooses to run anyway (the module writes the same warning in the
            log) or to change the settings.
        """
        n_samples = int(round(epoch_length * self._sample_rate))
        dimension = self.embedding_dimension_spinBox.value()
        delay = self.embedding_delay_spinBox.value()
        if n_patterns_per_epoch(n_samples, dimension, delay) <= 0:
            WarningDialog(
                f"An epoch of {epoch_length:g} s ({n_samples} samples at "
                f"{self._sample_rate:g} Hz) is too short for an ordinal pattern of "
                f"D = {dimension} samples taken every {delay} samples. Use longer "
                "epochs, a smaller embedding dimension or a smaller embedding delay.")
            return False
        warning = pattern_count_warning(n_samples, dimension, delay)
        if warning is not None:
            message = warning.replace("WARNING: ", "", 1)
            return WarningDialogWithButtons.show_warning(
                f"Epochs of {epoch_length:g} s at {self._sample_rate:g} Hz : "
                f"{message[0].lower()}{message[1:]}\n\n"
                "Click OK to run anyway, or Cancel to change the settings.")
        return True

    def on_apply_settings(self):
        """ Send the settings to the modules of both chains, and activate the
            complexity module of the selected measure in the chain of the scope.
        """
        # The settings are also applied when the workspace is saved (without
        # validation) : keep the saved process untouched if it was not restored.
        if not self._settings_loaded:
            return
        epoch_length = str(self.epoch_length_doubleSpinBox.value())
        overlap = str(self.overlap_length_doubleSpinBox.value())
        cohort_filename = self.cohort_lineEdit.text().strip()
        export_details = str(self.export_details_checkBox.isChecked())

        for chain in self._chains:
            self._pub_sub_manager.publish(
                self, f'{chain["epoch"]}.epoch_length_sec', epoch_length)
            self._pub_sub_manager.publish(
                self, f'{chain["epoch"]}.overlap_sec', overlap)
            self._pub_sub_manager.publish(
                self, f'{chain["lzc"]}.mode', self.get_current_mode())
            # Only the activated module writes the output files, both modules
            # get them so the saved process keeps them whatever the measure.
            for key in (ComplexitySettings.MEASURE_LZC, ComplexitySettings.MEASURE_SC):
                self._pub_sub_manager.publish(
                    self, f'{chain[key]}.cohort_filename', cohort_filename)
                self._pub_sub_manager.publish(
                    self, f'{chain[key]}.export_details', export_details)
            if self._sc_modules_found:
                self._pub_sub_manager.publish(
                    self, f'{chain["sc"]}.embedding_dimension',
                    str(self.embedding_dimension_spinBox.value()))
                self._pub_sub_manager.publish(
                    self, f'{chain["sc"]}.embedding_delay',
                    str(self.embedding_delay_spinBox.value()))
        self.route_complexity_modules()

    def __del__(self):
        for topic in self._topics:
            self._pub_sub_manager.unsubscribe(self, topic)
