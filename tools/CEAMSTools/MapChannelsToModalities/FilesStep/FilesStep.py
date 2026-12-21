#! /usr/bin/env python3
"""
@ Valorisation Recherche HSCM, Societe en Commandite – 2026
See the file LICENCE for full license details.

    FilesStep
    The files of the tool on one page: the PSG files of the cohort, the channel dictionary and the output folder.

    The PSGReader page is kept, hidden: "Automatic selection" is ticked (one montage and all its channels in each
    recording), so the user only adds and removes the files. The page sums them up (number and formats), and lists the
    PSG files that could not be read with their reason, in place of the window of PSGReader (skipped_files_handler).
    The output folder is the page of the module that writes the files, under the dictionary.

    The other steps find the PSGReader page (FILES_VIEW) and the channel dictionary (DICTIONARY_FILE) in the context
    of the tool. The page gives the input dictionary_file of the module DICTIONARY_MODULE.

    The export tool (ExportPSGForFoundationModels) uses this page with its own modules and texts (its FilesStep).
"""
import os
from collections import Counter

from qtpy import QtCore, QtGui, QtWidgets

from CEAMSModules.ApplyChannelMapping.channel_dictionary import ChannelDictionary, DictionaryError
from CEAMSTools.MapChannelsToModalities.FilesStep.Ui_FilesStep import Ui_FilesStep
from commons.BaseStepView import BaseStepView
from widgets.WarningDialog import WarningDialog

# The PSGReader page and the channel dictionary in the context of the tool
FILES_VIEW = "input_files_settings_view"
DICTIONARY_FILE = "channel_dictionary_file"
# The format of a PSG file by its extension, in the order of the summary
_FORMATS = {".edf": "EDF", ".sts": "Stellate", ".sig": "Stellate", ".eeg": "NATUS"}
_ORDER = ("EDF", "Stellate", "NATUS")
# The PSG files not read shown at once
_SKIPPED_ROWS = 5


class FilesStep(BaseStepView, QtWidgets.QWidget):
    """
        FilesStep: the PSG files of the cohort, the channel dictionary and the output folder.
    """
    # The modules of the tool (MapChannelsToModalities.json): PSGReader, the module given the dictionary, the module
    # whose page gives the output folder (ChannelDictionaryWriter for both)
    READER_MODULE = "4f8728e1-439e-45d2-8d56-e7ea316ae34b"
    DICTIONARY_MODULE = "c4bbf85f-c551-41e1-86d2-6da646084ad5"
    OUTPUT_MODULE = "c4bbf85f-c551-41e1-86d2-6da646084ad5"
    FORM = Ui_FilesStep
    # The dictionary used when the field is empty, in the warnings
    DEFAULT_DICTIONARY = "the dictionary of SleepFM"

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        # init UI
        self.ui = self.FORM()
        self.ui.setupUi(self)
        self.ui.skipped_tablewidget.setColumnCount(2)
        self.ui.skipped_tablewidget.setHorizontalHeaderLabels(("PSG file", "Reason"))
        # The dictionary is optional: its card is drawn without background, with a dashed border in the color of the
        # placeholders of the theme (a theme chosen in Snooz is used at the next start)
        border = self.palette().color(QtGui.QPalette.ColorRole.PlaceholderText).name()
        self.ui.dictionary_card.setStyleSheet(
            f"QFrame#dictionary_card {{ background-color: transparent; border: 1px dashed {border}; }}")

        # The PSGReader page, hidden: a child of the page, so the tool loads, checks and saves it as the other pages
        self.reader_view = self.process_manager.get_node_by_id(self.READER_MODULE).create_settings_view()
        self.reader_view.setParent(self)
        self.reader_view.setVisible(False)
        self.reader_view.automatic_selection_checkbox.setChecked(True)
        self.reader_view.skipped_files_handler = self._on_skipped
        self.reader_view.model_updated_signal.connect(self._on_files_changed)
        self._context_manager[FILES_VIEW] = self.reader_view
        # The files are told to the other steps once, after the changes of an "Add" (as the step "Input Files" of the
        # other tools)
        self._emit_timer = QtCore.QTimer(self)
        self._emit_timer.setSingleShot(True)
        self._emit_timer.timeout.connect(self._emit_files)

        # The page of the output folder, without its margins: it is a part of this page
        self.output_view = self.process_manager.get_node_by_id(self.OUTPUT_MODULE).create_settings_view()
        self.output_view.layout().setContentsMargins(0, 0, 0, 0)
        spacer = getattr(self.output_view, "content_spacer", None)
        if spacer is not None:
            # The column of this page already has the width of the content: the cards keep the same width
            spacer.changeSize(0, 0, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.ui.output_layout.addWidget(self.output_view)

        self._skipped = {}   # {path: reason}, the PSG files that could not be read
        self._error = None   # why the dictionary cannot be used
        self._default_dictionary = self.DEFAULT_DICTIONARY
        self._dictionary_topic = f"{self.DICTIONARY_MODULE}.dictionary_file"
        self._pub_sub_manager.subscribe(self, self._dictionary_topic)

        self.ui.add_folders_button.clicked.connect(self.reader_view.add_folders_slot)
        self.ui.add_files_button.clicked.connect(self.reader_view.add_files_slot)
        self.ui.remove_all_button.clicked.connect(self.remove_all)
        self.ui.dictionary_file_button.clicked.connect(self._choose_dictionary)
        self.ui.dictionary_file_lineedit.editingFinished.connect(self._on_dictionary_changed)
        self._show_files()
        self._on_dictionary_changed()

    # ------------------------------------------------------------ the PSG files
    def files(self):
        return self.reader_view.get_files_list(self.reader_view.files_model)

    def remove_all(self):
        """ All the files out of the list, and the PSG files not read with them. """
        self._skipped = {}
        if self.files():
            self.reader_view.files_listview.selectAll()
            self.reader_view.remove_entries_slot()
        self._show_files()

    def _on_skipped(self, details):
        """ The PSG files that could not be read (a table Filename, Path, Reason), from PSGReader. """
        for path, reason in zip(details["Path"], details["Reason"]):
            self._skipped[path] = reason
        self._show_files()

    def _on_files_changed(self):
        self._show_files()
        self._emit_timer.start(3)

    def _emit_files(self):
        self._context_manager[FILES_VIEW] = self.reader_view

    def _show_files(self):
        """ The summary of the files under the card, and the PSG files not read in the card. """
        paths = self.files()
        listed = {os.path.normcase(os.path.abspath(path)) for path in paths}
        # A file added since (renamed or repaired) is not a file left out any more
        self._skipped = {path: reason for path, reason in self._skipped.items()
                         if os.path.normcase(os.path.abspath(path)) not in listed}
        count, skipped = len(paths), len(self._skipped)
        if not count and not skipped:
            title, text, variant = "No recording yet", "Add the folders or the PSG files of the cohort.", "info"
        else:
            title = f"{count:,} recording{'s' if count != 1 else ''}"
            text = _formats_text(paths)
            variant = "info"
            if skipped:
                title += f", {skipped:,} PSG file{'s' if skipped > 1 else ''} not read"
                text += (" The PSG files not read are listed below with the reason, and left out." if skipped > 1
                         else " The PSG file not read is listed below with the reason, and left out.")
                variant = "warning"
        _show_callout(self.ui.files_summary_frame, self.ui.files_summary_label, title, text, variant)
        self.ui.remove_all_button.setEnabled(bool(count or skipped))

        table = self.ui.skipped_tablewidget
        table.setRowCount(skipped)
        for row, (path, reason) in enumerate(self._skipped.items()):
            for column, text in enumerate((os.path.basename(path), reason)):
                cell = QtWidgets.QTableWidgetItem(text)
                cell.setToolTip(path if column == 0 else reason)
                table.setItem(row, column, cell)
        table.resizeColumnToContents(0)
        # As high as its rows, up to _SKIPPED_ROWS rows, then a scroll bar
        rows = sum(table.rowHeight(row) or table.verticalHeader().defaultSectionSize()
                   for row in range(min(skipped, _SKIPPED_ROWS)))
        table.setFixedHeight(table.horizontalHeader().sizeHint().height() + rows + 2 * table.frameWidth())
        self.ui.skipped_title_label.setText(f"PSG files not read ({skipped:,})")
        self.ui.skipped_widget.setVisible(bool(skipped))

    # ------------------------------------------------------------ the channel dictionary
    def dictionary_file(self):
        return self.ui.dictionary_file_lineedit.text().strip()

    def _choose_dictionary(self):
        folder = os.path.dirname(self.dictionary_file())
        filename, _ = QtWidgets.QFileDialog.getOpenFileName(self, "Choose the channel dictionary",
                                                            folder if os.path.isdir(folder) else "", "JSON (*.json)")
        if filename:
            self.ui.dictionary_file_lineedit.setText(filename)
            self._on_dictionary_changed()

    def _on_dictionary_changed(self):
        """ The dictionary is checked, and given to the other steps. """
        path = self.dictionary_file()
        try:
            ChannelDictionary.load(path)
            self._error = None
        except DictionaryError as error:
            self._error = f"{error} Choose another file, or leave the field empty for {self._default_dictionary}."
        if self._error is not None:
            _show_callout(self.ui.dictionary_error_frame, self.ui.dictionary_error_label, "Channel dictionary",
                          self._error, "warning")
        self.ui.dictionary_error_frame.setVisible(self._error is not None)
        if self._context_manager.get(DICTIONARY_FILE) != path:
            self._context_manager[DICTIONARY_FILE] = path

    # ------------------------------------------------------------ the step
    def load_settings(self):
        self._pub_sub_manager.publish(self, self._dictionary_topic, 'ping')

    def on_topic_update(self, topic, message, sender):
        pass

    def on_topic_response(self, topic, message, sender):
        if topic == self._dictionary_topic:
            self.ui.dictionary_file_lineedit.setText(message if isinstance(message, str) else "")
            self._on_dictionary_changed()

    def on_validate_settings(self):
        """ Checked before the pages of PSGReader and of the output folder (children of this page). """
        paths = self.files()
        if not paths:
            WarningDialog("Add the PSG files of the cohort in \"Files\".")
            return False
        channels = self.reader_view.channels_table_model.get_data()
        for path in paths:
            if not len(channels[(channels["Filename"] == path) & (channels["Use"] == True)]):  # noqa: E712
                WarningDialog(f"No channel can be read in {os.path.basename(path)}. Click \"Remove all\" in "
                              "\"Files\", then add the cohort again without this PSG file.")
                return False
        self._on_dictionary_changed()
        if self._error is not None:
            WarningDialog(f"\"Channel dictionary\" cannot be used. {self._error}")
            return False
        return True

    def on_apply_settings(self):
        self._on_dictionary_changed()
        self._pub_sub_manager.publish(self, self._dictionary_topic, self.dictionary_file())

    def __del__(self):
        if self._pub_sub_manager is not None:
            self._pub_sub_manager.unsubscribe(self, self._dictionary_topic)


def _formats_text(paths):
    """ "2 EDF, 1 Stellate and 1 NATUS." """
    counts = Counter(_FORMATS.get(os.path.splitext(path)[1].lower(), os.path.splitext(path)[1][1:].upper() or "Other")
                     for path in paths)
    names = [name for name in _ORDER if name in counts] + sorted(name for name in counts if name not in _ORDER)
    parts = [f"{counts[name]:,} {name}" for name in names]
    if not parts:
        return "No PSG file could be read."
    return (", ".join(parts[:-1]) + " and " + parts[-1] if len(parts) > 1 else parts[0]) + "."


def _show_callout(frame, label, title, text, variant):
    label.setText(f"<b>{title}</b><br/>{text}")
    if frame.property("variant") != variant:
        frame.setProperty("variant", variant)
        # The style sheet colors the callout from its variant: read again when it changes
        frame.style().unpolish(frame)
        frame.style().polish(frame)
