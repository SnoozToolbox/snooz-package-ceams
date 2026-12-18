# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'Ui_ChannelNamesStep.ui'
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
from PySide6.QtWidgets import (QAbstractItemView, QApplication, QFrame, QHBoxLayout,
    QHeaderView, QLabel, QLineEdit, QPushButton,
    QSizePolicy, QTableWidget, QTableWidgetItem, QVBoxLayout,
    QWidget)

class Ui_ChannelNamesStep(object):
    def setupUi(self, ChannelNamesStep):
        if not ChannelNamesStep.objectName():
            ChannelNamesStep.setObjectName(u"ChannelNamesStep")
        ChannelNamesStep.resize(900, 700)
        self.verticalLayout = QVBoxLayout(ChannelNamesStep)
        self.verticalLayout.setSpacing(16)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(19, 12, 19, 12)
        self.header_layout = QVBoxLayout()
        self.header_layout.setSpacing(6)
        self.header_layout.setObjectName(u"header_layout")
        self.title_label = QLabel(ChannelNamesStep)
        self.title_label.setObjectName(u"title_label")
        font = QFont()
        font.setPointSize(18)
        font.setBold(True)
        self.title_label.setFont(font)

        self.header_layout.addWidget(self.title_label)

        self.subtitle_label = QLabel(ChannelNamesStep)
        self.subtitle_label.setObjectName(u"subtitle_label")
        self.subtitle_label.setWordWrap(True)
        self.subtitle_label.setProperty(u"variant", u"help")

        self.header_layout.addWidget(self.subtitle_label)


        self.verticalLayout.addLayout(self.header_layout)

        self.dictionary_card = QFrame(ChannelNamesStep)
        self.dictionary_card.setObjectName(u"dictionary_card")
        self.dictionary_card.setFrameShape(QFrame.Shape.StyledPanel)
        self.dictionary_card.setFrameShadow(QFrame.Shadow.Raised)
        self.dictionary_card_layout = QVBoxLayout(self.dictionary_card)
        self.dictionary_card_layout.setSpacing(10)
        self.dictionary_card_layout.setObjectName(u"dictionary_card_layout")
        self.dictionary_card_layout.setContentsMargins(10, 10, 10, 10)
        self.dictionary_title_label = QLabel(self.dictionary_card)
        self.dictionary_title_label.setObjectName(u"dictionary_title_label")
        font1 = QFont()
        font1.setBold(True)
        self.dictionary_title_label.setFont(font1)

        self.dictionary_card_layout.addWidget(self.dictionary_title_label)

        self.dictionary_help_label = QLabel(self.dictionary_card)
        self.dictionary_help_label.setObjectName(u"dictionary_help_label")
        self.dictionary_help_label.setWordWrap(True)
        self.dictionary_help_label.setProperty(u"variant", u"help")

        self.dictionary_card_layout.addWidget(self.dictionary_help_label)

        self.dictionary_file_layout = QHBoxLayout()
        self.dictionary_file_layout.setSpacing(12)
        self.dictionary_file_layout.setObjectName(u"dictionary_file_layout")
        self.dictionary_file_lineedit = QLineEdit(self.dictionary_card)
        self.dictionary_file_lineedit.setObjectName(u"dictionary_file_lineedit")

        self.dictionary_file_layout.addWidget(self.dictionary_file_lineedit)

        self.dictionary_file_button = QPushButton(self.dictionary_card)
        self.dictionary_file_button.setObjectName(u"dictionary_file_button")

        self.dictionary_file_layout.addWidget(self.dictionary_file_button)


        self.dictionary_card_layout.addLayout(self.dictionary_file_layout)


        self.verticalLayout.addWidget(self.dictionary_card)

        self.summary_frame = QFrame(ChannelNamesStep)
        self.summary_frame.setObjectName(u"summary_frame")
        self.summary_frame.setFrameShape(QFrame.Shape.NoFrame)
        self.summary_frame.setProperty(u"variant", u"info")
        self.summary_layout = QHBoxLayout(self.summary_frame)
        self.summary_layout.setObjectName(u"summary_layout")
        self.summary_layout.setContentsMargins(14, 10, 14, 10)
        self.summary_label = QLabel(self.summary_frame)
        self.summary_label.setObjectName(u"summary_label")
        self.summary_label.setTextFormat(Qt.TextFormat.RichText)
        self.summary_label.setWordWrap(True)

        self.summary_layout.addWidget(self.summary_label)


        self.verticalLayout.addWidget(self.summary_frame)

        self.names_card = QFrame(ChannelNamesStep)
        self.names_card.setObjectName(u"names_card")
        self.names_card.setFrameShape(QFrame.Shape.StyledPanel)
        self.names_card.setFrameShadow(QFrame.Shadow.Raised)
        self.names_card_layout = QVBoxLayout(self.names_card)
        self.names_card_layout.setSpacing(10)
        self.names_card_layout.setObjectName(u"names_card_layout")
        self.names_card_layout.setContentsMargins(10, 10, 10, 10)
        self.names_title_label = QLabel(self.names_card)
        self.names_title_label.setObjectName(u"names_title_label")
        self.names_title_label.setFont(font1)

        self.names_card_layout.addWidget(self.names_title_label)

        self.names_help_label = QLabel(self.names_card)
        self.names_help_label.setObjectName(u"names_help_label")
        self.names_help_label.setWordWrap(True)
        self.names_help_label.setProperty(u"variant", u"help")

        self.names_card_layout.addWidget(self.names_help_label)

        self.names_tablewidget = QTableWidget(self.names_card)
        self.names_tablewidget.setObjectName(u"names_tablewidget")
        self.names_tablewidget.setMinimumSize(QSize(0, 240))
        self.names_tablewidget.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.names_tablewidget.setSelectionMode(QAbstractItemView.SelectionMode.NoSelection)
        self.names_tablewidget.setHorizontalScrollMode(QAbstractItemView.ScrollMode.ScrollPerPixel)
        self.names_tablewidget.setVerticalScrollMode(QAbstractItemView.ScrollMode.ScrollPerPixel)
        self.names_tablewidget.horizontalHeader().setStretchLastSection(True)
        self.names_tablewidget.verticalHeader().setVisible(False)

        self.names_card_layout.addWidget(self.names_tablewidget)

        self.names_buttons_layout = QHBoxLayout()
        self.names_buttons_layout.setObjectName(u"names_buttons_layout")
        self.names_note_label = QLabel(self.names_card)
        self.names_note_label.setObjectName(u"names_note_label")
        font2 = QFont()
        font2.setPointSize(10)
        self.names_note_label.setFont(font2)
        self.names_note_label.setWordWrap(True)
        self.names_note_label.setProperty(u"variant", u"help")

        self.names_buttons_layout.addWidget(self.names_note_label)

        self.suggestions_pushbutton = QPushButton(self.names_card)
        self.suggestions_pushbutton.setObjectName(u"suggestions_pushbutton")

        self.names_buttons_layout.addWidget(self.suggestions_pushbutton)

        self.names_buttons_layout.setStretch(0, 1)

        self.names_card_layout.addLayout(self.names_buttons_layout)


        self.verticalLayout.addWidget(self.names_card)

        self.missing_card = QFrame(ChannelNamesStep)
        self.missing_card.setObjectName(u"missing_card")
        self.missing_card.setFrameShape(QFrame.Shape.StyledPanel)
        self.missing_card.setFrameShadow(QFrame.Shadow.Raised)
        self.missing_card_layout = QVBoxLayout(self.missing_card)
        self.missing_card_layout.setSpacing(10)
        self.missing_card_layout.setObjectName(u"missing_card_layout")
        self.missing_card_layout.setContentsMargins(10, 10, 10, 10)
        self.missing_title_label = QLabel(self.missing_card)
        self.missing_title_label.setObjectName(u"missing_title_label")
        self.missing_title_label.setFont(font1)

        self.missing_card_layout.addWidget(self.missing_title_label)

        self.missing_help_label = QLabel(self.missing_card)
        self.missing_help_label.setObjectName(u"missing_help_label")
        self.missing_help_label.setWordWrap(True)
        self.missing_help_label.setProperty(u"variant", u"help")

        self.missing_card_layout.addWidget(self.missing_help_label)

        self.missing_tablewidget = QTableWidget(self.missing_card)
        self.missing_tablewidget.setObjectName(u"missing_tablewidget")
        self.missing_tablewidget.setMinimumSize(QSize(0, 160))
        self.missing_tablewidget.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.missing_tablewidget.setSelectionMode(QAbstractItemView.SelectionMode.NoSelection)
        self.missing_tablewidget.setHorizontalScrollMode(QAbstractItemView.ScrollMode.ScrollPerPixel)
        self.missing_tablewidget.setVerticalScrollMode(QAbstractItemView.ScrollMode.ScrollPerPixel)
        self.missing_tablewidget.horizontalHeader().setStretchLastSection(True)
        self.missing_tablewidget.verticalHeader().setVisible(False)

        self.missing_card_layout.addWidget(self.missing_tablewidget)


        self.verticalLayout.addWidget(self.missing_card)

        self.about_names_layout = QVBoxLayout()
        self.about_names_layout.setSpacing(6)
        self.about_names_layout.setObjectName(u"about_names_layout")
        self.about_names_title_label = QLabel(ChannelNamesStep)
        self.about_names_title_label.setObjectName(u"about_names_title_label")
        self.about_names_title_label.setFont(font1)

        self.about_names_layout.addWidget(self.about_names_title_label)

        self.about_names_label = QLabel(ChannelNamesStep)
        self.about_names_label.setObjectName(u"about_names_label")
        self.about_names_label.setTextFormat(Qt.TextFormat.RichText)
        self.about_names_label.setWordWrap(True)
        self.about_names_label.setProperty(u"variant", u"help")

        self.about_names_layout.addWidget(self.about_names_label)


        self.verticalLayout.addLayout(self.about_names_layout)

        self.verticalLayout.setStretch(3, 1)

        self.retranslateUi(ChannelNamesStep)

        QMetaObject.connectSlotsByName(ChannelNamesStep)
    # setupUi

    def retranslateUi(self, ChannelNamesStep):
        ChannelNamesStep.setWindowTitle("")
        self.title_label.setText(QCoreApplication.translate("ChannelNamesStep", u"Channel Names", None))
        self.subtitle_label.setText(QCoreApplication.translate("ChannelNamesStep", u"Check the modality suggested for each channel name that is not in the channel dictionary. The names are added as they are written in the recordings.", None))
        self.dictionary_title_label.setText(QCoreApplication.translate("ChannelNamesStep", u"Channel dictionary", None))
        self.dictionary_help_label.setText(QCoreApplication.translate("ChannelNamesStep", u"Leave it empty to start from the dictionary of SleepFM. To add the names of a new cohort to a dictionary made by this tool, choose it here.", None))
        self.dictionary_file_lineedit.setPlaceholderText(QCoreApplication.translate("ChannelNamesStep", u"The dictionary of SleepFM", None))
        self.dictionary_file_button.setText(QCoreApplication.translate("ChannelNamesStep", u"Choose", None))
        self.summary_label.setText("")
        self.names_title_label.setText(QCoreApplication.translate("ChannelNamesStep", u"New channel names", None))
        self.names_help_label.setText(QCoreApplication.translate("ChannelNamesStep", u"Choose \"Not used\" for a channel the model must not read. Point at a name for its recordings.", None))
        self.names_note_label.setText(QCoreApplication.translate("ChannelNamesStep", u"The names of the most recordings first.", None))
        self.suggestions_pushbutton.setText(QCoreApplication.translate("ChannelNamesStep", u"Use the suggestions", None))
        self.missing_title_label.setText(QCoreApplication.translate("ChannelNamesStep", u"Recordings without a modality", None))
        self.missing_help_label.setText(QCoreApplication.translate("ChannelNamesStep", u"With the modalities chosen here. SleepFM uses a recording only when each modality has a channel.", None))
        self.about_names_title_label.setText(QCoreApplication.translate("ChannelNamesStep", u"About the channel names", None))
        self.about_names_label.setText(QCoreApplication.translate("ChannelNamesStep", u"A channel is found in the dictionary by its exact name. Another spelling is another name, added with the modality chosen here. The names of the recordings are never changed.<br/><b>The suggestions</b><br/>They come from the names of the dictionary.<br/>\u2022 The same name written another way, or without its reference (\"C3-LE\" is like \"C3\").<br/>\u2022 An EEG electrode of the 10-10 system (\"P7\").<br/>\u2022 A close name, or most of the names starting with the same letters.<br/>\u2022 The position, the light, the battery and the other channels that are not body signals are not used.<br/><b>The modalities of SleepFM</b><br/>They group the channels by kind of recording. The EOG (LOC, ROC) is in BAS with the EEG, the heart rate and the oxygen saturation are in RESP, and the plethysmography (Pleth) is in EMG.", None))
    # retranslateUi

