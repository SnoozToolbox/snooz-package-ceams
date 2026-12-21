#! /usr/bin/env python3
"""
@ Valorisation Recherche HSCM, Societe en Commandite – 2026
See the file LICENCE for full license details.

    FilesStep
    The files of the export on one page: the PSG files of the cohort, the channel dictionary and the output folder.
    The page of the tool Map Channels to Modalities, with the modules of this tool and its own texts: the dictionary
    is the input of ApplyChannelMapping, the output folder the page of FoundationModelExport. The texts of the
    dictionary and of the output files follow the model chosen in the introduction (context MODEL).
"""

from CEAMSTools.ExportPSGForFoundationModels import models
from CEAMSTools.ExportPSGForFoundationModels.FilesStep.Ui_FilesStep import Ui_FilesStep
from CEAMSTools.MapChannelsToModalities.FilesStep.FilesStep import FilesStep as _FilesStep


class FilesStep(_FilesStep):

    # The modules of the tool (ExportPSGForFoundationModels.json): PSGReader, ApplyChannelMapping, FoundationModelExport
    READER_MODULE = "edb49cd7-7162-4cd0-b15d-e2e474daa4de"
    DICTIONARY_MODULE = "a531dbdf-ddff-4760-9ed2-dd5401500916"
    OUTPUT_MODULE = "5123edab-80af-4132-9bb4-1909e85e86ab"
    FORM = Ui_FilesStep

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        # The model of the introduction, already in the context (the introduction comes first) or given later
        self._show_model(self._context_manager.get(models.MODEL) or models.DEFAULT_MODEL)

    def _show_model(self, name):
        label = models.label(name)
        self._default_dictionary = f"the dictionary of {label}"
        self.ui.dictionary_file_lineedit.setPlaceholderText(f"The dictionary of {label}")
        self.output_view.show_model(name)
        self._on_dictionary_changed()

    def on_topic_update(self, topic, message, sender):
        if topic == self._context_manager.topic and message == models.MODEL:
            self._show_model(self._context_manager[models.MODEL])
