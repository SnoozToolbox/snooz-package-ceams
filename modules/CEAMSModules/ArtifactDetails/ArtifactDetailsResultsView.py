"""Artifact Details writes its results directly to TSV reports."""

from qtpy import QtWidgets


class ArtifactDetailsResultsView(QtWidgets.QWidget):
    def __init__(self, parent_node, cache_manager, pub_sub_manager, **kwargs):
        super().__init__(**kwargs)

    def load_results(self):
        pass
