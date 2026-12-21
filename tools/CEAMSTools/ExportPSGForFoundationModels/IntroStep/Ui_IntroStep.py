# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'Ui_IntroStep.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QFrame, QGridLayout,
    QHBoxLayout, QLabel, QPushButton, QSizePolicy,
    QSpacerItem, QVBoxLayout, QWidget)

class Ui_IntroStep(object):
    def setupUi(self, IntroStep):
        if not IntroStep.objectName():
            IntroStep.setObjectName(u"IntroStep")
        IntroStep.resize(900, 700)
        self.verticalLayout = QVBoxLayout(IntroStep)
        self.verticalLayout.setSpacing(16)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(19, 12, 19, 12)
        self.content_row = QHBoxLayout()
        self.content_row.setObjectName(u"content_row")
        self.content_row.setContentsMargins(0, 0, 0, 0)
        self.content_widget = QWidget(IntroStep)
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

        self.steps_section_layout = QVBoxLayout()
        self.steps_section_layout.setSpacing(8)
        self.steps_section_layout.setObjectName(u"steps_section_layout")
        self.steps_title_label = QLabel(self.content_widget)
        self.steps_title_label.setObjectName(u"steps_title_label")
        font1 = QFont()
        font1.setPointSize(15)
        font1.setBold(True)
        self.steps_title_label.setFont(font1)

        self.steps_section_layout.addWidget(self.steps_title_label)

        self.steps_card = QFrame(self.content_widget)
        self.steps_card.setObjectName(u"steps_card")
        self.steps_card.setFrameShape(QFrame.Shape.StyledPanel)
        self.steps_card.setFrameShadow(QFrame.Shadow.Raised)
        self.steps_card_layout = QVBoxLayout(self.steps_card)
        self.steps_card_layout.setSpacing(10)
        self.steps_card_layout.setObjectName(u"steps_card_layout")
        self.steps_card_layout.setContentsMargins(10, 10, 10, 10)
        self.steps_grid = QGridLayout()
        self.steps_grid.setObjectName(u"steps_grid")
        self.steps_grid.setHorizontalSpacing(12)
        self.steps_grid.setVerticalSpacing(10)
        self.step_1_number_label = QLabel(self.steps_card)
        self.step_1_number_label.setObjectName(u"step_1_number_label")
        font2 = QFont()
        font2.setPointSize(10)
        self.step_1_number_label.setFont(font2)
        self.step_1_number_label.setProperty(u"variant", u"step_number")
        self.step_1_number_label.setMinimumSize(QSize(24, 24))
        self.step_1_number_label.setMaximumSize(QSize(24, 24))
        self.step_1_number_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.steps_grid.addWidget(self.step_1_number_label, 0, 0, 1, 1, Qt.AlignmentFlag.AlignTop)

        self.step_1_name_label = QLabel(self.steps_card)
        self.step_1_name_label.setObjectName(u"step_1_name_label")
        font3 = QFont()
        font3.setBold(True)
        self.step_1_name_label.setFont(font3)
        self.step_1_name_label.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignTop)

        self.steps_grid.addWidget(self.step_1_name_label, 0, 1, 1, 1)

        self.steps_gap = QSpacerItem(16, 20, QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Minimum)

        self.steps_grid.addItem(self.steps_gap, 0, 2, 1, 1)

        self.step_1_label = QLabel(self.steps_card)
        self.step_1_label.setObjectName(u"step_1_label")
        self.step_1_label.setWordWrap(True)
        self.step_1_label.setProperty(u"variant", u"help")
        self.step_1_label.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignTop)

        self.steps_grid.addWidget(self.step_1_label, 0, 3, 1, 1)

        self.step_line_2 = QFrame(self.steps_card)
        self.step_line_2.setObjectName(u"step_line_2")
        self.step_line_2.setFrameShape(QFrame.Shape.HLine)
        self.step_line_2.setFrameShadow(QFrame.Shadow.Plain)

        self.steps_grid.addWidget(self.step_line_2, 1, 0, 1, 4)

        self.step_2_number_label = QLabel(self.steps_card)
        self.step_2_number_label.setObjectName(u"step_2_number_label")
        self.step_2_number_label.setFont(font2)
        self.step_2_number_label.setProperty(u"variant", u"step_number")
        self.step_2_number_label.setMinimumSize(QSize(24, 24))
        self.step_2_number_label.setMaximumSize(QSize(24, 24))
        self.step_2_number_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.steps_grid.addWidget(self.step_2_number_label, 2, 0, 1, 1, Qt.AlignmentFlag.AlignTop)

        self.step_2_name_label = QLabel(self.steps_card)
        self.step_2_name_label.setObjectName(u"step_2_name_label")
        self.step_2_name_label.setFont(font3)
        self.step_2_name_label.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignTop)

        self.steps_grid.addWidget(self.step_2_name_label, 2, 1, 1, 1)

        self.step_2_label = QLabel(self.steps_card)
        self.step_2_label.setObjectName(u"step_2_label")
        self.step_2_label.setWordWrap(True)
        self.step_2_label.setProperty(u"variant", u"help")
        self.step_2_label.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignTop)

        self.steps_grid.addWidget(self.step_2_label, 2, 3, 1, 1)

        self.steps_grid.setColumnStretch(3, 1)

        self.steps_card_layout.addLayout(self.steps_grid)


        self.steps_section_layout.addWidget(self.steps_card)


        self.content_layout.addLayout(self.steps_section_layout)

        self.files_section_layout = QVBoxLayout()
        self.files_section_layout.setSpacing(8)
        self.files_section_layout.setObjectName(u"files_section_layout")
        self.files_title_label = QLabel(self.content_widget)
        self.files_title_label.setObjectName(u"files_title_label")
        self.files_title_label.setFont(font1)

        self.files_section_layout.addWidget(self.files_title_label)

        self.files_card = QFrame(self.content_widget)
        self.files_card.setObjectName(u"files_card")
        self.files_card.setFrameShape(QFrame.Shape.StyledPanel)
        self.files_card.setFrameShadow(QFrame.Shadow.Raised)
        self.files_card_layout = QVBoxLayout(self.files_card)
        self.files_card_layout.setSpacing(10)
        self.files_card_layout.setObjectName(u"files_card_layout")
        self.files_card_layout.setContentsMargins(10, 10, 10, 10)
        self.files_grid = QGridLayout()
        self.files_grid.setObjectName(u"files_grid")
        self.files_grid.setHorizontalSpacing(32)
        self.files_grid.setVerticalSpacing(6)
        self.file_1_name_label = QLabel(self.files_card)
        self.file_1_name_label.setObjectName(u"file_1_name_label")
        self.file_1_name_label.setFont(font3)

        self.files_grid.addWidget(self.file_1_name_label, 0, 0, 1, 1)

        self.file_1_label = QLabel(self.files_card)
        self.file_1_label.setObjectName(u"file_1_label")
        self.file_1_label.setWordWrap(True)

        self.files_grid.addWidget(self.file_1_label, 0, 1, 1, 1)

        self.file_2_name_label = QLabel(self.files_card)
        self.file_2_name_label.setObjectName(u"file_2_name_label")
        self.file_2_name_label.setFont(font3)

        self.files_grid.addWidget(self.file_2_name_label, 1, 0, 1, 1)

        self.file_2_label = QLabel(self.files_card)
        self.file_2_label.setObjectName(u"file_2_label")
        self.file_2_label.setWordWrap(True)

        self.files_grid.addWidget(self.file_2_label, 1, 1, 1, 1)

        self.file_3_name_label = QLabel(self.files_card)
        self.file_3_name_label.setObjectName(u"file_3_name_label")
        self.file_3_name_label.setFont(font3)

        self.files_grid.addWidget(self.file_3_name_label, 2, 0, 1, 1)

        self.file_3_label = QLabel(self.files_card)
        self.file_3_label.setObjectName(u"file_3_label")
        self.file_3_label.setTextFormat(Qt.TextFormat.RichText)
        self.file_3_label.setWordWrap(True)

        self.files_grid.addWidget(self.file_3_label, 2, 1, 1, 1)

        self.files_grid.setColumnStretch(1, 1)

        self.files_card_layout.addLayout(self.files_grid)


        self.files_section_layout.addWidget(self.files_card)


        self.content_layout.addLayout(self.files_section_layout)

        self.model_section_layout = QVBoxLayout()
        self.model_section_layout.setSpacing(8)
        self.model_section_layout.setObjectName(u"model_section_layout")
        self.model_title_label = QLabel(self.content_widget)
        self.model_title_label.setObjectName(u"model_title_label")
        self.model_title_label.setFont(font1)

        self.model_section_layout.addWidget(self.model_title_label)

        self.model_card = QFrame(self.content_widget)
        self.model_card.setObjectName(u"model_card")
        self.model_card.setFrameShape(QFrame.Shape.StyledPanel)
        self.model_card.setFrameShadow(QFrame.Shadow.Raised)
        self.model_card_layout = QVBoxLayout(self.model_card)
        self.model_card_layout.setSpacing(10)
        self.model_card_layout.setObjectName(u"model_card_layout")
        self.model_card_layout.setContentsMargins(10, 10, 10, 10)
        self.model_row_layout = QHBoxLayout()
        self.model_row_layout.setSpacing(12)
        self.model_row_layout.setObjectName(u"model_row_layout")
        self.model_combobox = QComboBox(self.model_card)
        self.model_combobox.setObjectName(u"model_combobox")
        self.model_combobox.setMinimumSize(QSize(220, 0))

        self.model_row_layout.addWidget(self.model_combobox)

        self.model_row_spacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.model_row_layout.addItem(self.model_row_spacer)


        self.model_card_layout.addLayout(self.model_row_layout)

        self.model_description_label = QLabel(self.model_card)
        self.model_description_label.setObjectName(u"model_description_label")
        self.model_description_label.setTextFormat(Qt.TextFormat.RichText)
        self.model_description_label.setWordWrap(True)
        self.model_description_label.setProperty(u"variant", u"help")

        self.model_card_layout.addWidget(self.model_description_label)


        self.model_section_layout.addWidget(self.model_card)


        self.content_layout.addLayout(self.model_section_layout)

        self.about_model_layout = QVBoxLayout()
        self.about_model_layout.setSpacing(2)
        self.about_model_layout.setObjectName(u"about_model_layout")
        self.about_model_buttons_layout = QHBoxLayout()
        self.about_model_buttons_layout.setSpacing(0)
        self.about_model_buttons_layout.setObjectName(u"about_model_buttons_layout")
        self.about_model_show_button = QPushButton(self.content_widget)
        self.about_model_show_button.setObjectName(u"about_model_show_button")
        self.about_model_show_button.setFocusPolicy(Qt.FocusPolicy.TabFocus)
        self.about_model_show_button.setFlat(True)
        self.about_model_show_button.setProperty(u"variant", u"link")

        self.about_model_buttons_layout.addWidget(self.about_model_show_button)

        self.about_model_hide_button = QPushButton(self.content_widget)
        self.about_model_hide_button.setObjectName(u"about_model_hide_button")
        self.about_model_hide_button.setFocusPolicy(Qt.FocusPolicy.TabFocus)
        self.about_model_hide_button.setVisible(False)
        self.about_model_hide_button.setFlat(True)
        self.about_model_hide_button.setProperty(u"variant", u"link")

        self.about_model_buttons_layout.addWidget(self.about_model_hide_button)

        self.about_model_buttons_spacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.about_model_buttons_layout.addItem(self.about_model_buttons_spacer)


        self.about_model_layout.addLayout(self.about_model_buttons_layout)

        self.about_model_widget = QWidget(self.content_widget)
        self.about_model_widget.setObjectName(u"about_model_widget")
        self.about_model_widget.setVisible(False)
        self.about_model_widget_layout = QVBoxLayout(self.about_model_widget)
        self.about_model_widget_layout.setSpacing(6)
        self.about_model_widget_layout.setObjectName(u"about_model_widget_layout")
        self.about_model_widget_layout.setContentsMargins(0, 6, 0, 0)
        self.about_model_label = QLabel(self.about_model_widget)
        self.about_model_label.setObjectName(u"about_model_label")
        self.about_model_label.setTextFormat(Qt.TextFormat.RichText)
        self.about_model_label.setWordWrap(True)
        self.about_model_label.setProperty(u"variant", u"help")

        self.about_model_widget_layout.addWidget(self.about_model_label)


        self.about_model_layout.addWidget(self.about_model_widget)


        self.content_layout.addLayout(self.about_model_layout)

        self.names_info = QFrame(self.content_widget)
        self.names_info.setObjectName(u"names_info")
        self.names_info.setFrameShape(QFrame.Shape.NoFrame)
        self.names_info.setProperty(u"variant", u"info")
        self.names_info_layout = QHBoxLayout(self.names_info)
        self.names_info_layout.setObjectName(u"names_info_layout")
        self.names_info_layout.setContentsMargins(14, 10, 14, 10)
        self.names_info_label = QLabel(self.names_info)
        self.names_info_label.setObjectName(u"names_info_label")
        self.names_info_label.setTextFormat(Qt.TextFormat.RichText)
        self.names_info_label.setWordWrap(True)

        self.names_info_layout.addWidget(self.names_info_label)


        self.content_layout.addWidget(self.names_info)

        self.about_export_layout = QVBoxLayout()
        self.about_export_layout.setSpacing(2)
        self.about_export_layout.setObjectName(u"about_export_layout")
        self.about_export_buttons_layout = QHBoxLayout()
        self.about_export_buttons_layout.setSpacing(0)
        self.about_export_buttons_layout.setObjectName(u"about_export_buttons_layout")
        self.about_export_show_button = QPushButton(self.content_widget)
        self.about_export_show_button.setObjectName(u"about_export_show_button")
        self.about_export_show_button.setFocusPolicy(Qt.FocusPolicy.TabFocus)
        self.about_export_show_button.setFlat(True)
        self.about_export_show_button.setProperty(u"variant", u"link")

        self.about_export_buttons_layout.addWidget(self.about_export_show_button)

        self.about_export_hide_button = QPushButton(self.content_widget)
        self.about_export_hide_button.setObjectName(u"about_export_hide_button")
        self.about_export_hide_button.setFocusPolicy(Qt.FocusPolicy.TabFocus)
        self.about_export_hide_button.setVisible(False)
        self.about_export_hide_button.setFlat(True)
        self.about_export_hide_button.setProperty(u"variant", u"link")

        self.about_export_buttons_layout.addWidget(self.about_export_hide_button)

        self.about_export_buttons_spacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.about_export_buttons_layout.addItem(self.about_export_buttons_spacer)


        self.about_export_layout.addLayout(self.about_export_buttons_layout)

        self.about_export_widget = QWidget(self.content_widget)
        self.about_export_widget.setObjectName(u"about_export_widget")
        self.about_export_widget.setVisible(False)
        self.about_export_widget_layout = QVBoxLayout(self.about_export_widget)
        self.about_export_widget_layout.setSpacing(6)
        self.about_export_widget_layout.setObjectName(u"about_export_widget_layout")
        self.about_export_widget_layout.setContentsMargins(0, 6, 0, 0)
        self.about_export_label = QLabel(self.about_export_widget)
        self.about_export_label.setObjectName(u"about_export_label")
        self.about_export_label.setTextFormat(Qt.TextFormat.RichText)
        self.about_export_label.setWordWrap(True)
        self.about_export_label.setProperty(u"variant", u"help")

        self.about_export_widget_layout.addWidget(self.about_export_label)


        self.about_export_layout.addWidget(self.about_export_widget)


        self.content_layout.addLayout(self.about_export_layout)


        self.content_row.addWidget(self.content_widget)

        self.content_spacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.content_row.addItem(self.content_spacer)

        self.content_row.setStretch(0, 1)

        self.verticalLayout.addLayout(self.content_row)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer)


        self.retranslateUi(IntroStep)
        self.about_model_show_button.clicked.connect(self.about_model_widget.show)
        self.about_model_show_button.clicked.connect(self.about_model_hide_button.show)
        self.about_model_show_button.clicked.connect(self.about_model_show_button.hide)
        self.about_model_hide_button.clicked.connect(self.about_model_widget.hide)
        self.about_model_hide_button.clicked.connect(self.about_model_hide_button.hide)
        self.about_model_hide_button.clicked.connect(self.about_model_show_button.show)
        self.about_export_show_button.clicked.connect(self.about_export_widget.show)
        self.about_export_show_button.clicked.connect(self.about_export_hide_button.show)
        self.about_export_show_button.clicked.connect(self.about_export_show_button.hide)
        self.about_export_hide_button.clicked.connect(self.about_export_widget.hide)
        self.about_export_hide_button.clicked.connect(self.about_export_hide_button.hide)
        self.about_export_hide_button.clicked.connect(self.about_export_show_button.show)

        QMetaObject.connectSlotsByName(IntroStep)
    # setupUi

    def retranslateUi(self, IntroStep):
        IntroStep.setWindowTitle("")
        self.title_label.setText(QCoreApplication.translate("IntroStep", u"Export PSG for Foundation Models", None))
        self.subtitle_label.setText(QCoreApplication.translate("IntroStep", u"Writes the recordings of a cohort as the files that a sleep foundation model reads. The channels are checked, given the modality of the channel dictionary, then resampled and normalized for the chosen model.", None))
        self.steps_title_label.setText(QCoreApplication.translate("IntroStep", u"What you will do", None))
        self.step_1_number_label.setText(QCoreApplication.translate("IntroStep", u"1", None))
        self.step_1_name_label.setText(QCoreApplication.translate("IntroStep", u"Files", None))
        self.step_1_label.setText(QCoreApplication.translate("IntroStep", u"Add the PSG files or folders of the cohort. Choose the channel dictionary and the output folder.", None))
        self.step_2_number_label.setText(QCoreApplication.translate("IntroStep", u"2", None))
        self.step_2_name_label.setText(QCoreApplication.translate("IntroStep", u"Manage Channels", None))
        self.step_2_label.setText(QCoreApplication.translate("IntroStep", u"Check the channel names with the dictionary, and choose the corrupted, flat or clipped channels to leave out.", None))
        self.files_title_label.setText(QCoreApplication.translate("IntroStep", u"Accepted files", None))
        self.file_1_name_label.setText(QCoreApplication.translate("IntroStep", u"EDF", None))
        self.file_1_label.setText(QCoreApplication.translate("IntroStep", u"The .edf file. Its annotation file is read for the channels marked as corrupted.", None))
        self.file_2_name_label.setText(QCoreApplication.translate("IntroStep", u"Stellate", None))
        self.file_2_label.setText(QCoreApplication.translate("IntroStep", u"The .sig and .sts files have the same filename and are in the same directory.", None))
        self.file_3_name_label.setText(QCoreApplication.translate("IntroStep", u"NATUS", None))
        self.file_3_label.setText(QCoreApplication.translate("IntroStep", u"The entire NATUS subject folder is required <i>(for CEAMS users)</i>.", None))
        self.model_title_label.setText(QCoreApplication.translate("IntroStep", u"Foundation model", None))
        self.model_description_label.setText("")
        self.about_model_show_button.setText(QCoreApplication.translate("IntroStep", u"\u203a About the model", None))
        self.about_model_hide_button.setText(QCoreApplication.translate("IntroStep", u"\u2304 About the model", None))
        self.about_model_label.setText("")
        self.names_info_label.setText(QCoreApplication.translate("IntroStep", u"<b>Channel names</b><br/>The model reads a channel only when its name is in the channel dictionary. When your recordings have other names, add them first with the tool \"Map Channels to Modalities\".", None))
        self.about_export_show_button.setText(QCoreApplication.translate("IntroStep", u"\u203a About the export", None))
        self.about_export_hide_button.setText(QCoreApplication.translate("IntroStep", u"\u2304 About the export", None))
        self.about_export_label.setText(QCoreApplication.translate("IntroStep", u"<b>Missing values and gaps</b><br/>\u2022 A run of missing values of up to 1 s in a channel is filled by linear interpolation. A longer run leaves the channel out.<br/>\u2022 A recording paused and started again has several parts. A gap of up to 30 s between two parts is filled by linear interpolation.<br/>\u2022 After a longer gap, only the longest part of the recording is exported. The log gives the time left out.<br/>\u2022 Nothing is padded. The start of the exported signals in the recording, in seconds, is written in the file (start_s).", None))
    # retranslateUi

