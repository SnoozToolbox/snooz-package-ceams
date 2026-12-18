# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'Ui_FoundationModelExportSettingsView.ui'
##
## Created by: Qt User Interface Compiler version 6.8.2
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QFrame, QGridLayout, QHBoxLayout,
    QLabel, QLineEdit, QSizePolicy, QSpacerItem,
    QVBoxLayout, QWidget)
import themes_rc

class Ui_FoundationModelExportSettingsView(object):
    def setupUi(self, FoundationModelExportSettingsView):
        if not FoundationModelExportSettingsView.objectName():
            FoundationModelExportSettingsView.setObjectName(u"FoundationModelExportSettingsView")
        FoundationModelExportSettingsView.resize(711, 333)
        self.verticalLayout = QVBoxLayout(FoundationModelExportSettingsView)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(19, 12, 19, 12)
        self.content_row = QHBoxLayout()
        self.content_row.setObjectName(u"content_row")
        self.content_widget = QWidget(FoundationModelExportSettingsView)
        self.content_widget.setObjectName(u"content_widget")
        self.content_widget.setMaximumSize(QSize(800, 16777215))
        self.content_layout = QVBoxLayout(self.content_widget)
        self.content_layout.setSpacing(16)
        self.content_layout.setObjectName(u"content_layout")
        self.content_layout.setContentsMargins(0, 0, 0, 0)
        self.settings_card = QFrame(self.content_widget)
        self.settings_card.setObjectName(u"settings_card")
        self.settings_card.setFrameShape(QFrame.Shape.StyledPanel)
        self.settings_card.setFrameShadow(QFrame.Shadow.Raised)
        self.settings_card_layout = QVBoxLayout(self.settings_card)
        self.settings_card_layout.setSpacing(10)
        self.settings_card_layout.setObjectName(u"settings_card_layout")
        self.settings_card_layout.setContentsMargins(10, 10, 10, 10)
        self.settings_title_label = QLabel(self.settings_card)
        self.settings_title_label.setObjectName(u"settings_title_label")
        font = QFont()
        font.setBold(True)
        self.settings_title_label.setFont(font)

        self.settings_card_layout.addWidget(self.settings_title_label)

        self.settings_grid = QGridLayout()
        self.settings_grid.setObjectName(u"settings_grid")
        self.settings_grid.setHorizontalSpacing(12)
        self.settings_grid.setVerticalSpacing(10)
        self.filename_label = QLabel(self.settings_card)
        self.filename_label.setObjectName(u"filename_label")

        self.settings_grid.addWidget(self.filename_label, 0, 0, 1, 1)

        self.filename_lineedit = QLineEdit(self.settings_card)
        self.filename_lineedit.setObjectName(u"filename_lineedit")

        self.settings_grid.addWidget(self.filename_lineedit, 0, 1, 1, 1)

        self.signals_label = QLabel(self.settings_card)
        self.signals_label.setObjectName(u"signals_label")

        self.settings_grid.addWidget(self.signals_label, 1, 0, 1, 1)

        self.signals_lineedit = QLineEdit(self.settings_card)
        self.signals_lineedit.setObjectName(u"signals_lineedit")

        self.settings_grid.addWidget(self.signals_lineedit, 1, 1, 1, 1)

        self.sleep_stages_label = QLabel(self.settings_card)
        self.sleep_stages_label.setObjectName(u"sleep_stages_label")

        self.settings_grid.addWidget(self.sleep_stages_label, 2, 0, 1, 1)

        self.sleep_stages_lineedit = QLineEdit(self.settings_card)
        self.sleep_stages_lineedit.setObjectName(u"sleep_stages_lineedit")

        self.settings_grid.addWidget(self.sleep_stages_lineedit, 2, 1, 1, 1)

        self.events_label = QLabel(self.settings_card)
        self.events_label.setObjectName(u"events_label")

        self.settings_grid.addWidget(self.events_label, 3, 0, 1, 1)

        self.events_lineedit = QLineEdit(self.settings_card)
        self.events_lineedit.setObjectName(u"events_lineedit")

        self.settings_grid.addWidget(self.events_lineedit, 3, 1, 1, 1)

        self.options_label = QLabel(self.settings_card)
        self.options_label.setObjectName(u"options_label")

        self.settings_grid.addWidget(self.options_label, 5, 0, 1, 1)

        self.options_lineedit = QLineEdit(self.settings_card)
        self.options_lineedit.setObjectName(u"options_lineedit")

        self.settings_grid.addWidget(self.options_lineedit, 5, 1, 1, 1)

        self.output_dir_label = QLabel(self.settings_card)
        self.output_dir_label.setObjectName(u"output_dir_label")

        self.settings_grid.addWidget(self.output_dir_label, 6, 0, 1, 1)

        self.output_dir_lineedit = QLineEdit(self.settings_card)
        self.output_dir_lineedit.setObjectName(u"output_dir_lineedit")

        self.settings_grid.addWidget(self.output_dir_lineedit, 6, 1, 1, 1)

        self.target_model_label = QLabel(self.settings_card)
        self.target_model_label.setObjectName(u"target_model_label")

        self.settings_grid.addWidget(self.target_model_label, 7, 0, 1, 1)

        self.target_model_lineedit = QLineEdit(self.settings_card)
        self.target_model_lineedit.setObjectName(u"target_model_lineedit")

        self.settings_grid.addWidget(self.target_model_lineedit, 7, 1, 1, 1)

        self.settings_grid.setColumnStretch(1, 1)

        self.settings_card_layout.addLayout(self.settings_grid)


        self.content_layout.addWidget(self.settings_card)


        self.content_row.addWidget(self.content_widget)

        self.content_spacer = QSpacerItem(0, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.content_row.addItem(self.content_spacer)

        self.content_row.setStretch(0, 1)

        self.verticalLayout.addLayout(self.content_row)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer)


        self.retranslateUi(FoundationModelExportSettingsView)

        QMetaObject.connectSlotsByName(FoundationModelExportSettingsView)
    # setupUi

    def retranslateUi(self, FoundationModelExportSettingsView):
        FoundationModelExportSettingsView.setWindowTitle(QCoreApplication.translate("FoundationModelExportSettingsView", u"Form", None))
        self.settings_title_label.setText(QCoreApplication.translate("FoundationModelExportSettingsView", u"Foundation Model Export settings", None))
        self.filename_label.setText(QCoreApplication.translate("FoundationModelExportSettingsView", u"filename", None))
        self.signals_label.setText(QCoreApplication.translate("FoundationModelExportSettingsView", u"signals", None))
        self.sleep_stages_label.setText(QCoreApplication.translate("FoundationModelExportSettingsView", u"sleep_stages", None))
        self.events_label.setText(QCoreApplication.translate("FoundationModelExportSettingsView", u"events", None))
        self.options_label.setText(QCoreApplication.translate("FoundationModelExportSettingsView", u"options", None))
        self.output_dir_label.setText(QCoreApplication.translate("FoundationModelExportSettingsView", u"output_dir", None))
        self.target_model_label.setText(QCoreApplication.translate("FoundationModelExportSettingsView", u"target_model", None))
    # retranslateUi

