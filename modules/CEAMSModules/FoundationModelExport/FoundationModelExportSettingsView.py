"""
@ Valorisation Recherche HSCM, Societe en Commandite – 2026
See the file LICENCE for full license details.

    Settings viewer of the FoundationModelExport plugin: the output folder, and the files written for the target
    model of the process. In the export tool, it is the bottom of the step "Files", and the tool chooses the model.
    The other inputs come from the modules before it in the process.
"""
import html
import os

from qtpy import QtWidgets

from CEAMSModules.FoundationModelExport.Ui_FoundationModelExportSettingsView import Ui_FoundationModelExportSettingsView
from CEAMSModules.FoundationModelExport.fm_core.targets import PROFILES
from commons.BaseSettingsView import BaseSettingsView
from widgets.WarningDialog import WarningDialog


class FoundationModelExportSettingsView(BaseSettingsView, Ui_FoundationModelExportSettingsView, QtWidgets.QWidget):
    """
        FoundationModelExportSettingsView sets the output folder of FoundationModelExport.
    """
    def __init__(self, parent_node, pub_sub_manager, **kwargs):
        super().__init__(**kwargs)
        self._parent_node = parent_node
        self._pub_sub_manager = pub_sub_manager

        # init UI
        self.setupUi(self)
        self.output_folder_button.clicked.connect(self._choose_folder)

        # Subscribe to the proper topics to send/get data from the node
        self._output_folder_topic = f'{self._parent_node.identifier}.output_folder'
        self._pub_sub_manager.subscribe(self, self._output_folder_topic)
        self._target_model_topic = f'{self._parent_node.identifier}.target_model'
        self._pub_sub_manager.subscribe(self, self._target_model_topic)

    def show_model(self, name):
        """ The output files written for the model (a key of the profiles), the general texts for an unknown one. """
        profile = PROFILES.get(name) if isinstance(name, str) else None
        if profile is None:
            return
        minutes = profile.window / profile.target_fs / 60
        texts = (
            (f"<study ID>{profile.file_extension}",
             f"The file of a recording for {profile.label}, named as the PSG file with \"_\" for the dots and the "
             "spaces. A second PSG file with the same name gets \"_2\"."),
            (profile.groups_filename,
             f"The channel names of the exported files by modality. Give it to {profile.label} with the files."),
            ("export_log.tsv",
             f"One row per recording, with its status, its number of windows of {minutes:g} minutes, the channels of "
             "each modality and the problems found."),
        )
        for label, (filename, text) in zip((self.output_files_1_label, self.output_files_2_label,
                                            self.output_files_3_label), texts):
            label.setText(f"<b>{html.escape(filename)}</b><br/>{text}")

    def _choose_folder(self):
        folder = self.output_folder_lineedit.text().strip()
        folder = QtWidgets.QFileDialog.getExistingDirectory(self, "Choose the output folder",
                                                            folder if os.path.isdir(folder) else "")
        if folder:
            self.output_folder_lineedit.setText(folder)

    def load_settings(self):
        """ Called when the settingsView is opened by the user
        Ask for the settings to the publisher to display on the SettingsView
        """
        self._pub_sub_manager.publish(self, self._output_folder_topic, 'ping')
        self._pub_sub_manager.publish(self, self._target_model_topic, 'ping')

    def on_validate_settings(self):
        """ The output folder must exist. """
        folder = self.output_folder_lineedit.text().strip()
        if not folder:
            WarningDialog("Choose the \"Output folder\".")
            return False
        if not os.path.isdir(folder):
            WarningDialog(f"The \"Output folder\" {folder} was not found. Choose an existing folder, or check that its "
                          "drive is connected.")
            return False
        return True

    def on_apply_settings(self):
        """ Called when the user clicks on "Run" or "Save workspace"
        """
        self._pub_sub_manager.publish(self, self._output_folder_topic, self.output_folder_lineedit.text().strip())

    def on_topic_update(self, topic, message, sender):
        """ Only used in a custom step of a tool, you can ignore it.
        """
        pass

    def on_topic_response(self, topic, message, sender):
        """ Called by the publisher to init settings in the SettingsView
        """
        if topic == self._output_folder_topic:
            self.output_folder_lineedit.setText(message if isinstance(message, str) else "")
        elif topic == self._target_model_topic:
            self.show_model(message)

    # Called when the user delete an instance of the plugin
    def __del__(self):
        if self._pub_sub_manager is not None:
            self._pub_sub_manager.unsubscribe(self, self._output_folder_topic)
            self._pub_sub_manager.unsubscribe(self, self._target_model_topic)
