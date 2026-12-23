"""
@ Valorisation Recherche HSCM, Societe en Commandite – 2026
See the file LICENCE for full license details.

    Settings viewer of the ApplyChannelMapping plugin.

    The channel dictionary (optional, the one of SleepFM when empty). In a tool, follow_files gives the page the
    PSGReader page of the files: it then lists the names that are not in the dictionary, the recordings without a
    channel for a modality and the corrupted channels, which are used unless the user leaves them out. The corrupted
    channels shown can be those of one modality, of one author, or with a text in their names, and the buttons
    "Unselect all" and "Select all" apply to the channels shown. The check (cohort_check.py) uses the names of the
    selected channels and the annotations, no signal is read.
"""
import os
from collections import Counter

from qtpy import QtCore, QtWidgets

from CEAMSModules.ApplyChannelMapping.ApplyChannelMapping import load_dictionary
from CEAMSModules.ApplyChannelMapping.channel_dictionary import DictionaryError
from CEAMSModules.ApplyChannelMapping.cohort_check import CohortCheck, Recording
from CEAMSModules.ApplyChannelMapping.corrupted_channels import find_corrupted_channels, may_have_marks, \
    read_marks_from_annotation_file
from CEAMSModules.ApplyChannelMapping.list_cards import show_to_fix, title_changed
from CEAMSModules.ApplyChannelMapping.Ui_ApplyChannelMappingSettingsView import Ui_ApplyChannelMappingSettingsView
from commons.BaseSettingsView import BaseSettingsView
from commons.CheckBoxDelegate import CheckBoxDelegate
from widgets.WarningDialog import WarningDialog

# The inputs with a file field: (input, line edit, choose button, title of the dialog)
_FILES = (
    ("dictionary_file", "dictionary_file_lineedit", "dictionary_file_button", "Choose the channel dictionary"),
)
_CORRUPTED = "corrupted_channels"
# The recordings listed in the tooltip of a name
_TOOLTIP_RECORDINGS = 15


class CorruptedChannelsModel(QtCore.QAbstractTableModel):
    """ The corrupted channels: "Use" (ticked = exported), the recording, the channel, its modality, who marked it. """
    HEADERS = ("Use", "Recording", "Channel", "Modality", "Marked by")
    changed = QtCore.Signal()

    def __init__(self, parent=None):
        super().__init__(parent)
        self.rows = []      # CorruptedChannel
        self.use = {}       # {(recording, channel): bool}

    def set_rows(self, rows, use):
        self.beginResetModel()
        self.rows, self.use = list(rows), use
        self.endResetModel()

    def set_all(self, value, rows=None):
        """ Tick (value True) or untick the rows given, all the rows when None. """
        for row in self.rows if rows is None else rows:
            self.use[(row.path, row.channel)] = value
        if self.rows:
            self.dataChanged.emit(self.index(0, 0), self.index(len(self.rows) - 1, 0))
        self.changed.emit()

    def rowCount(self, parent=QtCore.QModelIndex()):
        return 0 if parent.isValid() else len(self.rows)

    def columnCount(self, parent=QtCore.QModelIndex()):
        return 0 if parent.isValid() else len(self.HEADERS)

    # The roles are not read when the file is imported: in the headless runs, Qt is a stub without them (the module
    # ApplyChannelMapping imports this file), and Qt always gives the role
    def headerData(self, section, orientation, role=None):
        if role == QtCore.Qt.DisplayRole and orientation == QtCore.Qt.Horizontal:
            return self.HEADERS[section]
        return None

    def data(self, index, role=None):
        role = QtCore.Qt.DisplayRole if role is None else role
        row = self.rows[index.row()]
        column = index.column()
        if role in (QtCore.Qt.DisplayRole, QtCore.Qt.EditRole):
            return (self.use.get((row.path, row.channel), True), os.path.basename(row.path), row.channel,
                    row.modality, row.reason)[column]
        if role == QtCore.Qt.ToolTipRole and column == 1:
            return row.path
        return None

    def setData(self, index, value, role=None):
        role = QtCore.Qt.EditRole if role is None else role
        if role != QtCore.Qt.EditRole or index.column() != 0:
            return False
        row = self.rows[index.row()]
        self.use[(row.path, row.channel)] = bool(value)
        self.dataChanged.emit(index, index)
        self.changed.emit()
        return True

    def flags(self, index):
        flags = QtCore.Qt.ItemIsEnabled
        return flags | QtCore.Qt.ItemIsEditable if index.column() == 0 else flags


def authors_of(row):
    """ Who marked a corrupted channel, a list: its reason is their names, joined by commas. """
    return [author.strip() for author in row.reason.split(",") if author.strip()]


class CorruptedChannelsFilter(QtCore.QSortFilterProxyModel):
    """ The corrupted channels shown: those of one modality, marked by one author, and with a text in the name of the
        recording or of the channel (the case is ignored). None or an empty text shows all. """
    def __init__(self, parent=None):
        super().__init__(parent)
        self.modality = None
        self.author = None
        self.text = ""

    def set_filter(self, modality, author, text):
        self.modality, self.author, self.text = modality, author, text.strip().casefold()
        self.invalidateFilter()

    def is_filtered(self):
        return self.modality is not None or self.author is not None or bool(self.text)

    def accepts(self, row):
        return ((self.modality is None or row.modality == self.modality)
                and (self.author is None or self.author in authors_of(row))
                and (not self.text or self.text in os.path.basename(row.path).casefold()
                     or self.text in row.channel.casefold()))

    def shown_rows(self):
        return [row for row in self.sourceModel().rows if self.accepts(row)]

    def filterAcceptsRow(self, source_row, source_parent):
        return self.accepts(self.sourceModel().rows[source_row])


class ApplyChannelMappingSettingsView(BaseSettingsView, Ui_ApplyChannelMappingSettingsView, QtWidgets.QWidget):
    """
        ApplyChannelMappingSettingsView sets the channel dictionary of ApplyChannelMapping, and in
        a tool, the corrupted channels to leave out.
    """
    def __init__(self, parent_node, pub_sub_manager, **kwargs):
        super().__init__(**kwargs)
        self._parent_node = parent_node
        self._pub_sub_manager = pub_sub_manager

        # init UI
        self.setupUi(self)
        self.lists_widget.setVisible(False)
        self.summary_frame.setVisible(False)
        self.unselected_marks_label.setVisible(False)
        for table, headers in ((self.unknown_tablewidget, ("Name", "Recordings")),
                               (self.missing_tablewidget, ("Recording", "Without"))):
            table.setColumnCount(len(headers))
            table.setHorizontalHeaderLabels(headers)
            # The names take the width left by the second column (sized to its texts by _fill), and are shortened
            # when too long
            table.horizontalHeader().setSectionResizeMode(0, QtWidgets.QHeaderView.Stretch)
        self._model = CorruptedChannelsModel(self)
        self._filter = CorruptedChannelsFilter(self)
        self._filter.setSourceModel(self._model)
        self.corrupted_tableview.setModel(self._filter)
        self._use_delegate = CheckBoxDelegate(None)
        self.corrupted_tableview.setItemDelegateForColumn(0, self._use_delegate)
        self.corrupted_tableview.verticalHeader().setVisible(False)
        self._model.changed.connect(self._on_choice_changed)
        # The buttons apply to the channels shown
        self.unselect_all_pushbutton.clicked.connect(lambda: self._model.set_all(False, self._filter.shown_rows()))
        self.select_all_pushbutton.clicked.connect(lambda: self._model.set_all(True, self._filter.shown_rows()))
        self.corrupted_search_lineedit.setClearButtonEnabled(True)
        self.corrupted_modality_combobox.currentIndexChanged.connect(self._apply_filter)
        self.corrupted_marks_combobox.currentIndexChanged.connect(self._apply_filter)
        self.corrupted_search_lineedit.textChanged.connect(self._apply_filter)
        self._fill_corrupted_filters([], [])

        self._files_view = None   # the PSGReader page of the tool (follow_files)
        self._reader = None
        self._marks = {}          # {recording: (its details in the PSGReader page, {channel: who marked it})}
        self._use = {}            # {(recording, channel): bool}, the choices of the user
        self._saved = {}          # the input corrupted_channels as saved
        self._recordings = None
        self._check = None
        self._result = None
        self._error = None

        # Subscribe to the proper topics to send/get data from the node
        self._topics = {name: f'{self._parent_node.identifier}.{name}' for name in
                        [name for name, _, _, _ in _FILES] + [_CORRUPTED]}
        for topic in self._topics.values():
            self._pub_sub_manager.subscribe(self, topic)
        for name, field, button, title in _FILES:
            getattr(self, button).clicked.connect(lambda checked=False, f=field, t=title: self._choose(f, t))
            getattr(self, field).editingFinished.connect(self._on_files_changed)

    # ------------------------------------------------------------ in a tool
    def follow_files(self, files_view):
        """ Called by the tool with the PSGReader page of its files: the lists of the page are shown and checked each
            time the page is shown, and at "Run". """
        self._files_view = files_view
        self.lists_widget.setVisible(True)
        if self.isVisible():
            self.refresh()

    def set_dictionary_file(self, path):
        """ Called by a tool that chooses the channel dictionary on another page: the field of this page is then
            hidden, and follows that page. """
        if self.dictionary_file_lineedit.text() != path:
            self.dictionary_file_lineedit.setText(path)
            self._on_files_changed()

    def dictionary_chosen_in(self, place):
        """ Called by a tool that chooses the channel dictionary on another page (place, the name of that page): the
            tooltips of the lists name it instead of the card "Channel dictionary" of this page. """
        for label in (self.unknown_title_label, self.missing_title_label):
            label.setToolTip(label.toolTip().replace('"Channel dictionary"', f'"{place}"'))

    def showEvent(self, event):
        super().showEvent(event)
        if self._files_view is not None and not event.spontaneous():
            # After the timer: the page is drawn first
            QtCore.QTimer.singleShot(0, self._refresh_shown)

    def _refresh_shown(self):
        if self.isVisible():
            self.refresh()

    def refresh(self):
        """ Check the selected channels of the files again: the files and the selection may have changed. """
        self._recordings = self._read_recordings()
        self._check_files()

    def _read_recordings(self):
        """ The selected channels of each file of the PSGReader page, and its corrupted channels (only the files with an
            annotation group that can mark a channel are read). """
        view = self._files_view
        paths = view.get_files_list(view.files_model)
        channels = view.channels_table_model.get_data()
        channels = channels[channels["Use"] == True]  # noqa: E712 (a column of the table)
        selected = {path: {} for path in paths}
        for path, name, rate in zip(channels["Filename"], channels["Channel"], channels["Sample rate"]):
            if path in selected:
                selected[path][name] = rate
        to_read = []
        for path in paths:
            details = view.files_details.get(path, {})
            known = self._marks.get(path)
            if (known is None or known[0] is not details) and may_have_marks(details.get("event_groups", [])):
                to_read.append(path)
            elif known is None or known[0] is not details:
                self._marks[path] = (details, {})
        self._read_marks(to_read)
        for path in [p for p in self._marks if p not in selected]:
            del self._marks[path]
        return [Recording(path, selected[path], self._marks[path][1]) for path in paths]

    def _read_marks(self, paths):
        """ The corrupted channels of the recordings (paths). An EDF recording: its annotation file only, much quicker
            (read_marks_from_annotation_file). The other formats keep their annotations in the recording: the PSG
            reader opens it. """
        if not paths:
            return
        progress = QtWidgets.QProgressDialog("Reading the annotations...", None, 0, len(paths), self)
        progress.setWindowModality(QtCore.Qt.ApplicationModal)
        progress.setMinimumDuration(500)
        for i, path in enumerate(paths):
            progress.setValue(i)
            marks = read_marks_from_annotation_file(path)
            if marks is None:
                marks = self._read_marks_with_reader(path)
            self._marks[path] = (self._files_view.files_details.get(path, {}), marks)
        progress.setValue(len(paths))
        progress.close()

    def _read_marks_with_reader(self, path):
        """ The corrupted channels of a recording opened by the PSG reader ({} when it cannot be opened). """
        if self._reader is None:
            from CEAMSModules.PSGReader.PSGReaderManager import PSGReaderManager
            self._reader = PSGReaderManager()
            self._reader._init_readers()
        success, _ = self._reader.open_file(path)
        if not success:
            return {}
        try:
            return find_corrupted_channels(self._reader.get_events())
        finally:
            self._reader.close_file()

    def _on_files_changed(self):
        self._check = None
        if self._recordings is not None:
            self._check_files()
        else:
            self._load_dictionary()

    def _load_dictionary(self):
        """ The check of the cohort with the dictionary, None with the error when the dictionary cannot be used. """
        if self._check is None:
            self._error = None
            try:
                self._check = CohortCheck(load_dictionary(self.dictionary_file_lineedit.text()))
            except DictionaryError as error:
                self._error = ("Channel dictionary", f"{error} Choose another file, or leave the field empty for "
                                                     "the dictionary of SleepFM.")
        return self._check

    def _left_out(self):
        left_out = {}
        for (path, channel), use in self._use.items():
            if not use:
                left_out.setdefault(path, set()).add(channel)
        return left_out

    def _check_files(self):
        check = self._load_dictionary()
        if check is None:
            self._result = None
            self._show_summary()
            return
        corrupted, unselected = check.corrupted_channels(self._recordings)
        for row in corrupted:
            key = (row.path, row.channel)
            if key not in self._use:
                saved = self._saved.get(row.path, {}).get(row.channel)
                self._use[key] = bool(saved["use"]) if isinstance(saved, dict) and "use" in saved else True
        self._model.set_rows(corrupted, self._use)
        self._fill_corrupted_filters(corrupted, check.dictionary.modalities)
        self.corrupted_tableview.resizeColumnsToContents()
        self._result = check.check(self._recordings, self._left_out())
        self._show_lists()

    def _on_choice_changed(self):
        if self._check is not None and self._recordings is not None:
            self._result = self._check.check(self._recordings, self._left_out())
            self._show_lists()

    def _show_lists(self):
        result = self._result
        unknown = list(result.unknown.items())
        self.unknown_title_label.setText(f"Names not in the dictionary ({len(unknown)})")
        title_changed(self.unknown_title_label)
        self._fill(self.unknown_tablewidget, [(name, str(len(paths))) for name, paths in unknown],
                   [_paths_tooltip(paths) for _, paths in unknown])
        missing = list(result.missing.items())
        self.missing_title_label.setText(f"Recordings without a modality ({len(missing)})")
        title_changed(self.missing_title_label)
        show_to_fix(self.missing_help_frame, self.missing_help_label, bool(missing))
        self._fill(self.missing_tablewidget, [(os.path.basename(path), ", ".join(modalities))
                                              for path, modalities in missing], [path for path, _ in missing])
        self._show_corrupted_title()
        marks = sum(len(channels) for channels in result.unselected_marks.values())
        self.unselected_marks_label.setVisible(marks > 0)
        if marks:
            self.unselected_marks_label.setText(
                f"{marks} mark{'s are' if marks > 1 else ' is'} on channels that are not selected, so "
                f"{'they do' if marks > 1 else 'it does'} not apply.")
            self.unselected_marks_label.setToolTip("\n".join(
                f"{os.path.basename(path)}: {', '.join(channels)}"
                for path, channels in list(result.unselected_marks.items())[:_TOOLTIP_RECORDINGS]))
        self._show_summary()

    # ------------------------------------------------------------ the corrupted channels shown
    def _fill_corrupted_filters(self, rows, modalities):
        """ The modalities (in the order of the dictionary) and the authors of the corrupted channels, with their count.
            The value shown stays when it is still in its list. """
        by_modality = Counter(row.modality for row in rows)
        by_author = Counter(author for row in rows for author in authors_of(row))
        for box, all_text, counts, values in (
                (self.corrupted_modality_combobox, "All modalities", by_modality,
                 [m for m in modalities if m in by_modality] + sorted(set(by_modality) - set(modalities))),
                (self.corrupted_marks_combobox, "All marks", by_author, sorted(by_author, key=str.casefold))):
            shown = box.currentData()
            box.blockSignals(True)
            box.clear()
            box.addItem(all_text)
            for value in values:
                box.addItem(f"{value} ({counts[value]:,})", value)
            box.setCurrentIndex(max(box.findData(shown), 0) if shown is not None else 0)
            box.blockSignals(False)
            box.setEnabled(bool(rows))
        self.corrupted_search_lineedit.setEnabled(bool(rows))
        self._apply_filter()

    def _apply_filter(self, *_):
        self._filter.set_filter(self.corrupted_modality_combobox.currentData(),
                                self.corrupted_marks_combobox.currentData(), self.corrupted_search_lineedit.text())
        self._show_corrupted_title()

    def _show_corrupted_title(self):
        """ The count of the corrupted channels, of those left out and, with a filter, of those shown. The buttons
            are enabled when a channel is shown. """
        rows = self._model.rows
        left_out = sum(1 for row in rows if not self._use.get((row.path, row.channel), True))
        shown = self._filter.rowCount()
        count = [f"{len(rows):,}"] + ([f"{left_out:,} left out"] if left_out else []) + (
            [f"{shown:,} shown"] if self._filter.is_filtered() else [])
        self.corrupted_title_label.setText(f"Corrupted channels ({', '.join(count)})")
        title_changed(self.corrupted_title_label)
        for button in (self.unselect_all_pushbutton, self.select_all_pushbutton):
            button.setEnabled(shown > 0)

    @staticmethod
    def _fill(table, rows, tooltips):
        table.setUpdatesEnabled(False)
        table.setRowCount(len(rows))
        for i, (row, tooltip) in enumerate(zip(rows, tooltips)):
            for column, text in enumerate(row):
                item = QtWidgets.QTableWidgetItem(text)
                item.setToolTip(tooltip)
                table.setItem(i, column, item)
        # Once, after the last row: a column sized to its texts at each row was slow with 1,000 recordings
        table.resizeColumnToContents(1)
        table.setUpdatesEnabled(True)

    def _show_summary(self):
        """ The callout above the lists: what will be exported, or why the files cannot be used. """
        if self._error is not None:
            title, text = self._error
            variant = "warning"
        elif self._result is None or self._result.recordings == 0:
            title, text = "No recording yet", "Add the PSG files first."
            variant = "info"
        else:
            result = self._result
            title = f"{result.recordings:,} recording{'s' if result.recordings > 1 else ''}"
            text = f"{result.used:,} of the {result.channels:,} selected channels can be exported."
            variant = "info"
            # The corrupted channels are used unless the user leaves them out: told, the run can go with them
            kept = sum(1 for row in self._model.rows if self._use.get((row.path, row.channel), True))
            if kept == 1:
                text += (" 1 of them is marked as corrupted and will be exported. To leave it out, untick it in "
                         "\"Corrupted channels\".")
            elif kept:
                text += (f" {kept:,} of them are marked as corrupted and will be exported. To leave one out, untick "
                         "it in \"Corrupted channels\".")
            if kept:
                variant = "warning"
            # The recordings without a channel for a modality are left out of the run
            missing = len(result.missing)
            if missing:
                text += (f" {missing:,} recording{'s have' if missing > 1 else ' has'} no channel for a modality and "
                         f"will not be exported, see \"Recordings without a modality\".")
                variant = "warning"
        self.summary_label.setText(f"<b>{title}</b><br/>{text}")
        if self.summary_frame.property("variant") != variant:
            self.summary_frame.setProperty("variant", variant)
            # The style sheet colors the callout from its variant: read again when it changes
            self.summary_frame.style().unpolish(self.summary_frame)
            self.summary_frame.style().polish(self.summary_frame)
        self.summary_frame.setVisible(self._files_view is not None or self._error is not None)

    # ------------------------------------------------------------ settings
    def _choose(self, field, title):
        """ A JSON file chosen in a dialog, written in the field. """
        line_edit = getattr(self, field)
        folder = os.path.dirname(line_edit.text().strip())
        filename, _ = QtWidgets.QFileDialog.getOpenFileName(self, title, folder if os.path.isdir(folder) else "",
                                                            "JSON (*.json)")
        if filename:
            line_edit.setText(filename)
            self._on_files_changed()

    def load_settings(self):
        """ Called when the settingsView is opened by the user
        Ask for the settings to the publisher to display on the SettingsView
        """
        for topic in self._topics.values():
            self._pub_sub_manager.publish(self, topic, 'ping')

    def on_validate_settings(self):
        """ The dictionary must be usable. In a tool, the files are checked again: at least one
            selected channel must be in the dictionary. The corrupted channels do not stop the run (the page and the
            log tell them). """
        self._check = None
        if self._files_view is None:
            if self._load_dictionary() is None:
                WarningDialog(f"\"{self._error[0]}\" cannot be used. {self._error[1]}")
                return False
            return True
        self.refresh()
        if self._result is None:
            WarningDialog(f"\"{self._error[0]}\" cannot be used. {self._error[1]}")
            return False
        if self._result.recordings and self._result.used == 0:
            WarningDialog("None of the selected channels is in the channel dictionary. Choose another dictionary, "
                          "or check the channels selected in the PSG files.")
            return False
        return True

    def on_apply_settings(self):
        """ Called when the user clicks on "Run" or "Save workspace"
        """
        for name, field, _, _ in _FILES:
            self._pub_sub_manager.publish(self, self._topics[name], getattr(self, field).text().strip())
        corrupted = self._saved
        if self._files_view is not None and self._result is not None:
            corrupted = {}
            for row in self._model.rows:
                corrupted.setdefault(row.path, {})[row.channel] = {
                    "use": self._use.get((row.path, row.channel), True), "reason": row.reason}
        self._pub_sub_manager.publish(self, self._topics[_CORRUPTED], corrupted)

    def on_topic_update(self, topic, message, sender):
        """ Only used in a custom step of a tool, you can ignore it.
        """
        pass

    def on_topic_response(self, topic, message, sender):
        """ Called by the publisher to init settings in the SettingsView
        """
        for name, field, _, _ in _FILES:
            if topic == self._topics[name]:
                getattr(self, field).setText("" if message is None else str(message))
                self._check = None
        if topic == self._topics[_CORRUPTED]:
            self._saved = message if isinstance(message, dict) else {}
            self._use = {}

    def __del__(self):
        if self._pub_sub_manager is not None:
            for topic in self._topics.values():
                self._pub_sub_manager.unsubscribe(self, topic)


def _paths_tooltip(paths):
    names = [os.path.basename(path) for path in paths[:_TOOLTIP_RECORDINGS]]
    more = len(paths) - len(names)
    return "\n".join(names + ([f"and {more} more"] if more else []))
