#! /usr/bin/env python3
"""
@ Valorisation Recherche HSCM, Societe en Commandite – 2026
See the file LICENCE for full license details.

    ChannelNamesStep
    The channel names of the cohort that are not in the channel dictionary, each with the modality suggested by
    channel_suggestions.py. The user confirms or changes it, or chooses "Not used". "Show" lists the names of one
    modality only. The names come from the page "Files" (the selected channels of each recording, and the channel
    dictionary): no signal is read.

    The recordings without a channel for a modality are listed, their channels "Not used" in their tooltip. For each
    missing modality, a list gives the channels "Not used" of these recordings: the one chosen gets this modality in
    the list of the names.

    The page gives the module ChannelDictionaryWriter its inputs recordings and choices ("Files" gives dictionary_file).
"""
import os

from qtpy import QtCore, QtWidgets

from CEAMSModules.ApplyChannelMapping.channel_dictionary import ChannelDictionary, DictionaryError
from CEAMSModules.ApplyChannelMapping.list_cards import show_to_fix, title_changed
from CEAMSModules.ChannelDictionaryWriter.dictionary_writing import updated_names
from CEAMSTools.MapChannelsToModalities.ChannelNamesStep.channel_suggestions import (NOT_USED, Suggestions,
                                                                                       not_a_signal)
from CEAMSTools.MapChannelsToModalities.ChannelNamesStep.cohort_names import (candidates, new_names, recordings_of,
                                                                                without_modality)
from CEAMSTools.MapChannelsToModalities.ChannelNamesStep.Ui_ChannelNamesStep import Ui_ChannelNamesStep
from CEAMSTools.MapChannelsToModalities.FilesStep.FilesStep import DICTIONARY_FILE, FILES_VIEW
from commons.BaseStepView import BaseStepView
from widgets.WarningDialog import WarningDialog

# The module ChannelDictionaryWriter of the tool (MapChannelsToModalities.json)
WRITER_IDENTIFIER = "c4bbf85f-c551-41e1-86d2-6da646084ad5"
NOT_USED_TEXT = "Not used"
# The recordings listed in the tooltip of a name
_TOOLTIP_RECORDINGS = 15
# The modality and its reason first: on a narrow page, only the counts are behind the scroll bar
_NAME, _MODALITY, _SUGGESTION, _RECORDINGS, _RATES = range(5)
_HEADERS = ("Name", "Modality", "Suggestion", "Recordings", "Sample rate (Hz)")
_MISSING_HEADERS = ("Recording", "Without")
ALL_TEXT = "All"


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
        self.missing_tablewidget.setColumnCount(len(_MISSING_HEADERS))
        self.missing_tablewidget.setHorizontalHeaderLabels(_MISSING_HEADERS)
        # The names of the recordings shortened in their middle, on one line, "Without" always seen
        self.missing_tablewidget.horizontalHeader().setSectionResizeMode(0, QtWidgets.QHeaderView.Stretch)
        self.missing_tablewidget.horizontalHeader().setStretchLastSection(False)
        self.missing_tablewidget.setWordWrap(False)
        self.missing_tablewidget.setTextElideMode(QtCore.Qt.ElideMiddle)

        self._topics = {name: f"{WRITER_IDENTIFIER}.{name}" for name in ("recordings", "choices")}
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
        self._rows = {}           # {name: its row in the list}
        self._filter_values = []  # the modality shown by each item of "Show", None for all
        self._choice_widgets = []  # the rows of the missing modalities
        self._missing_key = None   # the missing modalities and their channels, their rows rebuilt when they change

        self.suggestions_pushbutton.clicked.connect(self._use_suggestions)
        self.filter_combobox.currentIndexChanged.connect(self._apply_filter)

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
        """ Read the recordings and the dictionary of the page "Files" again, and list their names. """
        self._files_view = self._context_manager.get(FILES_VIEW, self._files_view)
        if self._files_view is not None:
            paths = self._files_view.get_files_list(self._files_view.files_model)
            self._recordings, self._rates = recordings_of(paths, self._files_view.channels_table_model.get_data())
        self._load_dictionary()
        self._list_names()

    def _load_dictionary(self):
        path = self._context_manager.get(DICTIONARY_FILE) or ""
        if self._dictionary is not None and self._dictionary_path == path:
            return
        self._dictionary_path = path
        try:
            self._dictionary, self._error = ChannelDictionary.load(path), None
            self._suggestions = Suggestions(self._dictionary)
        except DictionaryError as error:
            self._dictionary, self._suggestions = None, None
            self._error = (f"{error} Choose another file in \"Files\", or leave the field empty for the dictionary of "
                           "SleepFM.")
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
        self._fill_filter(modalities)
        self._rows = {new.name: row for row, new in enumerate(self._names)}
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
        for column in (_NAME, _MODALITY, _SUGGESTION, _RECORDINGS):
            table.resizeColumnToContents(column)
        self._apply_filter()
        table.setUpdatesEnabled(True)

    # ------------------------------------------------------------ "Show"
    def _fill_filter(self, modalities):
        """ The items of "Show": all the names, the names of each modality, the names "Not used". The modality shown
            is kept when it is still in the dictionary. """
        values = [None] + modalities + [NOT_USED]
        if values == self._filter_values:
            return
        shown = self._shown_filter()
        self.filter_combobox.blockSignals(True)
        self.filter_combobox.clear()
        self.filter_combobox.addItems([ALL_TEXT] + modalities + [NOT_USED_TEXT])
        self._filter_values = values
        self.filter_combobox.setCurrentIndex(values.index(shown) if shown in values else 0)
        self.filter_combobox.blockSignals(False)

    def _shown_filter(self):
        """ The modality shown, None for all the names. """
        index = self.filter_combobox.currentIndex()
        return self._filter_values[index] if 0 <= index < len(self._filter_values) else None

    def _apply_filter(self, *_):
        """ Only the names of the modality shown. A name whose modality is changed stays until "Show" is changed. """
        shown = self._shown_filter()
        for row, new in enumerate(self._names):
            self.names_tablewidget.setRowHidden(row, shown is not None and self._choices[new.name] != shown)

    def _count_filter(self, choices):
        """ The number of names of each modality, in the items of "Show". """
        counts = {}
        for modality in choices.values():
            counts[modality] = counts.get(modality, 0) + 1
        for index, value in enumerate(self._filter_values):
            if value is not None:
                text = NOT_USED_TEXT if value == NOT_USED else value
                self.filter_combobox.setItemText(index, f"{text} ({counts.get(value, 0):,})")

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
        self.names_title_label.setText(f"Names not in the dictionary ({len(self._names):,})")
        title_changed(self.names_title_label)
        added = sum(1 for modality in choices.values() if modality)
        self.names_count_label.setText(f"{added:,} to add to the dictionary, {len(self._names) - added:,} not read "
                                       "by the model" if self._names else "")
        self._count_filter(choices)
        missing = {}
        if self._dictionary is not None:
            names, _ = updated_names(self._dictionary, choices)
            missing = without_modality(self._recordings, ChannelDictionary(names))
        self.missing_title_label.setText(f"Recordings without a modality ({len(missing):,})")
        title_changed(self.missing_title_label)
        show_to_fix(self.missing_help_frame, self.missing_help_label, bool(missing))
        not_used = {name for name, modality in choices.items() if modality == NOT_USED}
        table = self.missing_tablewidget
        table.setUpdatesEnabled(False)
        table.setRowCount(len(missing))
        for row, (path, modalities) in enumerate(missing.items()):
            channels = [name for name in dict.fromkeys(self._recordings[path]["channels"]) if name in not_used]
            tooltip = (f"{path}\nChannels \"Not used\"\n{', '.join(channels)}" if channels else
                       f"{path}\nNo channel \"Not used\"")
            for column, text in enumerate((os.path.basename(path), ", ".join(modalities))):
                item = QtWidgets.QTableWidgetItem(text)
                item.setToolTip(tooltip)
                table.setItem(row, column, item)
        table.resizeColumnToContents(1)
        table.setUpdatesEnabled(True)
        self._show_missing_choices(missing, not_used)
        self._show_summary(choices)

    def _show_missing_choices(self, missing, not_used):
        """ For each missing modality, the number of recordings without it, then the list of their channels "Not used"
            to choose from. """
        found = candidates(missing, self._recordings, not_used, self._rates,
                           last={name for name in not_used if not_a_signal(name)})
        modalities = list(self._dictionary.modalities) if self._dictionary is not None else []
        rows = [(modality,) + found[modality] for modality in modalities if modality in found]
        key = tuple((modality, total, tuple(listed)) for modality, total, listed in rows)
        if key == self._missing_key:
            return
        self._missing_key = key
        layout = self.missing_choices_layout
        while layout.count():
            layout.takeAt(0)
        for widget in self._choice_widgets:
            widget.hide()
            # Later: the list chosen may be the one that called
            widget.deleteLater()
        self._choice_widgets = []
        for modality, total, listed in rows:
            if self._choice_widgets:
                # A little apart from the list of the modality before
                layout.addSpacing(6)
            label = QtWidgets.QLabel(f"{total:,} recording{'s' if total != 1 else ''} without <b>{modality}</b>",
                                     self.missing_card)
            label.setWordWrap(True)
            box = _ModalityBox(self.missing_card)
            box.setProperty("modality", modality)
            # Narrower than its longest item: the card can be narrow, the items are shown whole in the list
            box.setSizeAdjustPolicy(QtWidgets.QComboBox.AdjustToMinimumContentsLengthWithIcon)
            box.setMinimumContentsLength(12)
            box.setSizePolicy(QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Fixed)
            for candidate in listed:
                rates = f"{', '.join(candidate.rates)} Hz, " if candidate.rates else ""
                box.addItem(f"{candidate.name} ({rates}{candidate.recordings:,} of {total:,})", candidate.name)
                where = (f"the recording without {modality}" if total == 1 else
                         f"{candidate.recordings:,} of the {total:,} recordings without {modality}")
                box.setItemData(box.count() - 1, f"\"{candidate.name}\" is in {where}.", QtCore.Qt.ToolTipRole)
            box.setPlaceholderText("Choose a channel" if listed else "No channel to choose")
            box.setCurrentIndex(-1)
            box.setEnabled(bool(listed))
            # The items whole in the list, even when the box is narrow
            box.view().setMinimumWidth(box.view().sizeHintForColumn(0) + 24)
            box.activated.connect(lambda index, box=box, modality=modality:
                                  self._choose_for(modality, box.itemData(index)))
            layout.addWidget(label)
            layout.addWidget(box)
            self._choice_widgets += [label, box]

    def _choose_for(self, modality, name):
        """ The channel chosen for a missing modality gets it in the list of the names. """
        row = self._rows.get(name)
        if row is not None:
            self.names_tablewidget.cellWidget(row, _MODALITY).setCurrentText(modality)

    def _show_summary(self, choices):
        """ The callout above the lists, only when there is no name to list: why the dictionary cannot be used, no
            recording yet, or all the names in the dictionary. The counts are in the titles of the lists. """
        if self._error is not None:
            title, text, variant = "Channel dictionary", self._error, "warning"
        elif not self._recordings:
            title, text, variant = "No recording yet", "Add the PSG files in \"Files\".", "info"
        elif not self._names:
            names = len({name for recording in self._recordings.values() for name in recording["channels"]})
            title, text, variant = ("No name to add", f"All the {names:,} channel names are in the channel "
                                    "dictionary.", "info")
        else:
            self.summary_frame.setVisible(False)
            return
        self.summary_label.setText(f"<b>{title}</b><br/>{text}")
        self.summary_frame.setVisible(True)
        if self.summary_frame.property("variant") != variant:
            self.summary_frame.setProperty("variant", variant)
            # The style sheet colors the callout from its variant: read again when it changes
            self.summary_frame.style().unpolish(self.summary_frame)
            self.summary_frame.style().polish(self.summary_frame)

    # ------------------------------------------------------------ the step
    def load_settings(self):
        self._pub_sub_manager.publish(self, self._topics["choices"], 'ping')

    def on_topic_update(self, topic, message, sender):
        # The files or the dictionary of "Files" changed: listed again now when the page is shown, otherwise when it
        # is shown
        if topic == self._context_manager.topic and message in (FILES_VIEW, DICTIONARY_FILE):
            if message == FILES_VIEW:
                self._files_view = self._context_manager[FILES_VIEW]
            if self.isVisible():
                self.refresh()

    def on_topic_response(self, topic, message, sender):
        if topic == self._topics["choices"]:
            self._saved = message if isinstance(message, dict) else {}
            self._choices = {}

    def on_validate_settings(self):
        self.refresh()
        if self._error is not None:
            WarningDialog(f"\"Channel dictionary\" cannot be used. {self._error}")
            return False
        if not self._recordings:
            WarningDialog("Add the PSG files in \"Files\".")
            return False
        return True

    def on_apply_settings(self):
        """ Called at "Run" and "Save workspace": the recordings and the names are read again, the page may not have
            been shown. """
        self.refresh()
        self._pub_sub_manager.publish(self, self._topics["recordings"], self._recordings)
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
