#! /usr/bin/env python3
"""
@ Valorisation Recherche HSCM, Societe en Commandite – 2026
See the file LICENCE for full license details.

    ManageChannelsStep
    The page of ApplyChannelMapping (the names not in the channel dictionary, the recordings without a modality and the
    corrupted channels), which follows the files and the dictionary of the page "Files" (its own field of the dictionary
    is hidden), with the header of the step on top and the choices of the flat and clipped channels added above its
    "About". The choices are the input
    parameters of ChannelChecks: the share above which a flat or clipped channel is excluded. An unticked choice gives
    the share 1, which no channel is above, so its channels only get warnings, as in SleepFM.

    ChannelChecks gets no exclusion marker: the channels that "Detect EEG Artifacts" excluded are in "Corrupted
    channels" with the other marked channels, and the user decides there. A ticked channel is exported, with a warning.

    The page of ApplyChannelMapping is a child of this page: the tool loads, checks and saves it as the other pages, so
    this page does not call it for them.
"""

import ast

from qtpy import QtWidgets

from CEAMSTools.ExportPSGForFoundationModels.ManageChannelsStep.Ui_ChannelChecksOptions import Ui_ChannelChecksOptions
from CEAMSTools.MapChannelsToModalities.FilesStep.FilesStep import DICTIONARY_FILE, FILES_VIEW
from commons.BaseStepView import BaseStepView

# The modules of the tool (ExportPSGForFoundationModels.json)
MAPPING_IDENTIFIER = "a531dbdf-ddff-4760-9ed2-dd5401500916"
CHECKS_IDENTIFIER = "9d83543c-b56d-41ad-b596-ca5a03aca99d"
# The settings of ChannelChecks set by the page: (setting, check box, spin box)
_CHOICES = (("flat_exclude_above", "flat_checkbox", "flat_spinbox"),
            ("clip_exclude_above", "clip_checkbox", "clip_spinbox"))
# The share of an unticked choice: a share is at most 1, so no channel is excluded
_NEVER = 1.0
# The settings of ChannelChecks that the tool always gives: no exclusion marker, the ticks of "Corrupted channels"
# decide
_FIXED = {"exclusion_markers": ""}


class ManageChannelsStep(BaseStepView, QtWidgets.QWidget):
    """
        ManageChannelsStep: the channels checked with the channel dictionary, the corrupted channels and the choices of
        the flat and clipped channels.
    """
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        layout = QtWidgets.QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        self._view = self.process_manager.get_node_by_id(MAPPING_IDENTIFIER).create_settings_view()
        layout.addWidget(self._view)
        # The dictionary is chosen in "Files"
        self._view.files_card.setVisible(False)
        self._view.dictionary_chosen_in("Files")

        # The options in the page of ApplyChannelMapping: the header of the step first (a module page has no title),
        # the card after its lists, the "About" after its own
        self._options = QtWidgets.QWidget(self)
        self._options.setVisible(False)
        self._ui = Ui_ChannelChecksOptions()
        self._ui.setupUi(self._options)
        page = self._view.verticalLayout
        page.insertWidget(0, self._ui.header_widget)
        page.insertWidget(page.indexOf(self._view.lists_widget) + 1, self._ui.checks_card)
        page.insertWidget(page.indexOf(self._view.about_mapping_layout) + 1, self._ui.about_checks_container)
        for _, check_box, spin_box in _CHOICES:
            box = getattr(self._ui, check_box)
            box.toggled.connect(getattr(self._ui, spin_box).setEnabled)
            getattr(self._ui, spin_box).setEnabled(box.isChecked())

        self._checks_topic = f"{CHECKS_IDENTIFIER}.parameters"
        self._pub_sub_manager.subscribe(self, self._checks_topic)
        self._saved = {}  # the parameters of ChannelChecks as saved, the other settings kept
        # The PSGReader page and the dictionary, already in the context (the step "Files" comes first) or given later
        self._follow(self._context_manager.get(FILES_VIEW))
        self._view.set_dictionary_file(self._context_manager.get(DICTIONARY_FILE) or "")

    def _follow(self, files_view):
        if files_view is not None and files_view is not self._view._files_view:
            self._view.follow_files(files_view)

    def parameters(self):
        """ The parameters of ChannelChecks: the saved ones, with the shares of the choices and no exclusion marker. """
        parameters = dict(self._saved)
        parameters.update(_FIXED)
        for setting, check_box, spin_box in _CHOICES:
            ticked = getattr(self._ui, check_box).isChecked()
            parameters[setting] = getattr(self._ui, spin_box).value() / 100 if ticked else _NEVER
        return parameters

    def load_settings(self):
        self._pub_sub_manager.publish(self, self._checks_topic, "ping")

    def on_validate_settings(self):
        return True

    def on_apply_settings(self):
        self._pub_sub_manager.publish(self, self._checks_topic, self.parameters())

    def on_topic_update(self, topic, message, sender):
        if topic == self._context_manager.topic and message == FILES_VIEW:
            self._follow(self._context_manager[FILES_VIEW])
        if topic == self._context_manager.topic and message == DICTIONARY_FILE:
            self._view.set_dictionary_file(self._context_manager[DICTIONARY_FILE] or "")

    def on_topic_response(self, topic, message, sender):
        if topic != self._checks_topic:
            return
        saved = message
        if isinstance(saved, str):
            try:
                saved = ast.literal_eval(saved) if saved.strip() else {}
            except (ValueError, SyntaxError):
                saved = {}
        self._saved = saved if isinstance(saved, dict) else {}
        for setting, check_box, spin_box in _CHOICES:
            share = self._saved.get(setting)
            try:
                share = float(share)
            except (TypeError, ValueError):
                continue
            ticked = share < _NEVER
            getattr(self._ui, check_box).setChecked(ticked)
            if ticked:
                getattr(self._ui, spin_box).setValue(round(share * 100))

    def __del__(self):
        if self._pub_sub_manager is not None:
            self._pub_sub_manager.unsubscribe(self, self._checks_topic)
