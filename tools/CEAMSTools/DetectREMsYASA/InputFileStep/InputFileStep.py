#! /usr/bin/env python3
"""
    InputFilesStep
    Step to select the input files for the REMs detection.
    It inherits from InputFilesStep and is used to select the input files for the REMs detection.
"""

from CEAMSTools.PowerSpectralAnalysis.InputFilesStep.InputFilesStep import InputFilesStep
from CEAMSTools.DetectREMsYASA.DetectorStep.DetectorStep import DetectorStep


class InputFileStep( InputFilesStep):

    # Overwrite the default values of the base class 
    # (really important to keep :
    #   context_files_view      = "input_files_settings_view")
    psg_reader_identifier = "c3e6adf4-0698-4655-b2a5-e0cf102bf224"
    valid_stage_mandatory = False    # To verify that all recordings have valid sleep stages
    valid_selected_chan   = True    # To verify if at least one channel is selected
    valid_single_chan     = False   # To verify if only one chan is selected for each file

    """
        InputFileStep
        Class to send messages between step-by-step interface and plugins.
        The goal is to inform PSGReader of the files to open and propagate the events included in the files.
    """
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        # init UI
        self.setupUi(self)
        self._follow_detection_mode()

    def _follow_detection_mode(self):
        """ The sleep stages are needed only for a scored detection ("Scored" in the step of the detector,
            the detection in the REM sleep stage). The marks of the files and the check of the annotations
            at "Run" follow the choice. """
        settings_view = getattr(self, 'my_PsgReaderSettingsView', None)
        if settings_view is not None:
            scored = self._context_manager.get(DetectorStep.context_REM_Report_selection, 1) == 1
            settings_view.set_sleep_stages_needed(scored)

    def on_topic_update(self, topic, message, sender):
        # The step of the detector tells the choice "Scored" or "Unscored" through the context
        if topic == self._context_manager.topic and message == DetectorStep.context_REM_Report_selection:
            self._follow_detection_mode()
