"""
@ Valorisation Recherche HSCM, Societe en Commandite – 2026
See the file LICENCE for full license details.

    Results viewer of the ApplyChannelMapping plugin
"""
import os

from qtpy import QtCore, QtWidgets

from CEAMSModules.ApplyChannelMapping.Ui_ApplyChannelMappingResultsView import Ui_ApplyChannelMappingResultsView
from commons.fonts import set_text_style, text_label

# Columns of the table: (title, column of the mapping)
_COLUMNS = (("Channel", "name"), ("Modality", "modality"), ("Status", "status"), ("Details", "message"))


class ApplyChannelMappingResultsView(Ui_ApplyChannelMappingResultsView, QtWidgets.QWidget):
    """
        ApplyChannelMappingResultsView shows the mapping of the channels of the last recording.
    """
    def __init__(self, parent_node, cache_manager, pub_sub_manager, *args, **kwargs):
        super(ApplyChannelMappingResultsView, self).__init__(*args, **kwargs)
        self._parent_node = parent_node
        self._pub_sub_manager = pub_sub_manager
        self._cache_manager = cache_manager

        # init UI
        self.setupUi(self)
        self._title = text_label("", "h3", self)
        self._table = QtWidgets.QTableWidget(0, len(_COLUMNS), self)
        self._table.setHorizontalHeaderLabels([title for title, _ in _COLUMNS])
        self._table.setEditTriggers(QtWidgets.QAbstractItemView.NoEditTriggers)
        self._table.verticalHeader().setVisible(False)
        header = self._table.horizontalHeader()
        header.setStretchLastSection(True)
        header.setDefaultAlignment(QtCore.Qt.AlignLeft | QtCore.Qt.AlignVCenter)
        # The details take the rest of the width and wrap: the rows follow the width of the window
        header.sectionResized.connect(lambda *args: self._table.resizeRowsToContents())
        self._table.setWordWrap(True)
        set_text_style(self._table, "body")
        self.result_layout.addWidget(self._title)
        self.result_layout.addWidget(self._table)

    def load_results(self):
        cache = self._cache_manager.read_mem_cache(self._parent_node.identifier)
        mapping = cache.get("mapping") if isinstance(cache, dict) else None
        if mapping is None:
            self._title.setText("No recording mapped yet.")
            self._table.setRowCount(0)
            return
        filename = cache.get("filename")
        self._title.setText(os.path.basename(filename) if isinstance(filename, str) and filename else "Last recording")
        # The channels of the recording (the ones used first), then the modalities
        rows = [row for _, row in mapping[mapping["level"] == "channel"].iterrows() if row["status"] == "used"] + \
            [row for _, row in mapping[mapping["level"] == "channel"].iterrows() if row["status"] != "used"] + \
            [row for _, row in mapping[mapping["level"] == "modality"].iterrows()]
        self._table.setRowCount(len(rows))
        for i, row in enumerate(rows):
            for column, (_, key) in enumerate(_COLUMNS):
                value = row[key]
                if row["level"] == "modality" and key == "name":
                    value = "(modality)"
                self._table.setItem(i, column, QtWidgets.QTableWidgetItem("" if value is None else str(value)))
        for column in range(len(_COLUMNS) - 1):
            self._table.resizeColumnToContents(column)
        self._table.resizeRowsToContents()
