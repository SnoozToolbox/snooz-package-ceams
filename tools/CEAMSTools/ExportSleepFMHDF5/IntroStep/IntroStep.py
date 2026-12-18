#! /usr/bin/env python3
"""
@ Valorisation Recherche HSCM, Societe en Commandite – 2026
See the file LICENCE for full license details.

    IntroStep
    The introduction of the tool Export to SleepFM HDF5: what it writes, its steps, the accepted files and what the
    export does with the signals (missing values, gaps, windows, resampling).
"""

from qtpy import QtWidgets

from CEAMSTools.ExportSleepFMHDF5.IntroStep.Ui_IntroStep import Ui_IntroStep
from commons.BaseStepView import BaseStepView


class IntroStep(BaseStepView, Ui_IntroStep, QtWidgets.QWidget):
    """
        IntroStep: the introduction of the tool, no setting.
    """
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        # init UI
        self.setupUi(self)

    def load_settings(self):
        pass

    def on_topic_update(self, topic, message, sender):
        pass

    def on_topic_response(self, topic, message, sender):
        pass

    def on_apply_settings(self):
        pass

    def on_validate_settings(self):
        return True
