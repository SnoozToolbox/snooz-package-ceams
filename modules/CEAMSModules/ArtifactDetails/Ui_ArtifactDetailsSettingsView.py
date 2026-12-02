# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'Ui_ArtifactDetailsSettingsView.ui'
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
from PySide6.QtWidgets import (QApplication, QCheckBox, QFrame, QHBoxLayout,
    QLabel, QLineEdit, QPushButton, QSizePolicy,
    QSpacerItem, QVBoxLayout, QWidget)

class Ui_ArtifactDetailsSettingsView(object):
    def setupUi(self, ArtifactDetailsSettingsView):
        if not ArtifactDetailsSettingsView.objectName():
            ArtifactDetailsSettingsView.setObjectName(u"ArtifactDetailsSettingsView")
        self.verticalLayout = QVBoxLayout(ArtifactDetailsSettingsView)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(19, 12, 19, 12)
        self.content_row = QHBoxLayout()
        self.content_row.setObjectName(u"content_row")
        self.content_widget = QWidget(ArtifactDetailsSettingsView)
        self.content_widget.setObjectName(u"content_widget")
        self.content_widget.setMaximumSize(QSize(800, 16777215))
        self.content_layout = QVBoxLayout(self.content_widget)
        self.content_layout.setSpacing(16)
        self.content_layout.setObjectName(u"content_layout")
        self.content_layout.setContentsMargins(0, 0, 0, 0)
        self.title_label = QLabel(self.content_widget)
        self.title_label.setObjectName(u"title_label")
        font = QFont()
        font.setPointSize(18)
        font.setBold(True)
        self.title_label.setFont(font)

        self.content_layout.addWidget(self.title_label)

        self.subtitle_label = QLabel(self.content_widget)
        self.subtitle_label.setObjectName(u"subtitle_label")
        self.subtitle_label.setWordWrap(True)
        self.subtitle_label.setProperty(u"variant", u"help")

        self.content_layout.addWidget(self.subtitle_label)

        self.cohort_card = QFrame(self.content_widget)
        self.cohort_card.setObjectName(u"cohort_card")
        self.cohort_card.setFrameShape(QFrame.StyledPanel)
        self.cohort_card.setFrameShadow(QFrame.Raised)
        self.cohort_layout = QVBoxLayout(self.cohort_card)
        self.cohort_layout.setSpacing(10)
        self.cohort_layout.setObjectName(u"cohort_layout")
        self.cohort_layout.setContentsMargins(10, 10, 10, 10)
        self.checkBox_cohort_file = QCheckBox(self.cohort_card)
        self.checkBox_cohort_file.setObjectName(u"checkBox_cohort_file")
        font1 = QFont()
        font1.setBold(True)
        self.checkBox_cohort_file.setFont(font1)

        self.cohort_layout.addWidget(self.checkBox_cohort_file)

        self.cohort_help = QLabel(self.cohort_card)
        self.cohort_help.setObjectName(u"cohort_help")
        self.cohort_help.setWordWrap(True)
        self.cohort_help.setProperty(u"variant", u"help")

        self.cohort_layout.addWidget(self.cohort_help)

        self.cohort_path_layout = QHBoxLayout()
        self.cohort_path_layout.setObjectName(u"cohort_path_layout")
        self.cohort_lineedit = QLineEdit(self.cohort_card)
        self.cohort_lineedit.setObjectName(u"cohort_lineedit")

        self.cohort_path_layout.addWidget(self.cohort_lineedit)

        self.pushButton_cohort = QPushButton(self.cohort_card)
        self.pushButton_cohort.setObjectName(u"pushButton_cohort")

        self.cohort_path_layout.addWidget(self.pushButton_cohort)


        self.cohort_layout.addLayout(self.cohort_path_layout)


        self.content_layout.addWidget(self.cohort_card)

        self.events_card = QFrame(self.content_widget)
        self.events_card.setObjectName(u"events_card")
        self.events_card.setFrameShape(QFrame.StyledPanel)
        self.events_card.setFrameShadow(QFrame.Raised)
        self.events_layout = QVBoxLayout(self.events_card)
        self.events_layout.setSpacing(10)
        self.events_layout.setObjectName(u"events_layout")
        self.events_layout.setContentsMargins(10, 10, 10, 10)
        self.checkBox_artifact_file = QCheckBox(self.events_card)
        self.checkBox_artifact_file.setObjectName(u"checkBox_artifact_file")
        self.checkBox_artifact_file.setFont(font1)

        self.events_layout.addWidget(self.checkBox_artifact_file)

        self.events_help = QLabel(self.events_card)
        self.events_help.setObjectName(u"events_help")
        self.events_help.setWordWrap(True)
        self.events_help.setProperty(u"variant", u"help")

        self.events_layout.addWidget(self.events_help)


        self.content_layout.addWidget(self.events_card)

        self.measures_help = QLabel(self.content_widget)
        self.measures_help.setObjectName(u"measures_help")
        self.measures_help.setWordWrap(True)
        self.measures_help.setProperty(u"variant", u"help")

        self.content_layout.addWidget(self.measures_help)


        self.content_row.addWidget(self.content_widget)

        self.horizontalSpacer = QSpacerItem(0, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.content_row.addItem(self.horizontalSpacer)

        self.content_row.setStretch(0, 1)

        self.verticalLayout.addLayout(self.content_row)

        self.verticalSpacer = QSpacerItem(0, 0, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer)


        self.retranslateUi(ArtifactDetailsSettingsView)

        QMetaObject.connectSlotsByName(ArtifactDetailsSettingsView)
    # setupUi

    def retranslateUi(self, ArtifactDetailsSettingsView):
        ArtifactDetailsSettingsView.setWindowTitle(QCoreApplication.translate("ArtifactDetailsSettingsView", u"Artifact Details", None))
        self.title_label.setText(QCoreApplication.translate("ArtifactDetailsSettingsView", u"Output Files", None))
        self.subtitle_label.setText(QCoreApplication.translate("ArtifactDetailsSettingsView", u"Optionally, export a cohort report and the characteristics of each detected artifact.", None))
        self.checkBox_cohort_file.setText(QCoreApplication.translate("ArtifactDetailsSettingsView", u"Export cohort report", None))
        self.cohort_help.setText(QCoreApplication.translate("ArtifactDetailsSettingsView", u"One row per recording and selected EEG channel. Recordings are appended to the same TSV report.", None))
        self.cohort_lineedit.setPlaceholderText(QCoreApplication.translate("ArtifactDetailsSettingsView", u"Cohort report (.tsv)", None))
        self.pushButton_cohort.setText(QCoreApplication.translate("ArtifactDetailsSettingsView", u"Browse...", None))
        self.checkBox_artifact_file.setText(QCoreApplication.translate("ArtifactDetailsSettingsView", u"Export artifact characteristics", None))
        self.events_help.setText(QCoreApplication.translate("ArtifactDetailsSettingsView", u"One TSV file per recording. Files are saved in artifacts_characteristics beside the cohort report, or beside the recording when no cohort report is selected.", None))
        self.measures_help.setText(QCoreApplication.translate("ArtifactDetailsSettingsView", u"Characteristics use the filtered EEG before artifact masking. The cohort report includes analyzed and artifact durations and percentages by stage, cycle and clock hour, excluding previously selected invalid events. Event annotations are still saved when both exports are disabled.", None))
    # retranslateUi

