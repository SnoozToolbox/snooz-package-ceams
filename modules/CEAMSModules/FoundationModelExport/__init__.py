"""
@ Valorisation Recherche HSCM, Societe en Commandite – 2026
See the file LICENCE for full license details.
"""
from .FoundationModelExport import FoundationModelExport
from .FoundationModelExportSettingsView import FoundationModelExportSettingsView

# Only import ResultsView and UI classes in non-headless mode to avoid matplotlib/Qt dependencies
import config
if not config.HEADLESS_MODE:
    from .FoundationModelExportResultsView import FoundationModelExportResultsView
    from .Ui_FoundationModelExportResultsView import Ui_FoundationModelExportResultsView
    from .Ui_FoundationModelExportSettingsView import Ui_FoundationModelExportSettingsView
else:
    # Create stub classes for headless mode
    FoundationModelExportResultsView = None
    Ui_FoundationModelExportResultsView = None
    Ui_FoundationModelExportSettingsView = None