#! /usr/bin/env python3
"""
@ Valorisation Recherche HSCM, Societe en Commandite – 2026
See the file LICENCE for full license details.

    ChannelNamesStep
    The channel names of the cohort that are not in the channel dictionary, each with the modality suggested by
    channel_suggestions.py. The user confirms or changes it, or chooses "Not used". The names come from the page
    "Input Files" (the selected channels of each recording): no signal is read.

    The page gives the module ChannelDictionaryWriter its inputs recordings, dictionary_file and choices.
"""
import os

from qtpy import QtCore, QtWidgets

from CEAMSModules.ApplyChannelMapping.channel_dictionary import ChannelDictionary, DictionaryError
from CEAMSModules.ChannelDictionaryWriter.dictionary_writing import updated_names
from CEAMSTools.ChannelMapping.ChannelNamesStep.channel_suggestions import NOT_USED, Suggestions
from CEAMSTools.ChannelMapping.ChannelNamesStep.cohort_names import new_names, recordings_of, without_modality
from CEAMSTools.ChannelMapping.ChannelNamesStep.Ui_ChannelNamesStep import Ui_ChannelNamesStep
from commons.BaseStepView import BaseStepView
from widgets.WarningDialog import WarningDialog

# The module ChannelDictionaryWriter of the tool (ChannelMapping.json)
WRITER_IDENTIFIER = "c4bbf85f-c551-41e1-86d2-6da646084ad5"
# The PSGReader page of the step "Input Files" in the context of the tool
FILES_VIEW = "input_files_settings_view"
NOT_USED_TEXT = "Not used"
# The recordings listed in the tooltip of a name
_TOOLTIP_RECORDINGS = 15
_NAME, _RECORDINGS, _RATES, _MODALITY, _SUGGESTION = range(5)
_HEADERS = ("Name", "Recordings", "Sample rate (Hz)", "Modality", "Suggestion")


class _ModalityBox(QtWidgets.QComboBox):
    """ The modality of a name. The wheel scrolls the list of names, and changes the modality only once the box has
        the focus (a click), so the modalities are not changed by mistake. """
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setFocusPolicy(QtCore.Qt.StrongFocus)

    def wheelEvent(self, event):
        if self.hasFocus():
            super().wheelEvent(event)
        else:
            event.ignore()


class ChannelNamesStep(BaseStepView, Ui_ChannelNamesStep, QtWidgets.QWidget):
    """
        ChannelNamesStep: the modality of each channel name that is not in the channel dictionary.
    """
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        # init UI
        self.setupUi(self)
        self.names_tablewidget.setColumnCount(len(_HEADERS))
        self.names_tablewidget.setHorizontalHeaderLabels(_HEADERS)
        self.missing_tablewidget.setColumnCount(2)
        self.missing_tablewidget.setHorizontalHeaderLabels(("Recording", "Without"))
        self.missing_tablewidget.horizontalHeader().setSectionResizeMode(0, QtWidgets.QHeaderView.Stretch)

        self._topics = {name: f"{WRITER_IDENTIFIER}.{name}" for name in ("recordings", "dictionary_file", "choices")}
        for topic in self._topics.values():
            self._pub_sub_manager.subscribe(self, topic)

        self._files_view = None
        self._recordings = {}     # {path: {"montage", "channels"}}
        self._rates = {}          # {name: set of sample rates}
        self._dictionary = None   # ChannelDictionary, None when it cannot be used (self._error)
        self._dictionary_path = None
        self._error = None
        self._suggestions = None  # Suggestions of the dictionary
        self._names = []          # NewName, as listed
        self._suggested = {}      # {name: Suggestion}
        self._choices = {}        # {name: modality or ""}, the modality of each name of the list
        self._saved = {}          # the choices of the workspace, for the names chosen before
        self._shown_key = None    # the names and the modalities of the list, to rebuild it only when they change

        self.dictionary_file_button.clicked.connect(self._choose_dictionary)
        self.dictionary_file_lineedit.editingFinished.connect(self._on_dictionary_changed)
        self.suggestions_pushbutton.clicked.connect(self._use_suggestions)

    # ------------------------------------------------------------ the names
    def showEvent(self, event):
        super().showEvent(event)
        if not event.spontaneous():
            # After the timer: the page is drawn first
            QtCore.QTimer.singleShot(0, self._refresh_shown)

    def _refresh_shown(self):
        if self.isVisible():
            self.refresh()

    def refresh(self):
        """ Read the recordings of the page "Input Files" again, and list their names. """
        self._files_view = self._context_manager.get(FILES_VIEW, self._files_view)
        if self._files_view is not None:
            paths = self._files_view.get_files_list(self._files_view.files_model)
            self._recordings, self._rates = recordings_of(paths, self._files_view.channels_table_model.get_data())
        self._load_dictionary()
        self._list_names()

    def _load_dictionary(self):
        path = self.dictionary_file_lineedit.text().strip()
        if self._dictionary is not None and self._dictionary_path == path:
            return
        self._dictionary_path = path
        try:
            self._dictionary, self._error = ChannelDictionary.load(path), None
            self._suggestions = Suggestions(self._dictionary)
        except DictionaryError as error:
            self._dictionary, self._suggestions = None, None
            self._error = f"{error} Choose another file, or leave the field empty for the dictionary of SleepFM."
        self._suggested = {}

    def _list_names(self):
        if self._dictionary is None:
            self._names = []
        else:
            self._names = new_names(self._recordings, self._dictionary, self._rates)
        for new in self._names:
            if new.name not in self._suggested:
                self._suggested[new.name] = self._suggestions.suggest(new.name)
            if new.name not in self._choices:
                saved = self._saved.get(new.name)
                usable = saved is not None and (saved == NOT_USED or saved in self._dictionary.modalities)
                self._choices[new.name] = saved if usable else self._suggested[new.name].modality
        key = (tuple((new.name, len(new.recordings), tuple(new.rates)) for new in self._names),
               tuple(self._dictionary.modalities) if self._dictionary is not None else ())
        if key != self._shown_key:
            self._shown_key = key
            self._fill_names()
        self._show_choices()

    def _fill_names(self):
        table = self.names_tablewidget
        table.setUpdatesEnabled(False)
        table.clearContents()
        table.setRowCount(len(self._names))
        modalities = list(self._dictionary.modalities) if self._dictionary is not None else []
        for row, new in enumerate(self._names):
            tooltip = _paths_tooltip(new.recordings)
            suggestion = self._suggested[new.name]
            for column, text in ((_NAME, new.name), (_RECORDINGS, f"{len(new.recordings):,}"),
                                 (_RATES, ", ".join(new.rates)), (_SUGGESTION, suggestion.reason)):
                item = QtWidgets.QTableWidgetItem(text)
                item.setToolTip(tooltip if column != _SUGGESTION else
                                f"{suggestion.reason}, so {suggestion.modality or NOT_USED_TEXT}")
                table.setItem(row, column, item)
            box = _ModalityBox(table)
            box.addItems(modalities + [NOT_USED_TEXT])
            box.setCurrentText(self._choices[new.name] or NOT_USED_TEXT)
            box.currentTextChanged.connect(lambda text, name=new.name: self._on_choice(name, text))
            table.setCellWidget(row, _MODALITY, box)
        # Once, after the last row: a column sized to its texts at each row is slow with many names
        for column in (_NAME, _RECORDINGS, _RATES, _MODALITY):
            table.resizeColumnToContents(column)
        table.setUpdatesEnabled(True)

    def _on_choice(self, name, text):
        self._choices[name] = NOT_USED if text == NOT_USED_TEXT else text
        self._show_choices()

    def _use_suggestions(self):
        for row, new in enumerate(self._names):
            box = self.names_tablewidget.cellWidget(row, _MODALITY)
            box.setCurrentText(self._suggested[new.name].modality or NOT_USED_TEXT)

    def _current_choices(self):
        """ {name: modality or ""} for the names of the list. """
        return {new.name: self._choices[new.name] for new in self._names}

    def _show_choices(self):
        """ The titles, the recordings without a modality and the callout, with the modalities chosen. """
        choices = self._current_choices()
        self.names_title_label.setText(f"New channel names ({len(self._names):,})")
        missing = {}
        if self._dictionary is not None:
            names, _ = updated_names(self._dictionary, choices)
            missing = without_modality(self._recordings, ChannelDictionary(names))
        self.missing_title_label.setText(f"Recordings without a modality ({len(missing):,})")
        table = self.missing_tablewidget
        table.setUpdatesEnabled(False)
        table.setRowCount(len(missing))
        for row, (path, modalities) in enumerate(missing.items()):
            for column, text in enumerate((os.path.basename(path), ", ".join(modalities))):
                item = QtWidgets.QTableWidgetItem(text)
                item.setToolTip(path)
                table.setItem(row, column, item)
        table.resizeColumnToContents(1)
        table.setUpdatesEnabled(True)
        self._show_summary(choices)

    def _show_summary(self, choices):
        """ The callout under the dictionary: the names of the cohort, or why the dictionary cannot be used. """
        if self._error is not None:
            title, text, variant = "Channel dictionary", self._error, "warning"
        elif not self._recordings:
            title, text, variant = "No recording yet", "Add the PSG files in \"Input Files\".", "info"
        else:
            count = len(self._recordings)
            names = len({name for recording in self._recordings.values() for name in recording["channels"]})
            title = f"{count:,} recording{'s' if count > 1 else ''}"
            variant = "info"
            if not self._names:
                text = f"All the {names:,} channel names are in the channel dictionary."
            else:
                added = sum(1 for modality in choices.values() if modality)
                text = (f"{len(self._names):,} of the {names:,} channel names are not in the channel dictionary. "
                        f"{added:,} of them will be added.")
        self.summary_label.setText(f"<b>{title}</b><br/>{text}")
        if self.summary_frame.property("variant") != variant:
            self.summary_frame.setProperty("variant", variant)
            # The style sheet colors the callout from its variant: read again when it changes
            self.summary_frame.style().unpolish(self.summary_frame)
            self.summary_frame.style().polish(self.summary_frame)

    # ------------------------------------------------------------ the dictionary
    def _choose_dictionary(self):
        folder = os.path.dirname(self.dictionary_file_lineedit.text().strip())
        filename, _ = QtWidgets.QFileDialog.getOpenFileName(self, "Choose the channel dictionary",
                                                            folder if os.path.isdir(folder) else "", "JSON (*.json)")
        if filename:
            self.dictionary_file_lineedit.setText(filename)
            self._on_dictionary_changed()

    def _on_dictionary_changed(self):
        self._load_dictionary()
        self._list_names()

    # ------------------------------------------------------------ the step
    def load_settings(self):
        for name in ("dictionary_file", "choices"):
            self._pub_sub_manager.publish(self, self._topics[name], 'ping')

    def on_topic_update(self, topic, message, sender):
        # The files of "Input Files" changed: listed again now when the page is shown, otherwise when it is shown
        if topic == self._context_manager.topic and message == FILES_VIEW:
            self._files_view = self._context_manager[FILES_VIEW]
            if self.isVisible():
                self.refresh()

    def on_topic_response(self, topic, message, sender):
        if topic == self._topics["dictionary_file"]:
            self.dictionary_file_lineedit.setText("" if not isinstance(message, str) else message)
            self._dictionary = None
        if topic == self._topics["choices"]:
            self._saved = message if isinstance(message, dict) else {}
            self._choices = {}

    def on_validate_settings(self):
        self.refresh()
        if self._error is not None:
            WarningDialog(f"\"Channel dictionary\" cannot be used. {self._error}")
            return False
        if not self._recordings:
            WarningDialog("Add the PSG files in \"Input Files\".")
            return False
        return True

    def on_apply_settings(self):
        """ Called at "Run" and "Save workspace": the recordings and the names are read again, the page may not have
            been shown. """
        self.refresh()
        self._pub_sub_manager.publish(self, self._topics["recordings"], self._recordings)
        self._pub_sub_manager.publish(self, self._topics["dictionary_file"],
                                      self.dictionary_file_lineedit.text().strip())
        # A dictionary that cannot be used lists no name: the choices saved are kept
        choices = self._current_choices() if self._dictionary is not None else self._saved
        self._pub_sub_manager.publish(self, self._topics["choices"], choices)

    def __del__(self):
        if self._pub_sub_manager is not None:
            for topic in self._topics.values():
                self._pub_sub_manager.unsubscribe(self, topic)


def _paths_tooltip(paths):
    names = [os.path.basename(path) for path in paths[:_TOOLTIP_RECORDINGS]]
    more = len(paths) - len(names)
    return "\n".join(names + ([f"and {more} more"] if more else []))
