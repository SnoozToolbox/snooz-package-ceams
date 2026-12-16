"""Configure the hour and cycle columns in the artifact cohort report."""

import ast

from qtpy import QtWidgets

from CEAMSTools.SpindleDetectionA7.HoursCyclesStep.Ui_HoursCyclesStep import Ui_HoursCyclesStep
from commons.BaseStepView import BaseStepView


REPORT_CYCLE_LIMIT_TOPIC = 'd960b844-0e61-4c0a-a583-65fa1d716377.get_report_cycle_limit'


class HoursCyclesStep(BaseStepView, Ui_HoursCyclesStep, QtWidgets.QWidget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.setupUi(self)
        self.subtitle_label.setText(
            "Choose the maximum number of sleep cycles and clock hours with "
            "separate columns in the cohort report."
        )
        self.limits_help_label.setText(
            "Later cycles and hours remain included in the overall totals."
        )
        self.spinBox_hours.setValue(9)
        self._constants_topic = 'd960b844-0e61-4c0a-a583-65fa1d716377.report_constants'
        self.report_constants = None
        self._pub_sub_manager.subscribe(self, REPORT_CYCLE_LIMIT_TOPIC)

    def on_topic_update(self, topic, message, sender):
        if topic == REPORT_CYCLE_LIMIT_TOPIC:
            sender.on_topic_response(topic, self.spinBox_cycles.value(), self)
        else:
            super().on_topic_update(topic, message, sender)

    def load_settings(self):
        self._pub_sub_manager.publish(self, self._constants_topic, 'ping')

    def on_topic_response(self, topic, message, sender):
        if topic != self._constants_topic:
            return
        if isinstance(message, str):
            message = ast.literal_eval(message)
        if not isinstance(message, dict):
            raise ValueError('Artifact report constants must be a dictionary.')
        values = []
        for key, spinbox in (
            ('N_HOURS', self.spinBox_hours),
            ('N_CYCLES', self.spinBox_cycles),
        ):
            value = float(message[key])
            if not value.is_integer() or value < spinbox.minimum():
                raise ValueError(f'{key} must be a positive integer.')
            values.append(int(value))
        self.report_constants = message.copy()
        self.spinBox_hours.setMaximum(max(self.spinBox_hours.maximum(), values[0]))
        self.spinBox_cycles.setMaximum(max(self.spinBox_cycles.maximum(), values[1]))
        self.spinBox_hours.setValue(values[0])
        self.spinBox_cycles.setValue(values[1])

    def on_apply_settings(self):
        if self.report_constants is None:
            raise RuntimeError('Artifact report constants have not been loaded.')
        self.report_constants['N_HOURS'] = self.spinBox_hours.value()
        self.report_constants['N_CYCLES'] = self.spinBox_cycles.value()
        self._pub_sub_manager.publish(self, self._constants_topic, self.report_constants.copy())

    def on_validate_settings(self):
        return True
