"""
@ Valorisation Recherche HSCM, Societe en Commandite – 2025
See the file LICENCE for full license details.
"""
from .StatisticalComplexity import StatisticalComplexity
from .StatisticalComplexitySettingsView import StatisticalComplexitySettingsView

# Only import ResultsView and UI classes in non-headless mode to avoid matplotlib/Qt dependencies
import config
if not config.HEADLESS_MODE:
    from .StatisticalComplexityResultsView import StatisticalComplexityResultsView
    from .Ui_StatisticalComplexityResultsView import Ui_StatisticalComplexityResultsView
    from .Ui_StatisticalComplexitySettingsView import Ui_StatisticalComplexitySettingsView
else:
    # Create stub classes for headless mode
    StatisticalComplexityResultsView = None
    Ui_StatisticalComplexityResultsView = None
    Ui_StatisticalComplexitySettingsView = None