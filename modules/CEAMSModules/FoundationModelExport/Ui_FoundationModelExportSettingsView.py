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
    QLabel, QLineEdit, QPushButton, QSizePolicy,
    QSpacerItem, QVBoxLayout, QWidget)

class Ui_FoundationModelExportSettingsView(object):
    def setupUi(self, FoundationModelExportSettingsView):
        if not FoundationModelExportSettingsView.objectName():
            FoundationModelExportSettingsView.setObjectName(u"FoundationModelExportSettingsView")
        FoundationModelExportSettingsView.resize(900, 700)
        self.verticalLayout = QVBoxLayout(FoundationModelExportSettingsView)
        self.verticalLayout.setSpacing(16)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(19, 12, 19, 12)
        self.content_row = QHBoxLayout()
        self.content_row.setObjectName(u"content_row")
        self.content_row.setContentsMargins(0, 0, 0, 0)
        self.content_widget = QWidget(FoundationModelExportSettingsView)
        self.content_widget.setObjectName(u"content_widget")
        self.content_widget.setMaximumSize(QSize(800, 16777215))
        self.content_layout = QVBoxLayout(self.content_widget)
        self.content_layout.setSpacing(16)
        self.content_layout.setObjectName(u"content_layout")
        self.content_layout.setContentsMargins(0, 0, 0, 0)
        self.output_card = QFrame(self.content_widget)
        self.output_card.setObjectName(u"output_card")
        self.output_card.setFrameShape(QFrame.Shape.StyledPanel)
        self.output_card.setFrameShadow(QFrame.Shadow.Raised)
        self.output_card_layout = QVBoxLayout(self.output_card)
        self.output_card_layout.setSpacing(10)
        self.output_card_layout.setObjectName(u"output_card_layout")
        self.output_card_layout.setContentsMargins(10, 10, 10, 10)
        self.output_title_label = QLabel(self.output_card)
        self.output_title_label.setObjectName(u"output_title_label")
        font = QFont()
        font.setBold(True)
        self.output_title_label.setFont(font)

        self.output_card_layout.addWidget(self.output_title_label)

        self.output_help_label = QLabel(self.output_card)
        self.output_help_label.setObjectName(u"output_help_label")
        self.output_help_label.setWordWrap(True)
        self.output_help_label.setProperty(u"variant", u"help")

        self.output_card_layout.addWidget(self.output_help_label)

        self.output_folder_layout = QHBoxLayout()
        self.output_folder_layout.setSpacing(12)
        self.output_folder_layout.setObjectName(u"output_folder_layout")
        self.output_folder_lineedit = QLineEdit(self.output_card)
        self.output_folder_lineedit.setObjectName(u"output_folder_lineedit")

        self.output_folder_layout.addWidget(self.output_folder_lineedit)

        self.output_folder_button = QPushButton(self.output_card)
        self.output_folder_button.setObjectName(u"output_folder_button")

        self.output_folder_layout.addWidget(self.output_folder_button)


        self.output_card_layout.addLayout(self.output_folder_layout)

        self.output_files_card_layout = QVBoxLayout()
        self.output_files_card_layout.setObjectName(u"output_files_card_layout")
        self.output_files_card_layout.setContentsMargins(0, 6, 0, 0)
        self.output_files_section_layout = QVBoxLayout()
        self.output_files_section_layout.setSpacing(8)
        self.output_files_section_layout.setObjectName(u"output_files_section_layout")
        self.output_files_title_label = QLabel(self.output_card)
        self.output_files_title_label.setObjectName(u"output_files_title_label")
        self.output_files_title_label.setFont(font)

        self.output_files_section_layout.addWidget(self.output_files_title_label)

        self.output_files_grid = QGridLayout()
        self.output_files_grid.setObjectName(u"output_files_grid")
        self.output_files_grid.setHorizontalSpacing(12)
        self.output_files_grid.setVerticalSpacing(12)
        self.output_files_1_frame = QFrame(self.output_card)
        self.output_files_1_frame.setObjectName(u"output_files_1_frame")
        self.output_files_1_frame.setFrameShape(QFrame.Shape.NoFrame)
        self.output_files_1_frame.setProperty(u"variant", u"info")
        self.output_files_1_layout = QHBoxLayout(self.output_files_1_frame)
        self.output_files_1_layout.setObjectName(u"output_files_1_layout")
        self.output_files_1_layout.setContentsMargins(14, 10, 14, 10)
        self.output_files_1_label = QLabel(self.output_files_1_frame)
        self.output_files_1_label.setObjectName(u"output_files_1_label")
        self.output_files_1_label.setTextFormat(Qt.TextFormat.RichText)
        self.output_files_1_label.setWordWrap(True)
        self.output_files_1_label.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignTop)

        self.output_files_1_layout.addWidget(self.output_files_1_label)


        self.output_files_grid.addWidget(self.output_files_1_frame, 0, 0, 1, 1)

        self.output_files_2_frame = QFrame(self.output_card)
        self.output_files_2_frame.setObjectName(u"output_files_2_frame")
        self.output_files_2_frame.setFrameShape(QFrame.Shape.NoFrame)
        self.output_files_2_frame.setProperty(u"variant", u"info")
        self.output_files_2_layout = QHBoxLayout(self.output_files_2_frame)
        self.output_files_2_layout.setObjectName(u"output_files_2_layout")
        self.output_files_2_layout.setContentsMargins(14, 10, 14, 10)
        self.output_files_2_label = QLabel(self.output_files_2_frame)
        self.output_files_2_label.setObjectName(u"output_files_2_label")
        self.output_files_2_label.setTextFormat(Qt.TextFormat.RichText)
        self.output_files_2_label.setWordWrap(True)
        self.output_files_2_label.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignTop)

        self.output_files_2_layout.addWidget(self.output_files_2_label)


        self.output_files_grid.addWidget(self.output_files_2_frame, 0, 1, 1, 1)

        self.output_files_3_frame = QFrame(self.output_card)
        self.output_files_3_frame.setObjectName(u"output_files_3_frame")
        self.output_files_3_frame.setFrameShape(QFrame.Shape.NoFrame)
        self.output_files_3_frame.setProperty(u"variant", u"info")
        self.output_files_3_layout = QHBoxLayout(self.output_files_3_frame)
        self.output_files_3_layout.setObjectName(u"output_files_3_layout")
        self.output_files_3_layout.setContentsMargins(14, 10, 14, 10)
        self.output_files_3_label = QLabel(self.output_files_3_frame)
        self.output_files_3_label.setObjectName(u"output_files_3_label")
        self.output_files_3_label.setTextFormat(Qt.TextFormat.RichText)
        self.output_files_3_label.setWordWrap(True)
        self.output_files_3_label.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignTop)

        self.output_files_3_layout.addWidget(self.output_files_3_label)


        self.output_files_grid.addWidget(self.output_files_3_frame, 1, 0, 1, 1)

        self.output_files_4_frame = QFrame(self.output_card)
        self.output_files_4_frame.setObjectName(u"output_files_4_frame")
        self.output_files_4_frame.setFrameShape(QFrame.Shape.NoFrame)
        self.output_files_4_frame.setProperty(u"variant", u"info")
        self.output_files_4_layout = QHBoxLayout(self.output_files_4_frame)
        self.output_files_4_layout.setObjectName(u"output_files_4_layout")
        self.output_files_4_layout.setContentsMargins(14, 10, 14, 10)
        self.output_files_4_label = QLabel(self.output_files_4_frame)
        self.output_files_4_label.setObjectName(u"output_files_4_label")
        self.output_files_4_label.setTextFormat(Qt.TextFormat.RichText)
        self.output_files_4_label.setWordWrap(True)
        self.output_files_4_label.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignTop)

        self.output_files_4_layout.addWidget(self.output_files_4_label)


        self.output_files_grid.addWidget(self.output_files_4_frame, 1, 1, 1, 1)

        self.output_files_grid.setColumnStretch(0, 1)
        self.output_files_grid.setColumnStretch(1, 1)

        self.output_files_section_layout.addLayout(self.output_files_grid)


        self.output_files_card_layout.addLayout(self.output_files_section_layout)


        self.output_card_layout.addLayout(self.output_files_card_layout)


        self.content_layout.addWidget(self.output_card)


        self.content_row.addWidget(self.content_widget)

        self.content_spacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.content_row.addItem(self.content_spacer)

        self.content_row.setStretch(0, 1)

        self.verticalLayout.addLayout(self.content_row)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer)


        self.retranslateUi(FoundationModelExportSettingsView)

        QMetaObject.connectSlotsByName(FoundationModelExportSettingsView)
    # setupUi

    def retranslateUi(self, FoundationModelExportSettingsView):
        FoundationModelExportSettingsView.setWindowTitle("")
        self.output_title_label.setText(QCoreApplication.translate("FoundationModelExportSettingsView", u"Output folder", None))
        self.output_help_label.setText(QCoreApplication.translate("FoundationModelExportSettingsView", u"The files of the recordings and of the cohort are written in this folder. A recording exported again replaces its file and its rows.", None))
        self.output_folder_lineedit.setPlaceholderText(QCoreApplication.translate("FoundationModelExportSettingsView", u"Choose a folder", None))
        self.output_folder_button.setText(QCoreApplication.translate("FoundationModelExportSettingsView", u"Choose", None))
        self.output_files_title_label.setText(QCoreApplication.translate("FoundationModelExportSettingsView", u"The output files", None))
        self.output_files_1_label.setText(QCoreApplication.translate("FoundationModelExportSettingsView", u"<b>&lt;study ID&gt;.hdf5</b><br/>The file of a recording for SleepFM, named as the PSG file with \"_\" for the dots and the spaces. A second PSG file with the same name gets \"_2\".", None))
        self.output_files_2_label.setText(QCoreApplication.translate("FoundationModelExportSettingsView", u"<b>channel_groups.json</b><br/>The channel names of the exported files by modality. Give it to SleepFM with the files.", None))
        self.output_files_3_label.setText(QCoreApplication.translate("FoundationModelExportSettingsView", u"<b>export_log.tsv</b><br/>One row per recording, with its status, its number of windows of 5 minutes, the channels of each modality and the problems found.", None))
        self.output_files_4_label.setText(QCoreApplication.translate("FoundationModelExportSettingsView", u"<b>export_exclusions.tsv</b><br/>One row per recording or channel left out, with the code of its reason.", None))
    # retranslateUi

