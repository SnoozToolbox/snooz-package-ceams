"""
@ Valorisation Recherche HSCM, Societe en Commandite – 2025
See the file LICENCE for full license details.
"""
from .ChannelDictionaryWriter import ChannelDictionaryWriter
from .ChannelDictionaryWriterSettingsView import ChannelDictionaryWriterSettingsView

# Only import ResultsView and UI classes in non-headless mode to avoid matplotlib/Qt dependencies
import config
if not config.HEADLESS_MODE:
    from .ChannelDictionaryWriterResultsView import ChannelDictionaryWriterResultsView
    from .Ui_ChannelDictionaryWriterResultsView import Ui_ChannelDictionaryWriterResultsView
    from .Ui_ChannelDictionaryWriterSettingsView import Ui_ChannelDictionaryWriterSettingsView
else:
    # Create stub classes for headless mode
    ChannelDictionaryWriterResultsView = None
    Ui_ChannelDictionaryWriterResultsView = None
    Ui_ChannelDictionaryWriterSettingsView = None