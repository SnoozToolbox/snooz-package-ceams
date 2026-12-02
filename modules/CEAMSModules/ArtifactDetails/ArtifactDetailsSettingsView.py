"""Output settings shared by Artifact Details and DetectArtifacts."""

from qtpy import QtWidgets

from commons.BaseSettingsView import BaseSettingsView
from widgets.WarningDialog import WarningDialog
from .Ui_ArtifactDetailsSettingsView import Ui_ArtifactDetailsSettingsView


class ArtifactDetailsSettingsView(BaseSettingsView, Ui_ArtifactDetailsSettingsView, QtWidgets.QWidget):
    def __init__(self, parent_node, pub_sub_manager, **kwargs):
        super().__init__(**kwargs)
        self._parent_node = parent_node
        self._pub_sub_manager = pub_sub_manager
        self.setupUi(self)
        self.title_label.hide()
        self._cohort_topic = f'{parent_node.identifier}.cohort_filename'
        self._export_topic = f'{parent_node.identifier}.export_artifacts'
        for topic in (self._cohort_topic, self._export_topic):
            self._pub_sub_manager.subscribe(self, topic)
        self.checkBox_cohort_file.toggled.connect(self.enable_cohort_slot)
        self.pushButton_cohort.clicked.connect(self.browse_cohort_slot)
        self.enable_cohort_slot()

    def load_settings(self):
        self._pub_sub_manager.publish(self, self._cohort_topic, 'ping')
        self._pub_sub_manager.publish(self, self._export_topic, 'ping')

    def on_topic_response(self, topic, message, sender):
        if topic == self._cohort_topic:
            self.cohort_lineedit.setText(message)
            self.checkBox_cohort_file.setChecked(bool(message))
        elif topic == self._export_topic:
            self.checkBox_artifact_file.setChecked(message is True or message == 'True')

    def on_topic_update(self, topic, message, sender):
        pass

    def on_apply_settings(self):
        filename = self.cohort_lineedit.text().strip() if self.checkBox_cohort_file.isChecked() else ''
        if filename and not filename.lower().endswith('.tsv'):
            filename += '.tsv'
        self.cohort_lineedit.setText(filename)
        self._pub_sub_manager.publish(self, self._cohort_topic, filename)
        self._pub_sub_manager.publish(self, self._export_topic, str(self.checkBox_artifact_file.isChecked()))

    def on_validate_settings(self):
        if self.checkBox_cohort_file.isChecked() and not self.cohort_lineedit.text().strip():
            WarningDialog("Choose the cohort TSV file in 'Output Files'.")
            return False
        return True

    def enable_cohort_slot(self):
        enabled = self.checkBox_cohort_file.isChecked()
        self.cohort_lineedit.setEnabled(enabled)
        self.pushButton_cohort.setEnabled(enabled)

    def browse_cohort_slot(self):
        filename, _ = QtWidgets.QFileDialog.getSaveFileName(
            self, 'Save as TSV file', '', 'TSV (*.tsv)',
            options=QtWidgets.QFileDialog.DontConfirmOverwrite,
        )
        if filename:
            if not filename.lower().endswith('.tsv'):
                filename += '.tsv'
            self.cohort_lineedit.setText(filename)
