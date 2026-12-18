#! /usr/bin/env python3
"""
@ Valorisation Recherche HSCM, Societe en Commandite – 2026
See the file LICENCE for full license details.

    FilesStep
    The files of the export on one page: the PSG files of the cohort, the channel dictionary and the output folder of
    the HDF5 files. The page of the tool Map Channels to Modalities, with the modules of this tool and its own texts:
    the dictionary is the input of ApplyChannelMapping, the output folder the page of FoundationModelExport.
"""

from CEAMSTools.ExportSleepFMHDF5.FilesStep.Ui_FilesStep import Ui_FilesStep
from CEAMSTools.MapChannelsToModalities.FilesStep.FilesStep import FilesStep as _FilesStep


class FilesStep(_FilesStep):

    # The modules of the tool (ExportSleepFMHDF5.json): PSGReader, ApplyChannelMapping, FoundationModelExport
    READER_MODULE = "edb49cd7-7162-4cd0-b15d-e2e474daa4de"
    DICTIONARY_MODULE = "a531dbdf-ddff-4760-9ed2-dd5401500916"
    OUTPUT_MODULE = "5123edab-80af-4132-9bb4-1909e85e86ab"
    FORM = Ui_FilesStep
