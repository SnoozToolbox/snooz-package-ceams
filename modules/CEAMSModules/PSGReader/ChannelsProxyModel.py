"""
@ Valorisation Recherche HSCM, Societe en Commandite – 2023
See the file LICENCE for full license details.
"""
import numpy as np
from qtpy import QtCore

class ChannelsProxyModel(QtCore.QSortFilterProxyModel):
    """ Shows the channels of the selected (montage, filename) pairs that match the search pattern.

        The rows to show are computed at once from the columns of the channel table (a mask), and
        filterAcceptsRow only reads the mask. Reading the cells row by row took seconds for each
        montage click with 200 files. The mask is computed again when a filter changes or when the
        channel table is replaced (files added or removed).
    """
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.filename_montage_pairs_filter = []
        self.channels_search_pattern = None
        self._rows_shown = None # mask of the rows of the channel table to show
        self._rows_shown_data = None # channel table used to compute the mask

    def filterAcceptsRow(self, sourceRow, sourceParent):
        return bool(self._get_rows_shown()[sourceRow])

    def _get_rows_shown(self):
        """ Return a boolean array with True for each row of the channel table to show. """
        data = self.sourceModel().get_data()
        if self._rows_shown is None or self._rows_shown_data is not data or len(self._rows_shown) != len(data):
            pairs = set(self.filename_montage_pairs_filter)
            pairs_of_rows = zip(data['Montage'], data['Filename'])
            rows_shown = np.fromiter((pair in pairs for pair in pairs_of_rows), dtype=bool, count=len(data))
            if self.channels_search_pattern is not None and self.channels_search_pattern:
                pattern = self.channels_search_pattern.lower()
                channels = data['Channel'].astype(str).str.lower()
                rows_shown &= channels.str.contains(pattern, regex=False).to_numpy(dtype=bool)
            self._rows_shown = rows_shown
            self._rows_shown_data = data
        return self._rows_shown

    def clear_filename_montage_pair_filter(self):
        self.filename_montage_pairs_filter = []
        self._rows_shown = None
        self.invalidate()

    def set_filename_montage_pair_filter(self, filename_montage_pairs):
        self.filename_montage_pairs_filter = filename_montage_pairs
        self._rows_shown = None
        self.invalidate()
    
    def set_channels_search_pattern(self, pattern):
        self.channels_search_pattern = pattern
        self._rows_shown = None
        self.invalidate()

    @property
    def selection(self):
        return self._selection
    
    @selection.setter
    def selection(self, value):
        self._selection = value