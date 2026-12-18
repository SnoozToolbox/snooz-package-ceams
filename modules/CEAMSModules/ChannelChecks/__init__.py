"""
@ Valorisation Recherche HSCM, Societe en Commandite – 2026
See the file LICENCE for full license details.
"""
from .ChannelChecks import ChannelChecks
from .ChannelChecksSettingsView import ChannelChecksSettingsView

# Only import ResultsView and UI classes in non-headless mode to avoid matplotlib/Qt dependencies
import config
if not config.HEADLESS_MODE:
    from .ChannelChecksResultsView import ChannelChecksResultsView
    from .Ui_ChannelChecksResultsView import Ui_ChannelChecksResultsView
    from .Ui_ChannelChecksSettingsView import Ui_ChannelChecksSettingsView
else:
    # Create stub classes for headless mode
    ChannelChecksResultsView = None
    Ui_ChannelChecksResultsView = None
    Ui_ChannelChecksSettingsView = None