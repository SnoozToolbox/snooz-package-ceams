"""
@ Valorisation Recherche HSCM, Societe en Commandite – 2025
See the file LICENCE for full license details.

    Settings viewer of the StatisticalComplexity plugin
"""

from qtpy import QtWidgets

from CEAMSModules.StatisticalComplexity.Ui_StatisticalComplexitySettingsView import Ui_StatisticalComplexitySettingsView
from commons.BaseSettingsView import BaseSettingsView

class StatisticalComplexitySettingsView(BaseSettingsView, Ui_StatisticalComplexitySettingsView, QtWidgets.QWidget):
    """
        StatisticalComplexityView set the StatisticalComplexity settings
    """
    def __init__(self, parent_node, pub_sub_manager, **kwargs):
        super().__init__(**kwargs)
        self._parent_node = parent_node
        self._pub_sub_manager = pub_sub_manager

        # init UI
        self.setupUi(self)
        # Hints for the parameters typed in the process editor (empty means
        # the default value of the module).
        self.embedding_dimension_lineedit.setPlaceholderText('D, from 3 to 7 (default 5)')
        self.embedding_delay_lineedit.setPlaceholderText('tau in samples, >= 1 (default 1)')
        self.export_details_lineedit.setPlaceholderText('True | False')

        # Subscribe to the proper topics to send/get data from the node
        self._recording_path_topic = f'{self._parent_node.identifier}.recording_path'
        self._pub_sub_manager.subscribe(self, self._recording_path_topic)
        self._subject_info_topic = f'{self._parent_node.identifier}.subject_info'
        self._pub_sub_manager.subscribe(self, self._subject_info_topic)
        self._epochs_topic = f'{self._parent_node.identifier}.epochs'
        self._pub_sub_manager.subscribe(self, self._epochs_topic)
        self._events_topic = f'{self._parent_node.identifier}.events'
        self._pub_sub_manager.subscribe(self, self._events_topic)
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
        self._pub_sub_manager.publish(self, self._recording_path_topic, 'ping')
        self._pub_sub_manager.publish(self, self._subject_info_topic, 'ping')
        self._pub_sub_manager.publish(self, self._epochs_topic, 'ping')
        self._pub_sub_manager.publish(self, self._events_topic, 'ping')
        self._pub_sub_manager.publish(self, self._embedding_dimension_topic, 'ping')
        self._pub_sub_manager.publish(self, self._embedding_delay_topic, 'ping')
        self._pub_sub_manager.publish(self, self._cohort_filename_topic, 'ping')
        self._pub_sub_manager.publish(self, self._export_details_topic, 'ping')
        


    def on_apply_settings(self):
        """ Called when the user clicks on "Run" or "Save workspace"
        """
        # Send the settings to the publisher for inputs to StatisticalComplexity
        self._pub_sub_manager.publish(self, self._recording_path_topic, str(self.recording_path_lineedit.text()))
        self._pub_sub_manager.publish(self, self._subject_info_topic, str(self.subject_info_lineedit.text()))
        self._pub_sub_manager.publish(self, self._epochs_topic, str(self.epochs_lineedit.text()))
        self._pub_sub_manager.publish(self, self._events_topic, str(self.events_lineedit.text()))
        self._pub_sub_manager.publish(self, self._embedding_dimension_topic, str(self.embedding_dimension_lineedit.text()))
        self._pub_sub_manager.publish(self, self._embedding_delay_topic, str(self.embedding_delay_lineedit.text()))
        self._pub_sub_manager.publish(self, self._cohort_filename_topic, str(self.cohort_filename_lineedit.text()))
        self._pub_sub_manager.publish(self, self._export_details_topic, str(self.export_details_lineedit.text()))
        


    def on_topic_update(self, topic, message, sender):
        """ Only used in a custom step of a tool, you can ignore it.
        """
        pass


    def on_topic_response(self, topic, message, sender):
        """ Called by the publisher to init settings in the SettingsView 
        """
        if topic == self._recording_path_topic:
            self.recording_path_lineedit.setText(message)
        if topic == self._subject_info_topic:
            self.subject_info_lineedit.setText(message)
        if topic == self._epochs_topic:
            self.epochs_lineedit.setText(message)
        if topic == self._events_topic:
            self.events_lineedit.setText(message)
        if topic == self._embedding_dimension_topic:
            self.embedding_dimension_lineedit.setText(message)
        if topic == self._embedding_delay_topic:
            self.embedding_delay_lineedit.setText(message)
        if topic == self._cohort_filename_topic:
            self.cohort_filename_lineedit.setText(message)
        if topic == self._export_details_topic:
            self.export_details_lineedit.setText(message)
        


   # Called when the user delete an instance of the plugin
    def __del__(self):
        if self._pub_sub_manager is not None:
            self._pub_sub_manager.unsubscribe(self, self._recording_path_topic)
            self._pub_sub_manager.unsubscribe(self, self._subject_info_topic)
            self._pub_sub_manager.unsubscribe(self, self._epochs_topic)
            self._pub_sub_manager.unsubscribe(self, self._events_topic)
            self._pub_sub_manager.unsubscribe(self, self._embedding_dimension_topic)
            self._pub_sub_manager.unsubscribe(self, self._embedding_delay_topic)
            self._pub_sub_manager.unsubscribe(self, self._cohort_filename_topic)
            self._pub_sub_manager.unsubscribe(self, self._export_details_topic)
            