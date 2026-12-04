"""
@ Valorisation Recherche HSCM, Societe en Commandite – 2025
See the file LICENCE for full license details.

    Settings viewer of the StatisticalComplexity plugin
"""

from qtpy import QtWidgets

from CEAMSModules.StatisticalComplexity.Ui_StatisticalComplexitySettingsView import Ui_StatisticalComplexitySettingsView
from commons.BaseSettingsView import BaseSettingsView
from widgets.WarningDialog import WarningDialog

class StatisticalComplexitySettingsView(BaseSettingsView, Ui_StatisticalComplexitySettingsView, QtWidgets.QWidget):
    """
        StatisticalComplexityView set the StatisticalComplexity settings :
        the embedding dimension D and the embedding delay tau (spin boxes with
        the limits of the module), the cohort report and the detailed tables.

        The other inputs (recording_path, subject_info, epochs and events) are
        connected to other modules in the process, they are not shown.
    """
    def __init__(self, parent_node, pub_sub_manager, **kwargs):
        super().__init__(**kwargs)
        self._parent_node = parent_node
        self._pub_sub_manager = pub_sub_manager

        # init UI
        self.setupUi(self)

        # Saved values that the spin boxes can not show (reported when the
        # settings are loaded).
        self._restore_errors = []

        # Subscribe to the proper topics to send/get data from the node
        self._embedding_dimension_topic = f'{self._parent_node.identifier}.embedding_dimension'
        self._pub_sub_manager.subscribe(self, self._embedding_dimension_topic)
        self._embedding_delay_topic = f'{self._parent_node.identifier}.embedding_delay'
        self._pub_sub_manager.subscribe(self, self._embedding_delay_topic)
        self._cohort_filename_topic = f'{self._parent_node.identifier}.cohort_filename'
        self._pub_sub_manager.subscribe(self, self._cohort_filename_topic)
        self._export_details_topic = f'{self._parent_node.identifier}.export_details'
        self._pub_sub_manager.subscribe(self, self._export_details_topic)


    def load_settings(self):
        """ Called when the settingsView is opened by the user
        Ask for the settings to the publisher to display on the SettingsView
        """
        self._restore_errors = []
        self._pub_sub_manager.publish(self, self._embedding_dimension_topic, 'ping')
        self._pub_sub_manager.publish(self, self._embedding_delay_topic, 'ping')
        self._pub_sub_manager.publish(self, self._cohort_filename_topic, 'ping')
        self._pub_sub_manager.publish(self, self._export_details_topic, 'ping')
        if self._restore_errors:
            WarningDialog("\n".join(self._restore_errors))


    def on_apply_settings(self):
        """ Called when the user clicks on "Run" or "Save workspace"
        """
        # Send the settings to the publisher for inputs to StatisticalComplexity
        self._pub_sub_manager.publish(self, self._embedding_dimension_topic,
                                      str(self.embedding_dimension_spinBox.value()))
        self._pub_sub_manager.publish(self, self._embedding_delay_topic,
                                      str(self.embedding_delay_spinBox.value()))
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
        if topic == self._embedding_dimension_topic:
            self._show_integer(message, self.embedding_dimension_spinBox, '"Embedding dimension (D)"')
        if topic == self._embedding_delay_topic:
            self._show_integer(message, self.embedding_delay_spinBox, '"Embedding delay (τ)"')
        if topic == self._cohort_filename_topic:
            self.cohort_filename_lineedit.setText(str(message) if message is not None else '')
        if topic == self._export_details_topic:
            # Same conversion as the module (complexity_utils.to_bool).
            self.export_details_checkBox.setChecked(
                str(message).strip().lower() in ('true', '1', 'yes'))


    def _show_integer(self, message, spin_box, label):
        """ Show a saved integer in its spin box. An empty value means the
            default value of the module, which is the default of the spin box.
            A value the spin box can not show is reported, the spin box keeps
            its default value.
        """
        if message is None or str(message).strip() == '':
            return
        try:
            number = float(message)
        except (TypeError, ValueError):
            number = None
        if number is not None and number.is_integer() \
                and spin_box.minimum() <= number <= spin_box.maximum():
            spin_box.setValue(int(number))
        else:
            self._restore_errors.append(
                f'Statistical Complexity: the saved value "{message}" of {label} is not an integer '
                f'from {spin_box.minimum()} to {spin_box.maximum()}. {spin_box.value()} is shown instead.')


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
            self._pub_sub_manager.unsubscribe(self, self._embedding_dimension_topic)
            self._pub_sub_manager.unsubscribe(self, self._embedding_delay_topic)
            self._pub_sub_manager.unsubscribe(self, self._cohort_filename_topic)
            self._pub_sub_manager.unsubscribe(self, self._export_details_topic)
