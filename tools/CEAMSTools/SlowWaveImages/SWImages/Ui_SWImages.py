# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'Ui_SWImages.ui'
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
    QLabel, QSizePolicy, QSpacerItem, QVBoxLayout,
    QWidget)
import themes_rc

class Ui_SWImages(object):
    def setupUi(self, SWImages):
        if not SWImages.objectName():
            SWImages.setObjectName(u"SWImages")
        SWImages.resize(900, 700)
        self.verticalLayout = QVBoxLayout(SWImages)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(19, 12, 19, 12)
        self.content_row = QHBoxLayout()
        self.content_row.setObjectName(u"content_row")
        self.content_row.setContentsMargins(0, 0, 0, 0)
        self.content_widget = QWidget(SWImages)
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

        self.pictures_card = QFrame(self.content_widget)
        self.pictures_card.setObjectName(u"pictures_card")
        self.pictures_card.setFrameShape(QFrame.Shape.StyledPanel)
        self.pictures_card.setFrameShadow(QFrame.Shadow.Raised)
        self.pictures_card_layout = QVBoxLayout(self.pictures_card)
        self.pictures_card_layout.setSpacing(10)
        self.pictures_card_layout.setObjectName(u"pictures_card_layout")
        self.pictures_card_layout.setContentsMargins(10, 10, 10, 10)
        self.pictures_layout = QHBoxLayout()
        self.pictures_layout.setSpacing(16)
        self.pictures_layout.setObjectName(u"pictures_layout")
        self.picture_all_layout = QVBoxLayout()
        self.picture_all_layout.setSpacing(4)
        self.picture_all_layout.setObjectName(u"picture_all_layout")
        self.label = QLabel(self.pictures_card)
        self.label.setObjectName(u"label")
        self.label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.picture_all_layout.addWidget(self.label)

        self.picture_all_caption_label = QLabel(self.pictures_card)
        self.picture_all_caption_label.setObjectName(u"picture_all_caption_label")
        font1 = QFont()
        font1.setPointSize(10)
        self.picture_all_caption_label.setFont(font1)
        self.picture_all_caption_label.setWordWrap(True)
        self.picture_all_caption_label.setProperty(u"variant", u"help")

        self.picture_all_layout.addWidget(self.picture_all_caption_label)


        self.pictures_layout.addLayout(self.picture_all_layout)

        self.picture_mean_layout = QVBoxLayout()
        self.picture_mean_layout.setSpacing(4)
        self.picture_mean_layout.setObjectName(u"picture_mean_layout")
        self.label_3 = QLabel(self.pictures_card)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.picture_mean_layout.addWidget(self.label_3)

        self.picture_mean_caption_label = QLabel(self.pictures_card)
        self.picture_mean_caption_label.setObjectName(u"picture_mean_caption_label")
        self.picture_mean_caption_label.setFont(font1)
        self.picture_mean_caption_label.setWordWrap(True)
        self.picture_mean_caption_label.setProperty(u"variant", u"help")

        self.picture_mean_layout.addWidget(self.picture_mean_caption_label)


        self.pictures_layout.addLayout(self.picture_mean_layout)

        self.pictures_spacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.pictures_layout.addItem(self.pictures_spacer)


        self.pictures_card_layout.addLayout(self.pictures_layout)


        self.content_layout.addWidget(self.pictures_card)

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
        font2 = QFont()
        font2.setPointSize(15)
        font2.setBold(True)
        self.steps_title_label.setFont(font2)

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
        self.step_1_number_label.setFont(font1)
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
        self.step_2_number_label.setFont(font1)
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
        self.step_3_number_label.setFont(font1)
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
        self.step_4_number_label.setFont(font1)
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
        self.step_5_number_label.setFont(font1)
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

        self.step_line_6 = QFrame(self.steps_card)
        self.step_line_6.setObjectName(u"step_line_6")
        self.step_line_6.setFrameShape(QFrame.Shape.HLine)
        self.step_line_6.setFrameShadow(QFrame.Shadow.Plain)

        self.steps_grid.addWidget(self.step_line_6, 9, 0, 1, 4)

        self.step_6_number_label = QLabel(self.steps_card)
        self.step_6_number_label.setObjectName(u"step_6_number_label")
        self.step_6_number_label.setFont(font1)
        self.step_6_number_label.setProperty(u"variant", u"step_number")
        self.step_6_number_label.setMinimumSize(QSize(24, 24))
        self.step_6_number_label.setMaximumSize(QSize(24, 24))
        self.step_6_number_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.steps_grid.addWidget(self.step_6_number_label, 10, 0, 1, 1, Qt.AlignmentFlag.AlignTop)

        self.step_6_name_label = QLabel(self.steps_card)
        self.step_6_name_label.setObjectName(u"step_6_name_label")
        self.step_6_name_label.setFont(font3)
        self.step_6_name_label.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignTop)

        self.steps_grid.addWidget(self.step_6_name_label, 10, 1, 1, 1)

        self.step_6_label = QLabel(self.steps_card)
        self.step_6_label.setObjectName(u"step_6_label")
        self.step_6_label.setWordWrap(True)
        self.step_6_label.setProperty(u"variant", u"help")
        self.step_6_label.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignTop)

        self.steps_grid.addWidget(self.step_6_label, 10, 3, 1, 1)

        self.steps_grid.setColumnStretch(3, 1)

        self.steps_card_layout.addLayout(self.steps_grid)


        self.steps_section_layout.addWidget(self.steps_card)


        self.content_layout.addLayout(self.steps_section_layout)

        self.files_section_layout = QVBoxLayout()
        self.files_section_layout.setSpacing(8)
        self.files_section_layout.setObjectName(u"files_section_layout")
        self.files_title_label = QLabel(self.content_widget)
        self.files_title_label.setObjectName(u"files_title_label")
        self.files_title_label.setFont(font2)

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
        self.file_1_name_label.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignTop)

        self.files_grid.addWidget(self.file_1_name_label, 0, 0, 1, 1)

        self.file_1_label = QLabel(self.files_card)
        self.file_1_label.setObjectName(u"file_1_label")
        self.file_1_label.setWordWrap(True)

        self.files_grid.addWidget(self.file_1_label, 0, 1, 1, 1)

        self.file_2_name_label = QLabel(self.files_card)
        self.file_2_name_label.setObjectName(u"file_2_name_label")
        self.file_2_name_label.setFont(font3)
        self.file_2_name_label.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignTop)

        self.files_grid.addWidget(self.file_2_name_label, 1, 0, 1, 1)

        self.file_2_label = QLabel(self.files_card)
        self.file_2_label.setObjectName(u"file_2_label")
        self.file_2_label.setWordWrap(True)

        self.files_grid.addWidget(self.file_2_label, 1, 1, 1, 1)

        self.file_3_name_label = QLabel(self.files_card)
        self.file_3_name_label.setObjectName(u"file_3_name_label")
        self.file_3_name_label.setFont(font3)
        self.file_3_name_label.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignTop)

        self.files_grid.addWidget(self.file_3_name_label, 2, 0, 1, 1)

        self.file_3_label = QLabel(self.files_card)
        self.file_3_label.setObjectName(u"file_3_label")
        self.file_3_label.setTextFormat(Qt.TextFormat.RichText)
        self.file_3_label.setWordWrap(True)

        self.files_grid.addWidget(self.file_3_label, 2, 1, 1, 1)

        self.file_4_name_label = QLabel(self.files_card)
        self.file_4_name_label.setObjectName(u"file_4_name_label")
        self.file_4_name_label.setFont(font3)
        self.file_4_name_label.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignTop)

        self.files_grid.addWidget(self.file_4_name_label, 3, 0, 1, 1)

        self.file_4_label = QLabel(self.files_card)
        self.file_4_label.setObjectName(u"file_4_label")
        self.file_4_label.setWordWrap(True)

        self.files_grid.addWidget(self.file_4_label, 3, 1, 1, 1)

        self.files_grid.setColumnStretch(1, 1)

        self.files_card_layout.addLayout(self.files_grid)


        self.files_section_layout.addWidget(self.files_card)


        self.content_layout.addLayout(self.files_section_layout)


        self.content_row.addWidget(self.content_widget)

        self.content_spacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.content_row.addItem(self.content_spacer)

        self.content_row.setStretch(0, 1)

        self.verticalLayout.addLayout(self.content_row)

        self.verticalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer)


        self.retranslateUi(SWImages)

        QMetaObject.connectSlotsByName(SWImages)
    # setupUi

    def retranslateUi(self, SWImages):
        SWImages.setWindowTitle("")
        self.title_label.setText(QCoreApplication.translate("SWImages", u"Visualize Slow Waves", None))
        self.subtitle_label.setText(QCoreApplication.translate("SWImages", u"Generates pictures of the slow wave (SW) signal curves, for each subject or for the cohort.", None))
        self.label.setText("")
        self.picture_all_caption_label.setText(QCoreApplication.translate("SWImages", u"All the slow waves of a channel, in two categories.", None))
        self.label_3.setText("")
        self.picture_mean_caption_label.setText(QCoreApplication.translate("SWImages", u"The mean and standard deviation (STD) of each category.", None))
        self.before_info_label.setText(QCoreApplication.translate("SWImages", u"<b>Before you start</b><br/>Detect the slow waves in the selected channels with \"Detect Slow Waves\", with \"Characteristics of each slow wave\" checked in its step \"Output Files\". This tool needs the slow wave annotations saved in the annotation files and the characteristics files.", None))
        self.steps_title_label.setText(QCoreApplication.translate("SWImages", u"What you will do", None))
        self.step_1_number_label.setText(QCoreApplication.translate("SWImages", u"1", None))
        self.step_1_name_label.setText(QCoreApplication.translate("SWImages", u"Input Files", None))
        self.step_1_label.setText(QCoreApplication.translate("SWImages", u"Add the PSG files, then select the montage and the channels of each file.", None))
        self.step_2_number_label.setText(QCoreApplication.translate("SWImages", u"2", None))
        self.step_2_name_label.setText(QCoreApplication.translate("SWImages", u"Group Definition", None))
        self.step_2_label.setText(QCoreApplication.translate("SWImages", u"Assign a group to each PSG file.", None))
        self.step_3_number_label.setText(QCoreApplication.translate("SWImages", u"3", None))
        self.step_3_name_label.setText(QCoreApplication.translate("SWImages", u"SW Characteristics", None))
        self.step_3_label.setText(QCoreApplication.translate("SWImages", u"Choose the folder of the slow wave characteristics files.", None))
        self.step_4_number_label.setText(QCoreApplication.translate("SWImages", u"4", None))
        self.step_4_name_label.setText(QCoreApplication.translate("SWImages", u"SW Annotation", None))
        self.step_4_label.setText(QCoreApplication.translate("SWImages", u"Select the slow wave annotation of each PSG file.", None))
        self.step_5_number_label.setText(QCoreApplication.translate("SWImages", u"5", None))
        self.step_5_name_label.setText(QCoreApplication.translate("SWImages", u"ROIs", None))
        self.step_5_label.setText(QCoreApplication.translate("SWImages", u"Add regions of interest (ROIs) and select the channels or ROIs to display.", None))
        self.step_6_number_label.setText(QCoreApplication.translate("SWImages", u"6", None))
        self.step_6_name_label.setText(QCoreApplication.translate("SWImages", u"Output Files", None))
        self.step_6_label.setText(QCoreApplication.translate("SWImages", u"Choose the pictures to generate, the display and axes options, then the output folder.", None))
        self.files_title_label.setText(QCoreApplication.translate("SWImages", u"Accepted files", None))
        self.file_1_name_label.setText(QCoreApplication.translate("SWImages", u"EDF", None))
        self.file_1_label.setText(QCoreApplication.translate("SWImages", u"The .edf file and its annotation file (a .tsv file in the Snooz format) have the same filename and are in the same directory.", None))
        self.file_2_name_label.setText(QCoreApplication.translate("SWImages", u"Stellate", None))
        self.file_2_label.setText(QCoreApplication.translate("SWImages", u"The .sig and .sts files have the same filename and are in the same directory.", None))
        self.file_3_name_label.setText(QCoreApplication.translate("SWImages", u"NATUS", None))
        self.file_3_label.setText(QCoreApplication.translate("SWImages", u"The entire NATUS subject folder is required <i>(for CEAMS users)</i>.", None))
        self.file_4_name_label.setText(QCoreApplication.translate("SWImages", u"Slow wave characteristics", None))
        self.file_4_label.setText(QCoreApplication.translate("SWImages", u"The files written by \"Detect Slow Waves\" (.tsv), one per PSG file.", None))
    # retranslateUi

