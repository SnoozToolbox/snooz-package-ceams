"""
@ Valorisation Recherche HSCM, Societe en Commandite – 2026
See the file LICENCE for full license details.

    The check box "Automatic selection" of the PSGReader settings page, at the right of the title "Montages": one montage
    per recording and all its channels, for a tool that reads a whole cohort without a selection made by the user.

    The option "automatic_selection" of PSGReader sets the check box: "1" ticked, "0" not ticked. A tool without this
    option in its JSON file does not show the check box. A tool can also tick it from its own page:
        psg_reader_settings_view.automatic_selection_checkbox.setChecked(True)

    The rule of the montage (choose_montage) does not need Qt.
"""
import os
import re

OPTION = "automatic_selection"
# The title line "Montages" is as high as the titles "PSG files" and "Channels" when it has the check box. Over 28 pixels
# the toolbox also puts the "?" of the tooltip after the text of the check box and not in front of it.
CHECKBOX_HEIGHT = 29

NATUS_EXTENSIONS = (".eeg",)
STELLATE_EXTENSIONS = (".sts", ".sig")

# One ear against the other (A2-A1, M2-M1): the whole montage is referenced to one ear
_EAR_TO_EAR = re.compile(r"\s*(?:EEG\s+)?(?:A1\s*-\s*A2|A2\s*-\s*A1|M1\s*-\s*M2|M2\s*-\s*M1)\s*", re.IGNORECASE)


def choose_montage(filename, channels_of_montages):
    """ The montage to read in a recording. The rule comes from the sleep technicians and is about the EEG reference.

        One montage only   this montage, for every format
        EDF                the first montage
        NATUS              the second montage: the first one holds the raw inputs of the amplifier
        Stellate           the first montage, or the second one when the first has the channel A2-A1 or M2-M1

    Parameters
    ----------
        filename: str
            The recording: its extension gives the format.
        channels_of_montages: list of list of str
            The names of the channels of each montage, in the order of the file.

    Returns
    -------
        int, the position of the montage in the list, or None without any montage
    """
    if len(channels_of_montages) == 0:
        return None
    if len(channels_of_montages) == 1:
        return 0
    extension = os.path.splitext(filename)[1].lower()
    if extension in NATUS_EXTENSIONS:
        return 1
    if extension in STELLATE_EXTENSIONS and any(_EAR_TO_EAR.fullmatch(name) for name in channels_of_montages[0]):
        return 1
    return 0


def select_in_tables(montages, channels):
    """ The tables of the page with the montage of each recording and all its channels ticked, the others unticked.

    Parameters
    ----------
        montages: pandas.DataFrame
            The montages table ("Use", "Montage", "Filename", "Channels" with the names separated by commas).
        channels: pandas.DataFrame
            The channels table ("Use", "Channel", "Montage", "Filename").

    Returns
    -------
        montages, channels: pandas.DataFrame, new tables
    """
    selected = {}
    for filename, rows in montages.groupby("Filename", sort=False):
        position = choose_montage(filename, [names.split(",") for names in rows["Channels"]])
        selected[filename] = rows["Montage"].iloc[position]
    return tuple(table.assign(Use=[selected.get(filename) == montage
                                   for filename, montage in zip(table["Filename"], table["Montage"])])
                 for table in (montages, channels))


class AutomaticSelection:
    """ The check box of the PSGReader settings page (automatic_selection_checkbox of the form).

        When it is ticked, the recordings of the list are selected at once, then each recording when it is added. The
        user can still change the selection. Unticking it keeps the selection.
    """
    def __init__(self, view, options):
        self._view = view
        self._options = options if options is not None else {}
        checkbox = view.automatic_selection_checkbox
        with_selection = self._options.get("file_selection_only", {}).get("value") != "1"
        self._available = OPTION in self._options and with_selection
        checkbox.setVisible(self._available)
        if self._available:
            checkbox.setMinimumHeight(CHECKBOX_HEIGHT)
        else:
            checkbox.setToolTip("")  # otherwise its "?" is still drawn on the page
        checkbox.setChecked(self._available and str(self._options[OPTION]["value"]) == "1")
        checkbox.toggled.connect(self._on_toggled)

    def is_on(self):
        return self._view.automatic_selection_checkbox.isChecked()

    def choose(self, filename, channels_of_montages):
        """ The position of the montage to tick in a recording being added, None when the user selects it. """
        return choose_montage(filename, channels_of_montages) if self.is_on() else None

    def save(self):
        """ Keep the check box in the option of the module, saved with the tool. """
        if self._available:
            self._options[OPTION]["value"] = "1" if self.is_on() else "0"

    def _on_toggled(self, checked):
        if not checked:
            return
        view = self._view
        montages, channels = view.montages_table_model, view.channels_table_model
        montages._data, channels._data = select_in_tables(montages.get_data(), channels.get_data())
        view.refresh_montage_and_channel_tables()
        view.update_selection_counts()
