# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'Ui_FilesStep.ui'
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
    QSizePolicy, QSpacerItem, QTableWidget, QTableWidgetItem,
    QVBoxLayout, QWidget)

class Ui_FilesStep(object):
    def setupUi(self, FilesStep):
        if not FilesStep.objectName():
            FilesStep.setObjectName(u"FilesStep")
        FilesStep.resize(900, 700)
        self.verticalLayout = QVBoxLayout(FilesStep)
        self.verticalLayout.setSpacing(16)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(19, 12, 19, 12)
        self.content_row = QHBoxLayout()
        self.content_row.setObjectName(u"content_row")
        self.content_row.setContentsMargins(0, 0, 0, 0)
        self.content_widget = QWidget(FilesStep)
        self.content_widget.setObjectName(u"content_widget")
        self.content_widget.setMaximumSize(QSize(800, 16777215))
        self.content_layout = QVBoxLayout(self.content_widget)
        self.content_layout.setSpacing(16)
        self.content_layout.setObjectName(u"content_layout")
        self.content_layout.setContentsMargins(0, 0, 0, 0)
        self.header_layout = QVBoxLayout()
        self.header_layout.setSpacing(6)
        self.header_layout.setObjectName(u"header_layout")
        self.title_label = QLabel(self.content_widget)
        self.title_label.setObjectName(u"title_label")
        font = QFont()
        font.setPointSize(18)
        font.setBold(True)
        self.title_label.setFont(font)

        self.header_layout.addWidget(self.title_label)

        self.subtitle_label = QLabel(self.content_widget)
        self.subtitle_label.setObjectName(u"subtitle_label")
        self.subtitle_label.setWordWrap(True)
        self.subtitle_label.setProperty(u"variant", u"help")

        self.header_layout.addWidget(self.subtitle_label)


        self.content_layout.addLayout(self.header_layout)

        self.psg_card = QFrame(self.content_widget)
        self.psg_card.setObjectName(u"psg_card")
        self.psg_card.setFrameShape(QFrame.Shape.StyledPanel)
        self.psg_card.setFrameShadow(QFrame.Shadow.Raised)
        self.psg_card_layout = QVBoxLayout(self.psg_card)
        self.psg_card_layout.setSpacing(10)
        self.psg_card_layout.setObjectName(u"psg_card_layout")
        self.psg_card_layout.setContentsMargins(10, 10, 10, 10)
        self.psg_title_layout = QHBoxLayout()
        self.psg_title_layout.setSpacing(8)
        self.psg_title_layout.setObjectName(u"psg_title_layout")
        self.psg_title_label = QLabel(self.psg_card)
        self.psg_title_label.setObjectName(u"psg_title_label")
        font1 = QFont()
        font1.setBold(True)
        self.psg_title_label.setFont(font1)

        self.psg_title_layout.addWidget(self.psg_title_label)

        self.psg_title_spacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.psg_title_layout.addItem(self.psg_title_spacer)

        self.add_folders_button = QPushButton(self.psg_card)
        self.add_folders_button.setObjectName(u"add_folders_button")

        self.psg_title_layout.addWidget(self.add_folders_button)

        self.add_files_button = QPushButton(self.psg_card)
        self.add_files_button.setObjectName(u"add_files_button")

        self.psg_title_layout.addWidget(self.add_files_button)

        self.remove_all_button = QPushButton(self.psg_card)
        self.remove_all_button.setObjectName(u"remove_all_button")

        self.psg_title_layout.addWidget(self.remove_all_button)


        self.psg_card_layout.addLayout(self.psg_title_layout)

        self.psg_help_label = QLabel(self.psg_card)
        self.psg_help_label.setObjectName(u"psg_help_label")
        self.psg_help_label.setWordWrap(True)
        self.psg_help_label.setProperty(u"variant", u"help")

        self.psg_card_layout.addWidget(self.psg_help_label)

        self.files_summary_frame = QFrame(self.psg_card)
        self.files_summary_frame.setObjectName(u"files_summary_frame")
        self.files_summary_frame.setFrameShape(QFrame.Shape.NoFrame)
        self.files_summary_frame.setProperty(u"variant", u"info")
        self.files_summary_layout = QHBoxLayout(self.files_summary_frame)
        self.files_summary_layout.setObjectName(u"files_summary_layout")
        self.files_summary_layout.setContentsMargins(14, 10, 14, 10)
        self.files_summary_label = QLabel(self.files_summary_frame)
        self.files_summary_label.setObjectName(u"files_summary_label")
        self.files_summary_label.setTextFormat(Qt.TextFormat.RichText)
        self.files_summary_label.setWordWrap(True)

        self.files_summary_layout.addWidget(self.files_summary_label)


        self.psg_card_layout.addWidget(self.files_summary_frame)

        self.skipped_widget = QWidget(self.psg_card)
        self.skipped_widget.setObjectName(u"skipped_widget")
        self.skipped_widget.setVisible(False)
        self.skipped_layout = QVBoxLayout(self.skipped_widget)
        self.skipped_layout.setSpacing(6)
        self.skipped_layout.setObjectName(u"skipped_layout")
        self.skipped_layout.setContentsMargins(0, 4, 0, 0)
        self.skipped_title_label = QLabel(self.skipped_widget)
        self.skipped_title_label.setObjectName(u"skipped_title_label")
        self.skipped_title_label.setFont(font1)

        self.skipped_layout.addWidget(self.skipped_title_label)

        self.skipped_tablewidget = QTableWidget(self.skipped_widget)
        self.skipped_tablewidget.setObjectName(u"skipped_tablewidget")
        self.skipped_tablewidget.setMinimumSize(QSize(0, 110))
        self.skipped_tablewidget.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.skipped_tablewidget.setSelectionMode(QAbstractItemView.SelectionMode.NoSelection)
        self.skipped_tablewidget.setHorizontalScrollMode(QAbstractItemView.ScrollMode.ScrollPerPixel)
        self.skipped_tablewidget.setVerticalScrollMode(QAbstractItemView.ScrollMode.ScrollPerPixel)
        self.skipped_tablewidget.horizontalHeader().setStretchLastSection(True)
        self.skipped_tablewidget.verticalHeader().setVisible(False)

        self.skipped_layout.addWidget(self.skipped_tablewidget)


        self.psg_card_layout.addWidget(self.skipped_widget)


        self.content_layout.addWidget(self.psg_card)

        self.dictionary_card = QFrame(self.content_widget)
        self.dictionary_card.setObjectName(u"dictionary_card")
        self.dictionary_card.setFrameShape(QFrame.Shape.StyledPanel)
        self.dictionary_card.setFrameShadow(QFrame.Shadow.Raised)
        self.dictionary_card_layout = QVBoxLayout(self.dictionary_card)
        self.dictionary_card_layout.setSpacing(10)
        self.dictionary_card_layout.setObjectName(u"dictionary_card_layout")
        self.dictionary_card_layout.setContentsMargins(10, 10, 10, 10)
        self.dictionary_title_layout = QHBoxLayout()
        self.dictionary_title_layout.setSpacing(8)
        self.dictionary_title_layout.setObjectName(u"dictionary_title_layout")
        self.dictionary_title_label = QLabel(self.dictionary_card)
        self.dictionary_title_label.setObjectName(u"dictionary_title_label")
        self.dictionary_title_label.setFont(font1)

        self.dictionary_title_layout.addWidget(self.dictionary_title_label)

        self.dictionary_title_spacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.dictionary_title_layout.addItem(self.dictionary_title_spacer)

        self.dictionary_optional_label = QLabel(self.dictionary_card)
        self.dictionary_optional_label.setObjectName(u"dictionary_optional_label")
        self.dictionary_optional_label.setProperty(u"variant", u"help")

        self.dictionary_title_layout.addWidget(self.dictionary_optional_label)


        self.dictionary_card_layout.addLayout(self.dictionary_title_layout)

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


        self.content_layout.addWidget(self.dictionary_card)

        self.dictionary_error_frame = QFrame(self.content_widget)
        self.dictionary_error_frame.setObjectName(u"dictionary_error_frame")
        self.dictionary_error_frame.setVisible(False)
        self.dictionary_error_frame.setFrameShape(QFrame.Shape.NoFrame)
        self.dictionary_error_frame.setProperty(u"variant", u"warning")
        self.dictionary_error_layout = QHBoxLayout(self.dictionary_error_frame)
        self.dictionary_error_layout.setObjectName(u"dictionary_error_layout")
        self.dictionary_error_layout.setContentsMargins(14, 10, 14, 10)
        self.dictionary_error_label = QLabel(self.dictionary_error_frame)
        self.dictionary_error_label.setObjectName(u"dictionary_error_label")
        self.dictionary_error_label.setTextFormat(Qt.TextFormat.RichText)
        self.dictionary_error_label.setWordWrap(True)

        self.dictionary_error_layout.addWidget(self.dictionary_error_label)


        self.content_layout.addWidget(self.dictionary_error_frame)

        self.output_gap_spacer = QSpacerItem(20, 16, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)

        self.content_layout.addItem(self.output_gap_spacer)

        self.output_layout = QVBoxLayout()
        self.output_layout.setSpacing(0)
        self.output_layout.setObjectName(u"output_layout")
        self.output_layout.setContentsMargins(0, 0, 0, 0)

        self.content_layout.addLayout(self.output_layout)


        self.content_row.addWidget(self.content_widget)

        self.content_spacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.content_row.addItem(self.content_spacer)

        self.content_row.setStretch(0, 1)

        self.verticalLayout.addLayout(self.content_row)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer)


        self.retranslateUi(FilesStep)

        QMetaObject.connectSlotsByName(FilesStep)
    # setupUi

    def retranslateUi(self, FilesStep):
        FilesStep.setWindowTitle("")
        self.title_label.setText(QCoreApplication.translate("FilesStep", u"Files", None))
        self.subtitle_label.setText(QCoreApplication.translate("FilesStep", u"Add the PSG files of the cohort, then choose the channel dictionary and the folder of the HDF5 files.", None))
        self.psg_title_label.setText(QCoreApplication.translate("FilesStep", u"PSG files", None))
        self.add_folders_button.setText(QCoreApplication.translate("FilesStep", u"Add folders", None))
        self.add_files_button.setText(QCoreApplication.translate("FilesStep", u"Add files", None))
        self.remove_all_button.setText(QCoreApplication.translate("FilesStep", u"Remove all", None))
        self.psg_help_label.setText(QCoreApplication.translate("FilesStep", u"Add the folders or the PSG files of the cohort. One montage and all its channels are selected in each recording.", None))
        self.files_summary_label.setText("")
        self.skipped_title_label.setText(QCoreApplication.translate("FilesStep", u"PSG files not read", None))
        self.dictionary_title_label.setText(QCoreApplication.translate("FilesStep", u"Channel dictionary", None))
        self.dictionary_optional_label.setText(QCoreApplication.translate("FilesStep", u"Optional", None))
        self.dictionary_help_label.setText(QCoreApplication.translate("FilesStep", u"Leave it empty to use the dictionary of SleepFM. When your recordings have channel names that are not in it, add them with the tool \"Map Channels to Modalities\", then choose the new dictionary here.", None))
        self.dictionary_file_lineedit.setPlaceholderText(QCoreApplication.translate("FilesStep", u"The dictionary of SleepFM", None))
        self.dictionary_file_button.setText(QCoreApplication.translate("FilesStep", u"Choose", None))
        self.dictionary_error_label.setText("")
    # retranslateUi

