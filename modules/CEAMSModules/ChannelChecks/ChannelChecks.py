"""
@ Valorisation Recherche HSCM, Societe en Commandite – 2026
See the file LICENCE for full license details.

    ChannelChecks
    Checks the channels of a recording before they are used. The decisions of the artifact detections come
    first: a channel with an exclusion marker (art_snooz_channel of Detect Artifacts) is excluded. Then the
    sections of a discontinuous recording (the short gaps filled, after a longer gap only the longest part
    kept), the missing values (the short runs filled), the flat
    parts and the clipping of the channels that no artifact detection analysed, the sample rates and, for EDF
    files, the header. The checks are in channel_checks.py.
"""
import pandas as pd

from flowpipe import SciNode, InputPlug, OutputPlug
from commons.NodeInputException import NodeInputException
from commons.NodeRuntimeException import NodeRuntimeException

from CEAMSModules.ChannelChecks.channel_checks import ParameterError, check_recording, read_parameters, \
    EXCLUDED, WARNING

DEBUG = False

class ChannelChecks(SciNode):
    """
    Checks the channels of a recording before they are used.

    Parameters
    ----------
        filename: str
            The recording (its header is read when it is an EDF file).
        signals: list of SignalModel
            The channels, as read by PSGReader (several sections per channel for a discontinuous recording).
        events: pandas.DataFrame
            The events of the recording: the exclusion markers and the events of the artifact detections.
        parameters: dict or its text
            The thresholds of the checks (channel_checks.DEFAULTS), empty for the defaults.

    Returns
    -------
        signals: list of SignalModel
            One signal per channel, the sections merged, the short gaps and runs of missing values filled. After
            a longer gap, only the longest part of the recording. Every channel is kept, the excluded ones too:
            the "checks" tell which ones to use.
        checks: pandas.DataFrame
            One row per channel (status usable, warning or excluded, reason codes, message, measures) and one
            row per issue of the file (level "file").
    """
    def __init__(self, **kwargs):
        """ Initialize module ChannelChecks """
        super().__init__(**kwargs)
        if DEBUG: print('ChannelChecks.__init__')

        # Input plugs
        InputPlug('filename',self)
        InputPlug('signals',self)
        InputPlug('events',self)
        InputPlug('parameters',self)

        # Output plugs
        OutputPlug('signals',self)
        OutputPlug('checks',self)

        self._is_master = False

    def compute(self, filename, signals, events, parameters):
        """
        Checks the channels of one recording.

        Parameters
        ----------
            filename: str
            signals: list of SignalModel
            events: pandas.DataFrame or empty
            parameters: dict, its text or empty

        Returns
        -------
            signals: list of SignalModel
            checks: pandas.DataFrame

        Raises
        ------
            NodeInputException
                If an input has the wrong type or a setting cannot be used.
            NodeRuntimeException
                If the recording has no channel to check.
        """
        if DEBUG: print('ChannelChecks.compute')

        if not isinstance(signals, list):
            raise NodeInputException(self.identifier, "signals",
                f"ChannelChecks input of wrong type. Expected: <class 'list'> received: {type(signals)}")
        if len(signals) == 0:
            raise NodeRuntimeException(self.identifier, "signals",
                f"ChannelChecks has no channel to check in {filename}.",
                hint="Select at least one channel of the recording in the list of the files.")
        try:
            read_parameters(parameters)
        except ParameterError as error:
            raise NodeInputException(self.identifier, "parameters", f"ChannelChecks {error}",
                hint="Check the thresholds in the settings of \"Channel Checks\".") from None
        if not isinstance(events, pd.DataFrame):
            events = None

        checked_channels, checks = check_recording(signals, parameters, filename, events)

        output_signals = []
        for checked in checked_channels:
            first = checked.segments[0]
            if not checked.changed and len(checked.segments) == 1:
                output_signals.append(first)  # Unchanged: the same signal, no copy
                continue
            signal = first.clone(clone_samples=False)
            signal.samples = checked.samples
            signal.start_time = checked.start_time
            signal.duration = len(checked.samples) / checked.sample_rate
            signal.end_time = signal.start_time + signal.duration
            signal.is_modified = True
            output_signals.append(signal)

        channel_rows = checks[checks["level"] == "channel"]
        excluded = int((channel_rows["status"] == EXCLUDED).sum())
        warned = int((channel_rows["status"] == WARNING).sum())
        file_issues = checks[(checks["level"] == "file") & (checks["reason_codes"] != "")]
        summary = f"{len(channel_rows)} channels checked: {len(channel_rows) - excluded - warned} usable, " \
                  f"{warned} with warnings, {excluded} excluded."
        if len(file_issues):
            summary += " " + " ".join(file_issues["message"])
        self._log_manager.log(self.identifier, summary)
        for _, row in channel_rows[channel_rows["status"] != "usable"].iterrows():
            self._log_manager.log(self.identifier, f"{row['channel']}: {row['status']}. {row['message']}")

        # The table of the last recording, for the results view
        self._cache_manager.write_mem_cache(self.identifier, {"filename": filename, "checks": checks})

        return {
            'signals': output_signals,
            'checks': checks
        }
