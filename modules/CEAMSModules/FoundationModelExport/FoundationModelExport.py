"""
@ Valorisation Recherche HSCM, Societe en Commandite – 2026
See the file LICENCE for full license details.

    FoundationModelExport
    Writes the file of one recording for a foundation model (SleepFM-1: one HDF5 file, one dataset per channel),
    checks it with the loading rules of the model, and keeps the files of the cohort up to date in the output
    folder: channel_groups.json (the channel names of the exported files, by modality), export_log.tsv (one row per
    recording) and export_exclusions.tsv (one row per recording or channel left out, with its reason code).
    The signals come from ApplyChannelMapping, then Resample and RescaleSignal (the rate and the standardization of
    the model). The work is done in fm_core/export.py.
"""
import json
import os

import pandas as pd
from flowpipe import SciNode, InputPlug, OutputPlug
from commons.NodeInputException import NodeInputException
from commons.NodeRuntimeException import NodeRuntimeException

from CEAMSModules.FoundationModelExport.fm_core.constants import EXCLUSIONS_FILENAME, LOG_FILENAME, \
    STATUS_EXCLUDED
from CEAMSModules.FoundationModelExport.fm_core.export import ChannelGroupsError, ExportInputError, \
    export_recording
from CEAMSModules.FoundationModelExport.fm_core.targets import UnknownTargetError, get_profile
from CEAMSModules.FoundationModelExport.fm_core.writer import WriteError

DEBUG = False

# The target model when the input target_model is empty
DEFAULT_TARGET = "sleepfm1"

# What to do when a recording is not exported, by reason code (the codes of a missing modality start the same way)
_HINTS = {
    "MISSING_MODALITY_": "A modality needs at least one usable channel. Add its channel names to the channel "
                         "dictionary with the tool \"Map Channels to Modalities\", or keep a channel you left out.",
    "TOO_SHORT": "The recording is too short for the model.",
    "CHANNEL_GROUP_CONFLICT": "Choose another output folder, or the channel dictionary of the earlier exports.",
}


def _module_version():
    """ The version of the module in the list of the modules of the package (CEAMSModules.json). """
    path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "CEAMSModules.json")
    try:
        with open(path, encoding="utf-8") as file:
            items = json.load(file).get("items", [])
        return next(item["item_version"] for item in items if item.get("item_name") == "FoundationModelExport")
    except (OSError, ValueError, StopIteration, KeyError, AttributeError):
        return ""


class FoundationModelExport(SciNode):
    """
    Writes the file of one recording for a foundation model.

    Parameters
    ----------
        filename: str
            The PSG file of the recording (its name gives the study ID).
        signals: list of SignalModel
            The channels to write, at the rate of the model and standardized.
        checks: pandas.DataFrame
            The checks of ChannelChecks (problems of the recording and of its channels).
        mapping: pandas.DataFrame
            The mapping of ApplyChannelMapping (the modality of each channel, the channels left out).
        output_folder: str
            The folder of the files of the cohort.
        target_model: str
            The name of the target model (empty: SleepFM-1).

    Returns
    -------
        report: pandas.DataFrame
            The row of the recording in export_log.tsv.
    """
    def __init__(self, **kwargs):
        """ Initialize module FoundationModelExport """
        super().__init__(**kwargs)
        if DEBUG: print('FoundationModelExport.__init__')

        # Input plugs
        InputPlug('filename',self)
        InputPlug('signals',self)
        InputPlug('checks',self)
        InputPlug('mapping',self)
        InputPlug('output_folder',self)
        InputPlug('target_model',self)

        # Output plugs
        OutputPlug('report',self)

        self._is_master = False

    def compute(self, filename, signals, checks, mapping, output_folder, target_model):
        """
        Writes the file of one recording and updates the files of the cohort.

        Parameters
        ----------
            filename: str
            signals: list of SignalModel
            checks: pandas.DataFrame or empty
            mapping: pandas.DataFrame
            output_folder: str
            target_model: str or empty

        Returns
        -------
            report: pandas.DataFrame

        Raises
        ------
            NodeInputException
                If an input is missing or has the wrong type, or the signals are not ready for the model (a
                mistake in the process): the run stops.
            NodeRuntimeException
                If the recording is not exported (the reason is in the log), or a file cannot be written: the
                run goes on with the next recording.
        """
        if DEBUG: print('FoundationModelExport.compute')

        if not isinstance(filename, str) or not filename:
            raise NodeInputException(self.identifier, "filename", "FoundationModelExport has no PSG file.")
        if not isinstance(signals, list):
            raise NodeInputException(self.identifier, "signals",
                f"FoundationModelExport input of wrong type. Expected: <class 'list'> received: {type(signals)}")
        if not hasattr(mapping, "columns") or not {"level", "name", "modality", "status"}.issubset(mapping.columns):
            raise NodeInputException(self.identifier, "mapping", "FoundationModelExport has no channel mapping.",
                hint="Connect the output \"mapping\" of \"Apply Channel Mapping\" to the input \"mapping\".")
        folder = output_folder.strip() if isinstance(output_folder, str) else ""
        if not folder:
            raise NodeInputException(self.identifier, "output_folder", "FoundationModelExport has no output folder.",
                hint="Choose the output folder in \"Files\".")
        if not os.path.isdir(folder):
            raise NodeInputException(self.identifier, "output_folder",
                f"FoundationModelExport cannot find the output folder {folder}.",
                hint="Choose an existing folder in \"Files\", or check that its drive is connected.")
        try:
            profile = get_profile(target_model.strip() if isinstance(target_model, str) and target_model.strip()
                                  else DEFAULT_TARGET)
        except UnknownTargetError as error:
            raise NodeInputException(self.identifier, "target_model", f"FoundationModelExport {error}") from None

        try:
            result = export_recording(filename, signals, checks, mapping, profile, folder,
                                      f"FoundationModelExport {_module_version()}".strip())
        except ExportInputError as error:
            raise NodeInputException(self.identifier, "signals", f"FoundationModelExport {error}",
                hint=f"Put \"Resample\" (\"Linear interpolation\", {profile.target_fs:g} Hz) and \"RescaleSignal\" "
                     "(\"Standardization\") between \"Apply Channel Mapping\" and \"Foundation Model "
                     "Export\".") from None
        except ChannelGroupsError as error:
            raise NodeInputException(self.identifier, "output_folder", f"FoundationModelExport {error}",
                hint=f"Correct or remove {profile.groups_filename} of the output folder, or choose another output "
                     "folder.") from None
        except (OSError, WriteError) as error:
            raise NodeRuntimeException(self.identifier, "output_folder",
                f"FoundationModelExport could not write the files of {filename}. {error}",
                hint=f"Close {LOG_FILENAME} and {EXCLUSIONS_FILENAME} if they are open in another program, check "
                     "that you can write in the output folder and that the disk is not full, then run the tool "
                     "again.") from None

        self._log(result, profile)
        if result.status == STATUS_EXCLUDED:
            reasons = " ".join(p.sentence() for p in result.exclusions if p.level == "file")
            hint = next((text for code, text in _HINTS.items()
                         if any(p.code.startswith(code) for p in result.exclusions)), None)
            raise NodeRuntimeException(self.identifier, "signals",
                f"FoundationModelExport did not export {filename}. {reasons}",
                hint=(hint + " " if hint else "") + f"The reasons are also in {LOG_FILENAME} and "
                                                    f"{EXCLUSIONS_FILENAME} of the output folder.")
        return {
            'report': pd.DataFrame([result.row])
        }

    def _log(self, result, profile):
        """ One line for the recording, then a line per problem; a line starting with "Warning" is shown with the
            problems of the file. """
        if result.status == STATUS_EXCLUDED:
            self._log_manager.log(self.identifier, f"{result.study_id}: not exported.")
            if result.removed:
                self._log_manager.log(self.identifier, f"Removed {result.removed}, written by an earlier run.")
            return
        counts = ", ".join(f"{modality} {len(names)}" for modality, names in result.groups.items())
        hours = result.duration_s / 3600
        self._log_manager.log(self.identifier, f"{os.path.basename(result.path)} written: {result.windows} windows "
                                               f"({hours:.1f} h), {counts}.")
        renamed = [p.message.split('"')[1] for p in result.notes if p.code == "NAME_CHANGED"]
        if renamed:
            self._log_manager.log(self.identifier, f"{len(renamed)} channel name{'s' if len(renamed) > 1 else ''} "
                                                   f"with \"/\" written with \"-\": {', '.join(renamed)}.")
        for problem in result.exclusions + result.warnings:
            self._log_manager.log(self.identifier, f"Warning: {problem.sentence()}")
