# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'Ui_LempZivComplexitySettingsView.ui'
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
    QLabel, QLineEdit, QPushButton, QRadioButton,
    QSizePolicy, QSpacerItem, QVBoxLayout, QWidget)
import themes_rc

class Ui_LempZivComplexitySettingsView(object):
    def setupUi(self, LempZivComplexitySettingsView):
        if not LempZivComplexitySettingsView.objectName():
            LempZivComplexitySettingsView.setObjectName(u"LempZivComplexitySettingsView")
        LempZivComplexitySettingsView.resize(700, 900)
        self.verticalLayout = QVBoxLayout(LempZivComplexitySettingsView)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(19, 12, 19, 12)
        self.content_row = QHBoxLayout()
        self.content_row.setObjectName(u"content_row")
        self.content_row.setContentsMargins(0, 0, 0, 0)
        self.content_widget = QWidget(LempZivComplexitySettingsView)
        self.content_widget.setObjectName(u"content_widget")
        self.content_widget.setMaximumSize(QSize(800, 16777215))
        self.content_layout = QVBoxLayout(self.content_widget)
        self.content_layout.setSpacing(16)
        self.content_layout.setObjectName(u"content_layout")
        self.content_layout.setContentsMargins(0, 0, 0, 0)
        self.mode_card = QFrame(self.content_widget)
        self.mode_card.setObjectName(u"mode_card")
        self.mode_card.setFrameShape(QFrame.Shape.StyledPanel)
        self.mode_card.setFrameShadow(QFrame.Shadow.Raised)
        self.mode_card_layout = QVBoxLayout(self.mode_card)
        self.mode_card_layout.setSpacing(10)
        self.mode_card_layout.setObjectName(u"mode_card_layout")
        self.mode_card_layout.setContentsMargins(10, 10, 10, 10)
        self.mode_title_label = QLabel(self.mode_card)
        self.mode_title_label.setObjectName(u"mode_title_label")
        font = QFont()
        font.setBold(True)
        self.mode_title_label.setFont(font)

        self.mode_card_layout.addWidget(self.mode_title_label)

        self.univariate_layout = QVBoxLayout()
        self.univariate_layout.setSpacing(2)
        self.univariate_layout.setObjectName(u"univariate_layout")
        self.univariate_radioButton = QRadioButton(self.mode_card)
        self.univariate_radioButton.setObjectName(u"univariate_radioButton")

        self.univariate_layout.addWidget(self.univariate_radioButton)

        self.univariate_help_label = QLabel(self.mode_card)
        self.univariate_help_label.setObjectName(u"univariate_help_label")
        font1 = QFont()
        font1.setPointSize(10)
        self.univariate_help_label.setFont(font1)
        self.univariate_help_label.setWordWrap(True)
        self.univariate_help_label.setIndent(26)
        self.univariate_help_label.setProperty(u"variant", u"help")

        self.univariate_layout.addWidget(self.univariate_help_label)


        self.mode_card_layout.addLayout(self.univariate_layout)

        self.univariate_line = QFrame(self.mode_card)
        self.univariate_line.setObjectName(u"univariate_line")
        self.univariate_line.setFrameShape(QFrame.Shape.HLine)
        self.univariate_line.setFrameShadow(QFrame.Shadow.Plain)

        self.mode_card_layout.addWidget(self.univariate_line)

        self.joint_layout = QVBoxLayout()
        self.joint_layout.setSpacing(2)
        self.joint_layout.setObjectName(u"joint_layout")
        self.joint_radioButton = QRadioButton(self.mode_card)
        self.joint_radioButton.setObjectName(u"joint_radioButton")
        self.joint_radioButton.setChecked(True)

        self.joint_layout.addWidget(self.joint_radioButton)

        self.joint_help_label = QLabel(self.mode_card)
        self.joint_help_label.setObjectName(u"joint_help_label")
        self.joint_help_label.setFont(font1)
        self.joint_help_label.setWordWrap(True)
        self.joint_help_label.setIndent(26)
        self.joint_help_label.setProperty(u"variant", u"help")

        self.joint_layout.addWidget(self.joint_help_label)


        self.mode_card_layout.addLayout(self.joint_layout)

        self.joint_line = QFrame(self.mode_card)
        self.joint_line.setObjectName(u"joint_line")
        self.joint_line.setFrameShape(QFrame.Shape.HLine)
        self.joint_line.setFrameShadow(QFrame.Shadow.Plain)

        self.mode_card_layout.addWidget(self.joint_line)

        self.concat_layout = QVBoxLayout()
        self.concat_layout.setSpacing(2)
        self.concat_layout.setObjectName(u"concat_layout")
        self.concat_radioButton = QRadioButton(self.mode_card)
        self.concat_radioButton.setObjectName(u"concat_radioButton")

        self.concat_layout.addWidget(self.concat_radioButton)

        self.concat_help_label = QLabel(self.mode_card)
        self.concat_help_label.setObjectName(u"concat_help_label")
        self.concat_help_label.setFont(font1)
        self.concat_help_label.setWordWrap(True)
        self.concat_help_label.setIndent(26)
        self.concat_help_label.setProperty(u"variant", u"help")

        self.concat_layout.addWidget(self.concat_help_label)


        self.mode_card_layout.addLayout(self.concat_layout)


        self.content_layout.addWidget(self.mode_card)

        self.cohort_card = QFrame(self.content_widget)
        self.cohort_card.setObjectName(u"cohort_card")
        self.cohort_card.setFrameShape(QFrame.Shape.StyledPanel)
        self.cohort_card.setFrameShadow(QFrame.Shadow.Raised)
        self.cohort_card_layout = QVBoxLayout(self.cohort_card)
        self.cohort_card_layout.setSpacing(10)
        self.cohort_card_layout.setObjectName(u"cohort_card_layout")
        self.cohort_card_layout.setContentsMargins(10, 10, 10, 10)
        self.cohort_title_label = QLabel(self.cohort_card)
        self.cohort_title_label.setObjectName(u"cohort_title_label")
        self.cohort_title_label.setFont(font)

        self.cohort_card_layout.addWidget(self.cohort_title_label)

        self.cohort_help_label = QLabel(self.cohort_card)
        self.cohort_help_label.setObjectName(u"cohort_help_label")
        self.cohort_help_label.setWordWrap(True)
        self.cohort_help_label.setProperty(u"variant", u"help")

        self.cohort_card_layout.addWidget(self.cohort_help_label)

        self.cohort_file_layout = QHBoxLayout()
        self.cohort_file_layout.setSpacing(8)
        self.cohort_file_layout.setObjectName(u"cohort_file_layout")
        self.cohort_filename_lineedit = QLineEdit(self.cohort_card)
        self.cohort_filename_lineedit.setObjectName(u"cohort_filename_lineedit")

        self.cohort_file_layout.addWidget(self.cohort_filename_lineedit)

        self.cohort_pushButton = QPushButton(self.cohort_card)
        self.cohort_pushButton.setObjectName(u"cohort_pushButton")

        self.cohort_file_layout.addWidget(self.cohort_pushButton)


        self.cohort_card_layout.addLayout(self.cohort_file_layout)

        self.cohort_append_help_label = QLabel(self.cohort_card)
        self.cohort_append_help_label.setObjectName(u"cohort_append_help_label")
        self.cohort_append_help_label.setFont(font1)
        self.cohort_append_help_label.setWordWrap(True)
        self.cohort_append_help_label.setProperty(u"variant", u"help")

        self.cohort_card_layout.addWidget(self.cohort_append_help_label)

        self.cohort_line = QFrame(self.cohort_card)
        self.cohort_line.setObjectName(u"cohort_line")
        self.cohort_line.setFrameShape(QFrame.Shape.HLine)
        self.cohort_line.setFrameShadow(QFrame.Shadow.Plain)

        self.cohort_card_layout.addWidget(self.cohort_line)

        self.export_details_layout = QVBoxLayout()
        self.export_details_layout.setSpacing(2)
        self.export_details_layout.setObjectName(u"export_details_layout")
        self.export_details_checkBox = QCheckBox(self.cohort_card)
        self.export_details_checkBox.setObjectName(u"export_details_checkBox")
        self.export_details_checkBox.setChecked(True)

        self.export_details_layout.addWidget(self.export_details_checkBox)

        self.export_details_help_label = QLabel(self.cohort_card)
        self.export_details_help_label.setObjectName(u"export_details_help_label")
        self.export_details_help_label.setFont(font1)
        self.export_details_help_label.setWordWrap(True)
        self.export_details_help_label.setIndent(26)
        self.export_details_help_label.setProperty(u"variant", u"help")

        self.export_details_layout.addWidget(self.export_details_help_label)


        self.cohort_card_layout.addLayout(self.export_details_layout)


        self.content_layout.addWidget(self.cohort_card)


        self.content_row.addWidget(self.content_widget)

        self.content_spacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.content_row.addItem(self.content_spacer)

        self.content_row.setStretch(0, 1)

        self.verticalLayout.addLayout(self.content_row)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer)


        self.retranslateUi(LempZivComplexitySettingsView)
        self.cohort_pushButton.clicked.connect(LempZivComplexitySettingsView.on_choose_cohort_file)

        QMetaObject.connectSlotsByName(LempZivComplexitySettingsView)
    # setupUi

    def retranslateUi(self, LempZivComplexitySettingsView):
        LempZivComplexitySettingsView.setWindowTitle("")
#if QT_CONFIG(tooltip)
        self.mode_title_label.setToolTip(QCoreApplication.translate("LempZivComplexitySettingsView", u"How the channels are combined: one value per channel, or one value for all the channels.", None))
#endif // QT_CONFIG(tooltip)
        self.mode_title_label.setText(QCoreApplication.translate("LempZivComplexitySettingsView", u"Complexity mode", None))
        self.univariate_radioButton.setText(QCoreApplication.translate("LempZivComplexitySettingsView", u"Univariate", None))
        self.univariate_help_label.setText(QCoreApplication.translate("LempZivComplexitySettingsView", u"One value per channel, and their median for each epoch. Recommended for high-density EEG.", None))
        self.joint_radioButton.setText(QCoreApplication.translate("LempZivComplexitySettingsView", u"Joint", None))
        self.joint_help_label.setText(QCoreApplication.translate("LempZivComplexitySettingsView", u"One value for all the channels together. With many channels (high-density EEG), the values get close to 1.", None))
        self.concat_radioButton.setText(QCoreApplication.translate("LempZivComplexitySettingsView", u"Concatenated", None))
        self.concat_help_label.setText(QCoreApplication.translate("LempZivComplexitySettingsView", u"One value for the channels concatenated into one sequence. Slow on high-density EEG.", None))
        self.cohort_title_label.setText(QCoreApplication.translate("LempZivComplexitySettingsView", u"Cohort report", None))
        self.cohort_help_label.setText(QCoreApplication.translate("LempZivComplexitySettingsView", u"Optional. One row per recording, and per channel in the univariate mode, with the Lempel-Ziv complexity.", None))
        self.cohort_filename_lineedit.setPlaceholderText(QCoreApplication.translate("LempZivComplexitySettingsView", u"Select a .tsv file", None))
        self.cohort_pushButton.setText(QCoreApplication.translate("LempZivComplexitySettingsView", u"Choose", None))
        self.cohort_append_help_label.setText(QCoreApplication.translate("LempZivComplexitySettingsView", u"The results are appended at the end of the file at each run. A file describing the columns (_info) is created with it. One measure per cohort report.", None))
        self.export_details_checkBox.setText(QCoreApplication.translate("LempZivComplexitySettingsView", u"Save the detailed tables", None))
        self.export_details_help_label.setText(QCoreApplication.translate("LempZivComplexitySettingsView", u"One file per recording with the values of each epoch, and of each channel in the univariate mode, in the folder complexity_details next to the cohort report (without one, next to the recording).", None))
    # retranslateUi

