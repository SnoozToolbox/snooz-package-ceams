"""
@ Valorisation Recherche HSCM, Societe en Commandite – 2026
See the file LICENCE for full license details.

    Settings viewer of the ChannelChecks plugin
"""

from qtpy import QtWidgets

from CEAMSModules.ChannelChecks.Ui_ChannelChecksSettingsView import Ui_ChannelChecksSettingsView
from CEAMSModules.ChannelChecks.channel_checks import DEFAULTS, ParameterError, read_parameters
from commons.BaseSettingsView import BaseSettingsView

# The settings and their fields: (key, field, shown in % (the setting is a share))
_FIELDS = (
    ("flat_window_s", "flat_window_spinbox", False),
    ("flat_relative_sd", "flat_relative_spinbox", True),
    ("flat_warn_above", "flat_warn_spinbox", True),
    ("flat_exclude_above", "flat_exclude_spinbox", True),
    ("clip_warn_above", "clip_warn_spinbox", True),
    ("clip_exclude_above", "clip_exclude_spinbox", True),
    ("nan_gap_limit_s", "nan_limit_spinbox", False),
    ("gap_fill_limit_s", "gap_limit_spinbox", False),
)
# The settings of text fields: (key, field)
_TEXT_FIELDS = (
    ("exclusion_markers", "exclusion_markers_lineedit"),
    ("analysed_groups", "analysed_groups_lineedit"),
)


class ChannelChecksSettingsView(BaseSettingsView, Ui_ChannelChecksSettingsView, QtWidgets.QWidget):
    """
        ChannelChecksSettingsView sets the thresholds of the checks of the channels (the input parameters).
    """
    def __init__(self, parent_node, pub_sub_manager, **kwargs):
        super().__init__(**kwargs)
        self._parent_node = parent_node
        self._pub_sub_manager = pub_sub_manager

        # init UI
        self.setupUi(self)
        self._show_parameters(DEFAULTS)

        # Subscribe to the proper topics to send/get data from the node
        self._parameters_topic = f'{self._parent_node.identifier}.parameters'
        self._pub_sub_manager.subscribe(self, self._parameters_topic)

    def load_settings(self):
        """ Called when the settingsView is opened by the user
        Ask for the settings to the publisher to display on the SettingsView
        """
        self._pub_sub_manager.publish(self, self._parameters_topic, 'ping')

    def on_apply_settings(self):
        """ Called when the user clicks on "Run" or "Save workspace"
        """
        self._pub_sub_manager.publish(self, self._parameters_topic, str(self.parameters()))

    def parameters(self):
        """ The settings of the fields, as the input parameters of the module. """
        values = {}
        for key, field, percent in _FIELDS:
            value = getattr(self, field).value()
            values[key] = round(value / 100, 6) if percent else value
        for key, field in _TEXT_FIELDS:
            values[key] = getattr(self, field).text().strip()
        return values

    def _show_parameters(self, values):
        for key, field, percent in _FIELDS:
            getattr(self, field).setValue(values[key] * 100 if percent else values[key])
        for key, field in _TEXT_FIELDS:
            getattr(self, field).setText(values[key])

    def on_topic_update(self, topic, message, sender):
        """ Only used in a custom step of a tool, you can ignore it.
        """
        pass

    def on_topic_response(self, topic, message, sender):
        """ Called by the publisher to init settings in the SettingsView
        """
        if topic == self._parameters_topic:
            try:
                values = read_parameters(message)
            except ParameterError:
                values = DEFAULTS  # Settings that cannot be used: the defaults are shown
            self._show_parameters(values)

    def __del__(self):
        if self._pub_sub_manager is not None:
            self._pub_sub_manager.unsubscribe(self, self._parameters_topic)
