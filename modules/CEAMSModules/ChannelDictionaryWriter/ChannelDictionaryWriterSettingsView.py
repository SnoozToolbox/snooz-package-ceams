"""
@ Valorisation Recherche HSCM, Societe en Commandite – 2026
See the file LICENCE for full license details.

    Settings viewer of the ChannelDictionaryWriter plugin: the output folder. In the tool Map Channels to Modalities,
    it is the bottom of the step "Files". The other inputs (recordings, dictionary_file, choices) are given by the page
    "Channel Names" of the tool.
"""
import os

from qtpy import QtWidgets

from CEAMSModules.ChannelDictionaryWriter.Ui_ChannelDictionaryWriterSettingsView import \
    Ui_ChannelDictionaryWriterSettingsView
from commons.BaseSettingsView import BaseSettingsView
from widgets.WarningDialog import WarningDialog


class ChannelDictionaryWriterSettingsView(BaseSettingsView, Ui_ChannelDictionaryWriterSettingsView, QtWidgets.QWidget):
    """
        ChannelDictionaryWriterSettingsView sets the output folder of ChannelDictionaryWriter.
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

    # Called when the user delete an instance of the plugin
    def __del__(self):
        if self._pub_sub_manager is not None:
            self._pub_sub_manager.unsubscribe(self, self._output_folder_topic)
