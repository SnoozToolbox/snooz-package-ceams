"""
@ Valorisation Recherche HSCM, Societe en Commandite – 2025
See the file LICENCE for full license details.

    Results viewer of the StatisticalComplexity plugin
"""

from qtpy import QtWidgets
from qtpy.QtCore import Qt

from CEAMSModules.StatisticalComplexity.Ui_StatisticalComplexityResultsView import (
    Ui_StatisticalComplexityResultsView,
)


class StatisticalComplexityResultsView(Ui_StatisticalComplexityResultsView, QtWidgets.QWidget):
    """ Show a short summary written to mem-cache by StatisticalComplexity.compute(). """

    def __init__(self, parent_node, cache_manager, pub_sub_manager, *args, **kwargs):
        super(StatisticalComplexityResultsView, self).__init__(*args, **kwargs)
        self._parent_node = parent_node
        self._pub_sub_manager = pub_sub_manager
        self._cache_manager = cache_manager

        # init UI
        self.setupUi(self)

        # The .ui holds an empty layout, a label shows the summary of the cache.
        self.result_label = QtWidgets.QLabel(self)
        self.result_label.setWordWrap(True)
        self.result_label.setTextInteractionFlags(Qt.TextSelectableByMouse)
        self.result_layout.addWidget(self.result_label)

    def load_results(self):
        cache = None
        try:
            cache = self._cache_manager.read_mem_cache(self._parent_node.identifier)
        except Exception:
            cache = None

        if not cache:
            self.result_label.setText(
                'No statistical complexity results in cache yet. Run the process first.')
            return

        lines = [
            f"embedding dimension D: {cache.get('embedding_dimension')}, "
            f"embedding delay tau: {cache.get('embedding_delay')} sample(s) "
            f"({cache.get('embedding_delay_ms', 0):.4g} ms)",
            f"patterns per epoch / possible patterns: "
            f"{cache.get('n_patterns_per_epoch')} / {cache.get('n_possible_patterns')}",
            f"epochs kept / rejected: "
            f"{cache.get('n_epochs_kept')} / {cache.get('n_epochs_rejected')}",
            f"n channels: {len(cache.get('channel_names') or [])}",
        ]
        if cache.get('warning'):
            lines.append(str(cache.get('warning')))
        flat_counts = cache.get('n_epochs_flat_per_channel') or []
        flat_channels = [
            f"{name} ({count})" for name, count
            in zip(cache.get('channel_names') or [], flat_counts) if count]
        if flat_channels:
            lines.append(
                'flat channels, epochs excluded for the channel: ' + ', '.join(flat_channels))
        if cache.get('cohort_filename'):
            lines.append(f"cohort report: {cache.get('cohort_filename')}")
        export_files = cache.get('export_files') or []
        if export_files:
            lines.append(f"{len(export_files)} file(s) written, first: {export_files[0]}")

        names = cache.get('channel_names') or []
        avg_pe = cache.get('average_per_channel_pe') or []
        avg_sc = cache.get('average_per_channel_sc') or []
        if avg_pe and avg_sc:
            preview = ', '.join(
                f"{names[i] if i < len(names) else i}: H={avg_pe[i]:.4f} C={avg_sc[i]:.4f}"
                for i in range(min(8, len(avg_pe))))
            if len(avg_pe) > 8:
                preview += ', ...'
            lines.append(f"average per channel (first): {preview}")

        self.result_label.setText('\n'.join(lines))
