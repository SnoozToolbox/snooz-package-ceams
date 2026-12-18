#! /usr/bin/env python3
"""
@ Valorisation Recherche HSCM, Societe en Commandite – 2026
See the file LICENCE for full license details.

    InputFiles
    The PSG files of the cohort. The check box "Automatic selection" of PSGReader is ticked by the tool (option
    automatic_selection of the tool JSON file): one montage and all its channels are selected in each recording, so the
    lists of the montages and channels are hidden. The page "Channel Names" reads the names of the selected channels.
"""

from CEAMSTools.PowerSpectralAnalysis.InputFilesStep.InputFilesStep import InputFilesStep


class InputFiles(InputFilesStep):

    # Overwrite the default values of the base class
    # (really important to keep :
    #   context_files_view      = "input_files_settings_view")

    psg_reader_identifier   = "4f8728e1-439e-45d2-8d56-e7ea316ae34b"
    valid_stage_mandatory   = False     # The tool reads the names of the channels only
    valid_selected_chan     = True      # Each recording needs its selected channels
    valid_single_chan       = False

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        view = getattr(self, "my_PsgReaderSettingsView", None)
        if view is not None:
            view.automatic_selection_checkbox.setChecked(True)
            view.frame_montages.setVisible(False)
            view.frame_channels.setVisible(False)
