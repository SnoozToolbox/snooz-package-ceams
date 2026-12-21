#! /usr/bin/env python3
"""
@ Valorisation Recherche HSCM, Societe en Commandite – 2026
See the file LICENCE for full license details.

    IntroStep
    The introduction of the tool Export PSG for Foundation Models: what it writes, its steps, the accepted files, the
    foundation model to export for, and what the export does with the signals (missing values, gaps).
    The model chosen is told to the other steps (context MODEL) and sets the modules that depend on it: the target of
    FoundationModelExport and the rate and method of Resample.
"""

from qtpy import QtWidgets

from CEAMSTools.ExportPSGForFoundationModels import models
from CEAMSTools.ExportPSGForFoundationModels.IntroStep.Ui_IntroStep import Ui_IntroStep
from commons.BaseStepView import BaseStepView


class IntroStep(BaseStepView, Ui_IntroStep, QtWidgets.QWidget):
    """
        IntroStep: the introduction of the tool and the choice of the foundation model.
    """
    # The modules of the tool (ExportPSGForFoundationModels.json) that depend on the model
    EXPORT_MODULE = "5123edab-80af-4132-9bb4-1909e85e86ab"
    RESAMPLE_MODULE = "fcbd011e-d604-4edb-9241-fd81e2132374"

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        # init UI
        self.setupUi(self)
        for name, label in models.models():
            self.model_combobox.addItem(label, name)
        self.model_combobox.setSizeAdjustPolicy(QtWidgets.QComboBox.AdjustToContents)
        # The reference of a model opens in the browser
        self.about_model_label.setOpenExternalLinks(True)

        self._target_topic = f"{self.EXPORT_MODULE}.target_model"
        self._pub_sub_manager.subscribe(self, self._target_topic)
        self.model_combobox.currentIndexChanged.connect(self._on_model_changed)
        self._on_model_changed()

    def model(self):
        """ The name of the model chosen (a key of the profiles of FoundationModelExport). """
        return self.model_combobox.currentData()

    def _on_model_changed(self):
        """ The description of the model, its details on demand, and the model told to the other steps. """
        name = self.model()
        label = models.label(name)
        self.model_description_label.setText(models.description(name))
        about = models.about(name)
        self.about_model_show_button.setText(f"› About {label}")
        self.about_model_hide_button.setText(f"⌄ About {label}")
        self.about_model_label.setText(about)
        # A model without details: no link, and its details closed (isHidden, since the page may not be shown yet)
        if not about:
            self.about_model_widget.setVisible(False)
        opened = not self.about_model_widget.isHidden()
        self.about_model_show_button.setVisible(bool(about) and not opened)
        self.about_model_hide_button.setVisible(bool(about) and opened)
        if self._context_manager.get(models.MODEL) != name:
            self._context_manager[models.MODEL] = name

    def load_settings(self):
        self._pub_sub_manager.publish(self, self._target_topic, 'ping')

    def on_topic_update(self, topic, message, sender):
        pass

    def on_topic_response(self, topic, message, sender):
        if topic == self._target_topic:
            # A model of a workspace that this version does not know: the default one
            index = self.model_combobox.findData(message if isinstance(message, str) else models.DEFAULT_MODEL)
            self.model_combobox.setCurrentIndex(max(index, 0))
            self._on_model_changed()

    def on_validate_settings(self):
        return True

    def on_apply_settings(self):
        name = self.model()
        self._pub_sub_manager.publish(self, self._target_topic, name)
        for key, value in models.resample_settings(name).items():
            self._pub_sub_manager.publish(self, f"{self.RESAMPLE_MODULE}.{key}", value)

    def __del__(self):
        if self._pub_sub_manager is not None:
            self._pub_sub_manager.unsubscribe(self, self._target_topic)
