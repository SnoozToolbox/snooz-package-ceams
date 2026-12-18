# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'Ui_AnalyzeEEGComplexityDoc.ui'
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
    QLabel, QPushButton, QSizePolicy, QSpacerItem,
    QVBoxLayout, QWidget)

class Ui_AnalyzeEEGComplexityDoc(object):
    def setupUi(self, AnalyzeEEGComplexityDoc):
        if not AnalyzeEEGComplexityDoc.objectName():
            AnalyzeEEGComplexityDoc.setObjectName(u"AnalyzeEEGComplexityDoc")
        AnalyzeEEGComplexityDoc.resize(900, 700)
        self.verticalLayout = QVBoxLayout(AnalyzeEEGComplexityDoc)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(19, 12, 19, 12)
        self.content_row = QHBoxLayout()
        self.content_row.setObjectName(u"content_row")
        self.content_row.setContentsMargins(0, 0, 0, 0)
        self.content_widget = QWidget(AnalyzeEEGComplexityDoc)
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

        self.before_info = QFrame(self.content_widget)
        self.before_info.setObjectName(u"before_info")
        self.before_info.setFrameShape(QFrame.Shape.NoFrame)
        self.before_info.setProperty(u"variant", u"info")
        self.before_info_layout = QHBoxLayout(self.before_info)
        self.before_info_layout.setObjectName(u"before_info_layout")
        self.before_info_layout.setContentsMargins(14, 10, 14, 10)
        self.before_info_label = QLabel(self.before_info)
        self.before_info_label.setObjectName(u"before_info_label")
        self.before_info_label.setTextFormat(Qt.TextFormat.RichText)
        self.before_info_label.setWordWrap(True)

        self.before_info_layout.addWidget(self.before_info_label)


        self.content_layout.addWidget(self.before_info)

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

        self.step_line_3 = QFrame(self.steps_card)
        self.step_line_3.setObjectName(u"step_line_3")
        self.step_line_3.setFrameShape(QFrame.Shape.HLine)
        self.step_line_3.setFrameShadow(QFrame.Shadow.Plain)

        self.steps_grid.addWidget(self.step_line_3, 3, 0, 1, 4)

        self.step_3_number_label = QLabel(self.steps_card)
        self.step_3_number_label.setObjectName(u"step_3_number_label")
        self.step_3_number_label.setFont(font2)
        self.step_3_number_label.setProperty(u"variant", u"step_number")
        self.step_3_number_label.setMinimumSize(QSize(24, 24))
        self.step_3_number_label.setMaximumSize(QSize(24, 24))
        self.step_3_number_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.steps_grid.addWidget(self.step_3_number_label, 4, 0, 1, 1, Qt.AlignmentFlag.AlignTop)

        self.step_3_name_label = QLabel(self.steps_card)
        self.step_3_name_label.setObjectName(u"step_3_name_label")
        self.step_3_name_label.setFont(font3)
        self.step_3_name_label.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignTop)

        self.steps_grid.addWidget(self.step_3_name_label, 4, 1, 1, 1)

        self.step_3_label = QLabel(self.steps_card)
        self.step_3_label.setObjectName(u"step_3_label")
        self.step_3_label.setWordWrap(True)
        self.step_3_label.setProperty(u"variant", u"help")
        self.step_3_label.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignTop)

        self.steps_grid.addWidget(self.step_3_label, 4, 3, 1, 1)

        self.step_line_4 = QFrame(self.steps_card)
        self.step_line_4.setObjectName(u"step_line_4")
        self.step_line_4.setFrameShape(QFrame.Shape.HLine)
        self.step_line_4.setFrameShadow(QFrame.Shadow.Plain)

        self.steps_grid.addWidget(self.step_line_4, 5, 0, 1, 4)

        self.step_4_number_label = QLabel(self.steps_card)
        self.step_4_number_label.setObjectName(u"step_4_number_label")
        self.step_4_number_label.setFont(font2)
        self.step_4_number_label.setProperty(u"variant", u"step_number")
        self.step_4_number_label.setMinimumSize(QSize(24, 24))
        self.step_4_number_label.setMaximumSize(QSize(24, 24))
        self.step_4_number_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.steps_grid.addWidget(self.step_4_number_label, 6, 0, 1, 1, Qt.AlignmentFlag.AlignTop)

        self.step_4_name_label = QLabel(self.steps_card)
        self.step_4_name_label.setObjectName(u"step_4_name_label")
        self.step_4_name_label.setFont(font3)
        self.step_4_name_label.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignTop)

        self.steps_grid.addWidget(self.step_4_name_label, 6, 1, 1, 1)

        self.step_4_label = QLabel(self.steps_card)
        self.step_4_label.setObjectName(u"step_4_label")
        self.step_4_label.setWordWrap(True)
        self.step_4_label.setProperty(u"variant", u"help")
        self.step_4_label.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignTop)

        self.steps_grid.addWidget(self.step_4_label, 6, 3, 1, 1)

        self.step_line_5 = QFrame(self.steps_card)
        self.step_line_5.setObjectName(u"step_line_5")
        self.step_line_5.setFrameShape(QFrame.Shape.HLine)
        self.step_line_5.setFrameShadow(QFrame.Shadow.Plain)

        self.steps_grid.addWidget(self.step_line_5, 7, 0, 1, 4)

        self.step_5_number_label = QLabel(self.steps_card)
        self.step_5_number_label.setObjectName(u"step_5_number_label")
        self.step_5_number_label.setFont(font2)
        self.step_5_number_label.setProperty(u"variant", u"step_number")
        self.step_5_number_label.setMinimumSize(QSize(24, 24))
        self.step_5_number_label.setMaximumSize(QSize(24, 24))
        self.step_5_number_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.steps_grid.addWidget(self.step_5_number_label, 8, 0, 1, 1, Qt.AlignmentFlag.AlignTop)

        self.step_5_name_label = QLabel(self.steps_card)
        self.step_5_name_label.setObjectName(u"step_5_name_label")
        self.step_5_name_label.setFont(font3)
        self.step_5_name_label.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignTop)

        self.steps_grid.addWidget(self.step_5_name_label, 8, 1, 1, 1)

        self.step_5_label = QLabel(self.steps_card)
        self.step_5_label.setObjectName(u"step_5_label")
        self.step_5_label.setWordWrap(True)
        self.step_5_label.setProperty(u"variant", u"help")
        self.step_5_label.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignTop)

        self.steps_grid.addWidget(self.step_5_label, 8, 3, 1, 1)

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

        self.methods_section_layout = QVBoxLayout()
        self.methods_section_layout.setSpacing(2)
        self.methods_section_layout.setObjectName(u"methods_section_layout")
        self.methods_buttons_layout = QHBoxLayout()
        self.methods_buttons_layout.setSpacing(0)
        self.methods_buttons_layout.setObjectName(u"methods_buttons_layout")
        self.methods_show_button = QPushButton(self.content_widget)
        self.methods_show_button.setObjectName(u"methods_show_button")
        self.methods_show_button.setFocusPolicy(Qt.FocusPolicy.TabFocus)
        self.methods_show_button.setFlat(True)
        self.methods_show_button.setProperty(u"variant", u"link")

        self.methods_buttons_layout.addWidget(self.methods_show_button)

        self.methods_hide_button = QPushButton(self.content_widget)
        self.methods_hide_button.setObjectName(u"methods_hide_button")
        self.methods_hide_button.setFocusPolicy(Qt.FocusPolicy.TabFocus)
        self.methods_hide_button.setVisible(False)
        self.methods_hide_button.setFlat(True)
        self.methods_hide_button.setProperty(u"variant", u"link")

        self.methods_buttons_layout.addWidget(self.methods_hide_button)

        self.methods_buttons_spacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.methods_buttons_layout.addItem(self.methods_buttons_spacer)


        self.methods_section_layout.addLayout(self.methods_buttons_layout)

        self.methods_note_label = QLabel(self.content_widget)
        self.methods_note_label.setObjectName(u"methods_note_label")
        self.methods_note_label.setFont(font2)
        self.methods_note_label.setWordWrap(True)
        self.methods_note_label.setProperty(u"variant", u"help")

        self.methods_section_layout.addWidget(self.methods_note_label)

        self.methods_widget = QWidget(self.content_widget)
        self.methods_widget.setObjectName(u"methods_widget")
        self.methods_widget.setVisible(False)
        self.methods_layout = QVBoxLayout(self.methods_widget)
        self.methods_layout.setSpacing(10)
        self.methods_layout.setObjectName(u"methods_layout")
        self.methods_layout.setContentsMargins(0, 6, 0, 0)
        self.methods_label = QLabel(self.methods_widget)
        self.methods_label.setObjectName(u"methods_label")
        self.methods_label.setTextFormat(Qt.TextFormat.RichText)
        self.methods_label.setWordWrap(True)
        self.methods_label.setProperty(u"variant", u"help")

        self.methods_layout.addWidget(self.methods_label)

        self.references_layout = QVBoxLayout()
        self.references_layout.setSpacing(8)
        self.references_layout.setObjectName(u"references_layout")
        self.references_layout.setContentsMargins(0, 6, 0, 0)
        self.references_line = QFrame(self.methods_widget)
        self.references_line.setObjectName(u"references_line")
        self.references_line.setFrameShape(QFrame.Shape.HLine)
        self.references_line.setFrameShadow(QFrame.Shadow.Plain)

        self.references_layout.addWidget(self.references_line)

        self.references_label = QLabel(self.methods_widget)
        self.references_label.setObjectName(u"references_label")
        self.references_label.setFont(font2)
        self.references_label.setTextFormat(Qt.TextFormat.RichText)
        self.references_label.setWordWrap(True)
        self.references_label.setOpenExternalLinks(True)
        self.references_label.setProperty(u"variant", u"help")

        self.references_layout.addWidget(self.references_label)


        self.methods_layout.addLayout(self.references_layout)


        self.methods_section_layout.addWidget(self.methods_widget)


        self.content_layout.addLayout(self.methods_section_layout)


        self.content_row.addWidget(self.content_widget)

        self.content_spacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.content_row.addItem(self.content_spacer)

        self.content_row.setStretch(0, 1)

        self.verticalLayout.addLayout(self.content_row)

        self.verticalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer)


        self.retranslateUi(AnalyzeEEGComplexityDoc)
        self.methods_show_button.clicked.connect(self.methods_widget.show)
        self.methods_show_button.clicked.connect(self.methods_hide_button.show)
        self.methods_show_button.clicked.connect(self.methods_show_button.hide)
        self.methods_hide_button.clicked.connect(self.methods_widget.hide)
        self.methods_hide_button.clicked.connect(self.methods_show_button.show)
        self.methods_hide_button.clicked.connect(self.methods_hide_button.hide)

        QMetaObject.connectSlotsByName(AnalyzeEEGComplexityDoc)
    # setupUi

    def retranslateUi(self, AnalyzeEEGComplexityDoc):
        AnalyzeEEGComplexityDoc.setWindowTitle("")
        self.title_label.setText(QCoreApplication.translate("AnalyzeEEGComplexityDoc", u"Analyze EEG Complexity", None))
        self.subtitle_label.setText(QCoreApplication.translate("AnalyzeEEGComplexityDoc", u"Computes the complexity of the EEG signal of your polysomnography (PSG) files with the Lempel-Ziv complexity or the statistical complexity of the ordinal patterns, per sleep stage, on chosen annotations or on the unscored recording.", None))
        self.before_info_label.setText(QCoreApplication.translate("AnalyzeEEGComplexityDoc", u"<b>Before you start</b><br/>Mark the non-brain channels, the noisy channels and the noisy epochs with the app \"Inspect EEG channels\". The complexity is computed on brain EEG channels only. The channels marked with the group <i>art_inspector</i> and the name <i>art_channel</i> or <i>non_brain</i> are excluded automatically.", None))
        self.steps_title_label.setText(QCoreApplication.translate("AnalyzeEEGComplexityDoc", u"What you will do", None))
        self.step_1_number_label.setText(QCoreApplication.translate("AnalyzeEEGComplexityDoc", u"1", None))
        self.step_1_name_label.setText(QCoreApplication.translate("AnalyzeEEGComplexityDoc", u"Input Files", None))
        self.step_1_label.setText(QCoreApplication.translate("AnalyzeEEGComplexityDoc", u"Add the PSG files, then define the montage and the channels of each file.", None))
        self.step_2_number_label.setText(QCoreApplication.translate("AnalyzeEEGComplexityDoc", u"2", None))
        self.step_2_name_label.setText(QCoreApplication.translate("AnalyzeEEGComplexityDoc", u"Events Exclusion", None))
        self.step_2_label.setText(QCoreApplication.translate("AnalyzeEEGComplexityDoc", u"Select the events to exclude from the analysis, such as artefacts already detected and saved in the annotation file.", None))
        self.step_3_number_label.setText(QCoreApplication.translate("AnalyzeEEGComplexityDoc", u"3", None))
        self.step_3_name_label.setText(QCoreApplication.translate("AnalyzeEEGComplexityDoc", u"Filter Settings", None))
        self.step_3_label.setText(QCoreApplication.translate("AnalyzeEEGComplexityDoc", u"Choose the frequency band (full band, delta, theta, alpha, beta or a custom band) and the part of the recording to analyse: chosen sleep stages, the whole recording or a segment of it (unscored), or chosen annotations.", None))
        self.step_4_number_label.setText(QCoreApplication.translate("AnalyzeEEGComplexityDoc", u"4", None))
        self.step_4_name_label.setText(QCoreApplication.translate("AnalyzeEEGComplexityDoc", u"Annotation Selection", None))
        self.step_4_label.setText(QCoreApplication.translate("AnalyzeEEGComplexityDoc", u"Only when the analysis is performed on specific annotations.", None))
        self.step_5_number_label.setText(QCoreApplication.translate("AnalyzeEEGComplexityDoc", u"5", None))
        self.step_5_name_label.setText(QCoreApplication.translate("AnalyzeEEGComplexityDoc", u"Complexity Settings", None))
        self.step_5_label.setText(QCoreApplication.translate("AnalyzeEEGComplexityDoc", u"Choose the Lempel-Ziv complexity and its mode, or the statistical complexity and its embedding (D and \u03c4). Set the epochs and choose the cohort report.", None))
        self.files_title_label.setText(QCoreApplication.translate("AnalyzeEEGComplexityDoc", u"Accepted files", None))
        self.file_1_name_label.setText(QCoreApplication.translate("AnalyzeEEGComplexityDoc", u"EDF", None))
        self.file_1_label.setText(QCoreApplication.translate("AnalyzeEEGComplexityDoc", u"The .edf file and its annotation file (a .tsv file in the Snooz format) have the same filename and are in the same directory.", None))
        self.file_2_name_label.setText(QCoreApplication.translate("AnalyzeEEGComplexityDoc", u"Stellate", None))
        self.file_2_label.setText(QCoreApplication.translate("AnalyzeEEGComplexityDoc", u"The .sig and .sts files have the same filename and are in the same directory.", None))
        self.file_3_name_label.setText(QCoreApplication.translate("AnalyzeEEGComplexityDoc", u"NATUS", None))
        self.file_3_label.setText(QCoreApplication.translate("AnalyzeEEGComplexityDoc", u"The entire NATUS subject folder is required <i>(for CEAMS users)</i>.", None))
        self.methods_show_button.setText(QCoreApplication.translate("AnalyzeEEGComplexityDoc", u"\u203a Methods and references", None))
        self.methods_hide_button.setText(QCoreApplication.translate("AnalyzeEEGComplexityDoc", u"\u2304 Methods and references", None))
        self.methods_note_label.setText(QCoreApplication.translate("AnalyzeEEGComplexityDoc", u"The details of each setting are shown in its own step.", None))
        self.methods_label.setText(QCoreApplication.translate("AnalyzeEEGComplexityDoc", u"<b>Lempel-Ziv complexity [1, 2]:</b> the number of distinct patterns found when a binary sequence is read from the start to the end. The tool computes the Fourier-surrogate normalized Lempel-Ziv complexity of Toker et al. [3]. The amplitude envelope of each channel (Hilbert transform) is binarized at its mean. Its Lempel-Ziv complexity is divided by the one of a phase-randomized surrogate of the signal, which has the same power spectrum [4]. The univariate mode gives one value per channel and their median [3]. The joint mode reads all the channels together [5]. The concatenated mode concatenates the channels into one sequence [6].<br/><br/><b>Statistical complexity [7]:</b> each group of D samples, taken every \u03c4 samples, is replaced by the order of its values, its ordinal pattern [8]. The permutation entropy is the Shannon entropy of the distribution of the patterns, normalized between 0 and 1 [8]. The statistical complexity is the permutation entropy multiplied by the Jensen-Shannon divergence between th"
                        "is distribution and the uniform distribution [9, 10]. Together, they place the signal in the complexity-entropy plane, which distinguishes noise from chaos [7]. The values are computed with ordpy [11]. An epoch must hold at least 5 \u00d7 D! patterns [12]. A channel that is flat during an epoch is excluded for that epoch. Its patterns would only reflect the equal values of the signal [13].<br/><br/><b>Epochs:</b> the epochs that contain an excluded event, or that are flat on every channel, are rejected. The results of each recording are added to the cohort report.", None))
        self.references_label.setText(QCoreApplication.translate("AnalyzeEEGComplexityDoc", u"[1] Lempel, A., &amp; Ziv, J. (1976). On the complexity of finite sequences. <i>IEEE Transactions on Information Theory</i>, <i>22</i>(1), 75\u201381. <a href=\"https://doi.org/10.1109/TIT.1976.1055501\">https://doi.org/10.1109/TIT.1976.1055501</a><br/>[2] Kaspar, F., &amp; Schuster, H. G. (1987). Easily calculable measure for the complexity of spatiotemporal patterns. <i>Physical Review A</i>, <i>36</i>(2), 842\u2013848. <a href=\"https://doi.org/10.1103/PhysRevA.36.842\">https://doi.org/10.1103/PhysRevA.36.842</a><br/>[3] Toker, D., Pappas, I., Lendner, J. D., Frohlich, J., Mateos, D. M., Muthukumaraswamy, S., Carhart-Harris, R., Paff, M., Vespa, P. M., Monti, M. M., Sommer, F. T., Knight, R. T., &amp; D'Esposito, M. (2022). Consciousness is supported by near-critical slow cortical electrodynamics. <i>Proceedings of the National Academy of Sciences</i>, <i>119</i>(7), e2024455119. <a href=\"https://doi.org/10.1073/pnas.2024455119\">https://doi.org/10.1073/pnas.2024455119</a><br/>[4] Lancaster, G., Iatsenko, "
                        "D., Pidde, A., Ticcinelli, V., &amp; Stefanovska, A. (2018). Surrogate data for hypothesis testing of physical systems. <i>Physics Reports</i>, <i>748</i>, 1\u201360. <a href=\"https://doi.org/10.1016/j.physrep.2018.06.001\">https://doi.org/10.1016/j.physrep.2018.06.001</a><br/>[5] Zozor, S., Ravier, P., &amp; Buttelli, O. (2005). On Lempel\u2013Ziv complexity for multidimensional data analysis. <i>Physica A: Statistical Mechanics and its Applications</i>, <i>345</i>(1\u20132), 285\u2013302. <a href=\"https://doi.org/10.1016/S0378-4371(04)00994-X\">https://doi.org/10.1016/S0378-4371(04)00994-X</a><br/>[6] Schartner, M., Seth, A., Noirhomme, Q., Boly, M., Bruno, M.-A., Laureys, S., &amp; Barrett, A. (2015). Complexity of multi-dimensional spontaneous EEG decreases during propofol induced general anaesthesia. <i>PLOS ONE</i>, <i>10</i>(8), e0133532. <a href=\"https://doi.org/10.1371/journal.pone.0133532\">https://doi.org/10.1371/journal.pone.0133532</a><br/>[7] Rosso, O. A., Larrondo, H. A., Martin, M. T., Plast"
                        "ino, A., &amp; Fuentes, M. A. (2007). Distinguishing noise from chaos. <i>Physical Review Letters</i>, <i>99</i>(15), 154102. <a href=\"https://doi.org/10.1103/PhysRevLett.99.154102\">https://doi.org/10.1103/PhysRevLett.99.154102</a><br/>[8] Bandt, C., &amp; Pompe, B. (2002). Permutation entropy: A natural complexity measure for time series. <i>Physical Review Letters</i>, <i>88</i>(17), 174102. <a href=\"https://doi.org/10.1103/PhysRevLett.88.174102\">https://doi.org/10.1103/PhysRevLett.88.174102</a><br/>[9] Lamberti, P. W., Martin, M. T., Plastino, A., &amp; Rosso, O. A. (2004). Intensive entropic non-triviality measure. <i>Physica A: Statistical Mechanics and its Applications</i>, <i>334</i>(1\u20132), 119\u2013131. <a href=\"https://doi.org/10.1016/j.physa.2003.11.005\">https://doi.org/10.1016/j.physa.2003.11.005</a><br/>[10] Martin, M. T., Plastino, A., &amp; Rosso, O. A. (2006). Generalized statistical complexity measures: Geometrical and analytical properties. <i>Physica A: Statistical Mechanics and its"
                        " Applications</i>, <i>369</i>(2), 439\u2013462. <a href=\"https://doi.org/10.1016/j.physa.2005.11.053\">https://doi.org/10.1016/j.physa.2005.11.053</a><br/>[11] Pessa, A. A. B., &amp; Ribeiro, H. V. (2021). ordpy: A Python package for data analysis with permutation entropy and ordinal network methods. <i>Chaos: An Interdisciplinary Journal of Nonlinear Science</i>, <i>31</i>(6), 063110. <a href=\"https://doi.org/10.1063/5.0049901\">https://doi.org/10.1063/5.0049901</a><br/>[12] Cuesta-Frau, D., Murillo-Escobar, J. P., Orrego, D. A., &amp; Delgado-Trejos, E. (2019). Embedded dimension and time series length. Practical influence on permutation entropy and its applications. <i>Entropy</i>, <i>21</i>(4), 385. <a href=\"https://doi.org/10.3390/e21040385\">https://doi.org/10.3390/e21040385</a><br/>[13] Zunino, L., Olivares, F., Scholkmann, F., &amp; Rosso, O. A. (2017). Permutation entropy based time series analysis: Equalities in the input signal can lead to false conclusions. <i>Physics Letters A</i>, <i>381</i>(2"
                        "2), 1883\u20131892. <a href=\"https://doi.org/10.1016/j.physleta.2017.03.052\">https://doi.org/10.1016/j.physleta.2017.03.052</a>", None))
    # retranslateUi

