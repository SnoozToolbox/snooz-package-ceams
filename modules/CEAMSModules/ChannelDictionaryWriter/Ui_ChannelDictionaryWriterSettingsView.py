# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'Ui_ChannelDictionaryWriterSettingsView.ui'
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
from PySide6.QtWidgets import (QApplication, QFrame, QHBoxLayout, QLabel,
    QLineEdit, QPushButton, QSizePolicy, QSpacerItem,
    QVBoxLayout, QWidget)

class Ui_ChannelDictionaryWriterSettingsView(object):
    def setupUi(self, ChannelDictionaryWriterSettingsView):
        if not ChannelDictionaryWriterSettingsView.objectName():
            ChannelDictionaryWriterSettingsView.setObjectName(u"ChannelDictionaryWriterSettingsView")
        ChannelDictionaryWriterSettingsView.resize(900, 700)
        self.verticalLayout = QVBoxLayout(ChannelDictionaryWriterSettingsView)
        self.verticalLayout.setSpacing(16)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(19, 12, 19, 12)
        self.content_row = QHBoxLayout()
        self.content_row.setObjectName(u"content_row")
        self.content_row.setContentsMargins(0, 0, 0, 0)
        self.content_widget = QWidget(ChannelDictionaryWriterSettingsView)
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


        self.content_layout.addWidget(self.output_card)

        self.about_output_layout = QVBoxLayout()
        self.about_output_layout.setSpacing(6)
        self.about_output_layout.setObjectName(u"about_output_layout")
        self.about_output_title_label = QLabel(self.content_widget)
        self.about_output_title_label.setObjectName(u"about_output_title_label")
        self.about_output_title_label.setFont(font)

        self.about_output_layout.addWidget(self.about_output_title_label)

        self.about_output_label = QLabel(self.content_widget)
        self.about_output_label.setObjectName(u"about_output_label")
        self.about_output_label.setTextFormat(Qt.TextFormat.RichText)
        self.about_output_label.setWordWrap(True)
        self.about_output_label.setProperty(u"variant", u"help")

        self.about_output_layout.addWidget(self.about_output_label)


        self.content_layout.addLayout(self.about_output_layout)


        self.content_row.addWidget(self.content_widget)

        self.content_spacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.content_row.addItem(self.content_spacer)

        self.content_row.setStretch(0, 1)

        self.verticalLayout.addLayout(self.content_row)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer)


        self.retranslateUi(ChannelDictionaryWriterSettingsView)

        QMetaObject.connectSlotsByName(ChannelDictionaryWriterSettingsView)
    # setupUi

    def retranslateUi(self, ChannelDictionaryWriterSettingsView):
        ChannelDictionaryWriterSettingsView.setWindowTitle("")
        self.output_title_label.setText(QCoreApplication.translate("ChannelDictionaryWriterSettingsView", u"Output folder", None))
        self.output_help_label.setText(QCoreApplication.translate("ChannelDictionaryWriterSettingsView", u"The channel dictionary and the report are written in this folder.", None))
        self.output_folder_lineedit.setPlaceholderText(QCoreApplication.translate("ChannelDictionaryWriterSettingsView", u"Choose a folder", None))
        self.output_folder_button.setText(QCoreApplication.translate("ChannelDictionaryWriterSettingsView", u"Choose", None))
        self.about_output_title_label.setText(QCoreApplication.translate("ChannelDictionaryWriterSettingsView", u"About the output files", None))
        self.about_output_label.setText(QCoreApplication.translate("ChannelDictionaryWriterSettingsView", u"Two files are written in the output folder. The files with the same names are replaced.<br/>\u2022 channel_dictionary.json, the channel dictionary with the new names, in the format of channel_groups.json of SleepFM. Choose it as the \"Channel dictionary\" of the export.<br/>\u2022 channel_mapping_report.tsv, one row per recording. Its columns give the file, its folder, its montage, the channels of each modality, the channels not used (\"Not used\") and the modalities without a channel (\"Without\").", None))
    # retranslateUi

