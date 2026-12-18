"""
@ Valorisation Recherche HSCM, Societe en Commandite – 2023
See the file LICENCE for full license details.
"""

"""
    Settings viewer of the Resample plugin
"""

from qtpy import QtWidgets

from CEAMSModules.Resample.Ui_ResampleSettingsView import Ui_ResampleSettingsView
from commons.BaseSettingsView import BaseSettingsView

from CEAMSModules.Resample.Resample import METHOD_FFT, METHOD_LINEAR

# Values of the input method, in the order of the items of method_combobox ("FFT", "Linear interpolation")
_COMBOBOX_METHODS = (METHOD_FFT, METHOD_LINEAR)

class ResampleSettingsView( BaseSettingsView,  Ui_ResampleSettingsView, QtWidgets.QWidget):
    """
        ResampleSettingsView sets the target sample rate and the method of Resample.
    """
    def __init__(self, parent_node, pub_sub_manager, **kwargs):
        super().__init__(**kwargs)
        self._parent_node = parent_node
        self._pub_sub_manager = pub_sub_manager

        # init UI
        self.setupUi(self)
        self._sample_rate_topic = f'{self._parent_node.identifier}.sample_rate'
        self._pub_sub_manager.subscribe(self, self._sample_rate_topic)
        self._method_topic = f'{self._parent_node.identifier}.method'
        self._pub_sub_manager.subscribe(self, self._method_topic)

    def load_settings(self):
        self._pub_sub_manager.publish(self, self._sample_rate_topic, 'ping')
        self._pub_sub_manager.publish(self, self._method_topic, 'ping')

    def on_apply_settings(self):
        self._pub_sub_manager.publish(self, self._sample_rate_topic, self.target_sample_rate_lineedit.text())
        self._pub_sub_manager.publish(self, self._method_topic, _COMBOBOX_METHODS[self.method_combobox.currentIndex()])

    def on_topic_update(self, topic, message, sender):
        pass

    def on_topic_response(self, topic, message, sender):
        if topic == self._sample_rate_topic:
            self.target_sample_rate_lineedit.setText(str(message))
        if topic == self._method_topic:
            # Empty or missing (a process saved before the method existed): the FFT
            method = '' if message is None else str(message).strip().lower()
            index = _COMBOBOX_METHODS.index(method) if method in _COMBOBOX_METHODS else 0
            self.method_combobox.setCurrentIndex(index)

    def __del__(self):
        if self._pub_sub_manager is not None:
            self._pub_sub_manager.unsubscribe(self, self._sample_rate_topic)
            self._pub_sub_manager.unsubscribe(self, self._method_topic)