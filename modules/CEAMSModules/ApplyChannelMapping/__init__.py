"""
@ Valorisation Recherche HSCM, Societe en Commandite – 2026
See the file LICENCE for full license details.
"""
from .ApplyChannelMapping import ApplyChannelMapping
from .ApplyChannelMappingSettingsView import ApplyChannelMappingSettingsView

# Only import ResultsView and UI classes in non-headless mode to avoid matplotlib/Qt dependencies
import config
if not config.HEADLESS_MODE:
    from .ApplyChannelMappingResultsView import ApplyChannelMappingResultsView
    from .Ui_ApplyChannelMappingResultsView import Ui_ApplyChannelMappingResultsView
    from .Ui_ApplyChannelMappingSettingsView import Ui_ApplyChannelMappingSettingsView
else:
    # Create stub classes for headless mode
    ApplyChannelMappingResultsView = None
    Ui_ApplyChannelMappingResultsView = None
    Ui_ApplyChannelMappingSettingsView = None