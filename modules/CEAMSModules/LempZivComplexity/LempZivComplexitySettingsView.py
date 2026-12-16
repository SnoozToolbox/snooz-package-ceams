"""
@ Valorisation Recherche HSCM, Societe en Commandite – 2025
See the file LICENCE for full license details.

    Settings viewer of the LempZivComplexity plugin
"""

from qtpy import QtWidgets

from CEAMSModules.LempZivComplexity.Ui_LempZivComplexitySettingsView import Ui_LempZivComplexitySettingsView
from commons.BaseSettingsView import BaseSettingsView
from widgets.WarningDialog import WarningDialog

class LempZivComplexitySettingsView(BaseSettingsView, Ui_LempZivComplexitySettingsView, QtWidgets.QWidget):
    """
        LempZivComplexityView set the LempZivComplexity settings : the mode
        (radio buttons), the cohort report and the detailed tables.

        The other inputs (recording_path, subject_info, epochs and events) are
        connected to other modules in the process, they are not shown.
    """
    def __init__(self, parent_node, pub_sub_manager, **kwargs):
        super().__init__(**kwargs)
        self._parent_node = parent_node
        self._pub_sub_manager = pub_sub_manager

        # init UI
        self.setupUi(self)
        # The value of the mode input for each radio button.
        self._mode_radio_buttons = {
            'univariate': self.univariate_radioButton,
            'joint': self.joint_radioButton,
            'concat': self.concat_radioButton,
        }

        # Subscribe to the proper topics to send/get data from the node
        self._mode_topic = f'{self._parent_node.identifier}.mode'
        self._pub_sub_manager.subscribe(self, self._mode_topic)
        self._cohort_filename_topic = f'{self._parent_node.identifier}.cohort_filename'
        self._pub_sub_manager.subscribe(self, self._cohort_filename_topic)
        self._export_details_topic = f'{self._parent_node.identifier}.export_details'
        self._pub_sub_manager.subscribe(self, self._export_details_topic)


    def load_settings(self):
        """ Called when the settingsView is opened by the user
        Ask for the settings to the publisher to display on the SettingsView
        """
        self._pub_sub_manager.publish(self, self._mode_topic, 'ping')
        self._pub_sub_manager.publish(self, self._cohort_filename_topic, 'ping')
        self._pub_sub_manager.publish(self, self._export_details_topic, 'ping')


    def on_apply_settings(self):
        """ Called when the user clicks on "Run" or "Save workspace"
        """
        # Send the settings to the publisher for inputs to LempZivComplexity
        mode = next(mode for mode, button in self._mode_radio_buttons.items() if button.isChecked())
        self._pub_sub_manager.publish(self, self._mode_topic, mode)
        self._pub_sub_manager.publish(self, self._cohort_filename_topic,
                                      self.cohort_filename_lineedit.text())
        self._pub_sub_manager.publish(self, self._export_details_topic,
                                      str(self.export_details_checkBox.isChecked()))


    def on_topic_update(self, topic, message, sender):
        """ Only used in a custom step of a tool, you can ignore it.
        """
        pass


    def on_topic_response(self, topic, message, sender):
        """ Called by the publisher to init settings in the SettingsView
        """
        if topic == self._mode_topic:
            # Same reading as the module : an empty mode is the default (joint).
            mode = str(message).strip().lower() if message is not None else ''
            if mode == '':
                mode = 'joint'
            if mode in self._mode_radio_buttons:
                self._mode_radio_buttons[mode].setChecked(True)
            else:
                self.joint_radioButton.setChecked(True)
                WarningDialog(f'LempZiv Complexity: the saved mode "{message}" is not univariate, '
                              'joint or concat. "Joint" is shown instead.')
        if topic == self._cohort_filename_topic:
            self.cohort_filename_lineedit.setText(str(message) if message is not None else '')
        if topic == self._export_details_topic:
            # Same conversion as the module (complexity_utils.to_bool).
            self.export_details_checkBox.setChecked(
                str(message).strip().lower() in ('true', '1', 'yes'))


    def on_choose_cohort_file(self):
        """ Slot called when the user presses Choose to define the cohort report.

        The user types a new file name or selects an existing report. The file
        is not created here, the module creates it during the run. The
        overwrite warning is turned off since an existing report is not
        replaced, the new results are appended to it.
        """
        filename, _ = QtWidgets.QFileDialog.getSaveFileName(
            self, 'Save file as', self.cohort_filename_lineedit.text(), 'TSV (*.tsv)',
            options=QtWidgets.QFileDialog.DontConfirmOverwrite)
        if filename:
            if not filename.endswith('.tsv'):
                filename = filename + '.tsv'
            self.cohort_filename_lineedit.setText(filename)


   # Called when the user delete an instance of the plugin
    def __del__(self):
        if self._pub_sub_manager is not None:
            self._pub_sub_manager.unsubscribe(self, self._mode_topic)
            self._pub_sub_manager.unsubscribe(self, self._cohort_filename_topic)
            self._pub_sub_manager.unsubscribe(self, self._export_details_topic)
