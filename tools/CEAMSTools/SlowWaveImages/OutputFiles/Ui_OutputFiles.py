# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'Ui_OutputFiles.ui'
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
from PySide6.QtWidgets import (QApplication, QButtonGroup, QCheckBox, QFrame,
    QHBoxLayout, QLabel, QLineEdit, QPushButton,
    QRadioButton, QSizePolicy, QSpacerItem, QVBoxLayout,
    QWidget)

from CEAMSTools.SlowWaveImages.OutputFiles.DecimalSpinBox import DecimalSpinBox
import themes_rc

class Ui_OutputFiles(object):
    def setupUi(self, OutputFiles):
        if not OutputFiles.objectName():
            OutputFiles.setObjectName(u"OutputFiles")
        OutputFiles.resize(900, 700)
        self.verticalLayout = QVBoxLayout(OutputFiles)
        self.verticalLayout.setSpacing(16)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(19, 12, 19, 12)
        self.header_layout = QVBoxLayout()
        self.header_layout.setSpacing(6)
        self.header_layout.setObjectName(u"header_layout")
        self.title_label = QLabel(OutputFiles)
        self.title_label.setObjectName(u"title_label")
        font = QFont()
        font.setPointSize(18)
        font.setBold(True)
        self.title_label.setFont(font)

        self.header_layout.addWidget(self.title_label)

        self.subtitle_label = QLabel(OutputFiles)
        self.subtitle_label.setObjectName(u"subtitle_label")
        self.subtitle_label.setWordWrap(True)
        self.subtitle_label.setProperty(u"variant", u"help")

        self.header_layout.addWidget(self.subtitle_label)


        self.verticalLayout.addLayout(self.header_layout)

        self.subject_card = QFrame(OutputFiles)
        self.subject_card.setObjectName(u"subject_card")
        self.subject_card.setFrameShape(QFrame.Shape.StyledPanel)
        self.subject_card.setFrameShadow(QFrame.Shadow.Raised)
        self.subject_card_layout = QVBoxLayout(self.subject_card)
        self.subject_card_layout.setSpacing(10)
        self.subject_card_layout.setObjectName(u"subject_card_layout")
        self.subject_card_layout.setContentsMargins(10, 10, 10, 10)
        self.checkBox_enable_subject = QCheckBox(self.subject_card)
        self.checkBox_enable_subject.setObjectName(u"checkBox_enable_subject")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.checkBox_enable_subject.sizePolicy().hasHeightForWidth())
        self.checkBox_enable_subject.setSizePolicy(sizePolicy)
        font1 = QFont()
        font1.setBold(False)
        font1.setItalic(False)
        self.checkBox_enable_subject.setFont(font1)

        self.subject_card_layout.addWidget(self.checkBox_enable_subject)

        self.subject_help_label = QLabel(self.subject_card)
        self.subject_help_label.setObjectName(u"subject_help_label")
        font2 = QFont()
        font2.setPointSize(10)
        self.subject_help_label.setFont(font2)
        self.subject_help_label.setWordWrap(True)
        self.subject_help_label.setIndent(26)
        self.subject_help_label.setProperty(u"variant", u"help")

        self.subject_card_layout.addWidget(self.subject_help_label)

        self.subject_options_layout = QHBoxLayout()
        self.subject_options_layout.setSpacing(24)
        self.subject_options_layout.setObjectName(u"subject_options_layout")
        self.subject_options_layout.setContentsMargins(26, 4, 0, 0)
        self.subject_avg_layout = QVBoxLayout()
        self.subject_avg_layout.setSpacing(4)
        self.subject_avg_layout.setObjectName(u"subject_avg_layout")
        self.radioButton_subject_avg = QRadioButton(self.subject_card)
        self.buttonGroup_subject_pics = QButtonGroup(OutputFiles)
        self.buttonGroup_subject_pics.setObjectName(u"buttonGroup_subject_pics")
        self.buttonGroup_subject_pics.addButton(self.radioButton_subject_avg)
        self.radioButton_subject_avg.setObjectName(u"radioButton_subject_avg")
        self.radioButton_subject_avg.setEnabled(False)
        sizePolicy.setHeightForWidth(self.radioButton_subject_avg.sizePolicy().hasHeightForWidth())
        self.radioButton_subject_avg.setSizePolicy(sizePolicy)
        self.radioButton_subject_avg.setChecked(True)

        self.subject_avg_layout.addWidget(self.radioButton_subject_avg)

        self.label_9 = QLabel(self.subject_card)
        self.label_9.setObjectName(u"label_9")
        self.label_9.setFont(font2)
        self.label_9.setWordWrap(True)
        self.label_9.setIndent(26)
        self.label_9.setProperty(u"variant", u"help")

        self.subject_avg_layout.addWidget(self.label_9)

        self.subject_avg_spacer = QSpacerItem(40, 20, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.subject_avg_layout.addItem(self.subject_avg_spacer)

        self.label_subject_pic_mean_layout = QVBoxLayout()
        self.label_subject_pic_mean_layout.setSpacing(4)
        self.label_subject_pic_mean_layout.setObjectName(u"label_subject_pic_mean_layout")
        self.label_subject_pic_mean = QLabel(self.subject_card)
        self.label_subject_pic_mean.setObjectName(u"label_subject_pic_mean")
        self.label_subject_pic_mean.setFrameShape(QFrame.Shape.NoFrame)
        self.label_subject_pic_mean.setScaledContents(False)

        self.label_subject_pic_mean_layout.addWidget(self.label_subject_pic_mean)

        self.label_17 = QLabel(self.subject_card)
        self.label_17.setObjectName(u"label_17")
        self.label_17.setFont(font2)
        self.label_17.setWordWrap(True)
        self.label_17.setProperty(u"variant", u"help")

        self.label_subject_pic_mean_layout.addWidget(self.label_17)


        self.subject_avg_layout.addLayout(self.label_subject_pic_mean_layout)


        self.subject_options_layout.addLayout(self.subject_avg_layout)

        self.subject_sel_layout = QVBoxLayout()
        self.subject_sel_layout.setSpacing(4)
        self.subject_sel_layout.setObjectName(u"subject_sel_layout")
        self.radioButton_subject_sel = QRadioButton(self.subject_card)
        self.buttonGroup_subject_pics.addButton(self.radioButton_subject_sel)
        self.radioButton_subject_sel.setObjectName(u"radioButton_subject_sel")
        self.radioButton_subject_sel.setEnabled(False)
        sizePolicy.setHeightForWidth(self.radioButton_subject_sel.sizePolicy().hasHeightForWidth())
        self.radioButton_subject_sel.setSizePolicy(sizePolicy)

        self.subject_sel_layout.addWidget(self.radioButton_subject_sel)

        self.label_10 = QLabel(self.subject_card)
        self.label_10.setObjectName(u"label_10")
        self.label_10.setFont(font2)
        self.label_10.setWordWrap(True)
        self.label_10.setIndent(26)
        self.label_10.setProperty(u"variant", u"help")

        self.subject_sel_layout.addWidget(self.label_10)

        self.subject_sel_spacer = QSpacerItem(40, 20, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.subject_sel_layout.addItem(self.subject_sel_spacer)

        self.label_subject_pic_all_layout = QVBoxLayout()
        self.label_subject_pic_all_layout.setSpacing(4)
        self.label_subject_pic_all_layout.setObjectName(u"label_subject_pic_all_layout")
        self.label_subject_pic_all = QLabel(self.subject_card)
        self.label_subject_pic_all.setObjectName(u"label_subject_pic_all")
        self.label_subject_pic_all.setFrameShape(QFrame.Shape.NoFrame)
        self.label_subject_pic_all.setScaledContents(False)

        self.label_subject_pic_all_layout.addWidget(self.label_subject_pic_all)

        self.label_18 = QLabel(self.subject_card)
        self.label_18.setObjectName(u"label_18")
        self.label_18.setFont(font2)
        self.label_18.setWordWrap(True)
        self.label_18.setProperty(u"variant", u"help")

        self.label_subject_pic_all_layout.addWidget(self.label_18)


        self.subject_sel_layout.addLayout(self.label_subject_pic_all_layout)


        self.subject_options_layout.addLayout(self.subject_sel_layout)

        self.subject_options_layout.setStretch(0, 1)
        self.subject_options_layout.setStretch(1, 1)

        self.subject_card_layout.addLayout(self.subject_options_layout)


        self.verticalLayout.addWidget(self.subject_card)

        self.cohort_card = QFrame(OutputFiles)
        self.cohort_card.setObjectName(u"cohort_card")
        self.cohort_card.setFrameShape(QFrame.Shape.StyledPanel)
        self.cohort_card.setFrameShadow(QFrame.Shadow.Raised)
        self.cohort_card_layout = QVBoxLayout(self.cohort_card)
        self.cohort_card_layout.setSpacing(10)
        self.cohort_card_layout.setObjectName(u"cohort_card_layout")
        self.cohort_card_layout.setContentsMargins(10, 10, 10, 10)
        self.label_2 = QLabel(self.cohort_card)
        self.label_2.setObjectName(u"label_2")
        font3 = QFont()
        font3.setBold(True)
        self.label_2.setFont(font3)

        self.cohort_card_layout.addWidget(self.label_2)

        self.cohort_help_label = QLabel(self.cohort_card)
        self.cohort_help_label.setObjectName(u"cohort_help_label")
        self.cohort_help_label.setWordWrap(True)
        self.cohort_help_label.setProperty(u"variant", u"help")

        self.cohort_card_layout.addWidget(self.cohort_help_label)

        self.label_3 = QLabel(self.cohort_card)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setFont(font3)

        self.cohort_card_layout.addWidget(self.label_3)

        self.display_options_layout = QHBoxLayout()
        self.display_options_layout.setSpacing(24)
        self.display_options_layout.setObjectName(u"display_options_layout")
        self.display_mean_layout = QVBoxLayout()
        self.display_mean_layout.setSpacing(8)
        self.display_mean_layout.setObjectName(u"display_mean_layout")
        self.mean_options = QVBoxLayout()
        self.mean_options.setSpacing(8)
        self.mean_options.setObjectName(u"mean_options")
        self.mean_options_1_layout = QVBoxLayout()
        self.mean_options_1_layout.setSpacing(2)
        self.mean_options_1_layout.setObjectName(u"mean_options_1_layout")
        self.radioButton_meanstd = QRadioButton(self.cohort_card)
        self.buttonGroup_mean = QButtonGroup(OutputFiles)
        self.buttonGroup_mean.setObjectName(u"buttonGroup_mean")
        self.buttonGroup_mean.addButton(self.radioButton_meanstd)
        self.radioButton_meanstd.setObjectName(u"radioButton_meanstd")
        sizePolicy.setHeightForWidth(self.radioButton_meanstd.sizePolicy().hasHeightForWidth())
        self.radioButton_meanstd.setSizePolicy(sizePolicy)
        self.radioButton_meanstd.setMinimumSize(QSize(0, 0))
        self.radioButton_meanstd.setChecked(True)

        self.mean_options_1_layout.addWidget(self.radioButton_meanstd)

        self.meanstd_help_label = QLabel(self.cohort_card)
        self.meanstd_help_label.setObjectName(u"meanstd_help_label")
        self.meanstd_help_label.setFont(font2)
        self.meanstd_help_label.setWordWrap(True)
        self.meanstd_help_label.setIndent(26)
        self.meanstd_help_label.setProperty(u"variant", u"help")

        self.mean_options_1_layout.addWidget(self.meanstd_help_label)


        self.mean_options.addLayout(self.mean_options_1_layout)

        self.mean_options_line_1 = QFrame(self.cohort_card)
        self.mean_options_line_1.setObjectName(u"mean_options_line_1")
        self.mean_options_line_1.setFrameShape(QFrame.Shape.HLine)
        self.mean_options_line_1.setFrameShadow(QFrame.Shadow.Plain)

        self.mean_options.addWidget(self.mean_options_line_1)

        self.mean_options_2_layout = QVBoxLayout()
        self.mean_options_2_layout.setSpacing(2)
        self.mean_options_2_layout.setObjectName(u"mean_options_2_layout")
        self.radioButton_mean = QRadioButton(self.cohort_card)
        self.buttonGroup_mean.addButton(self.radioButton_mean)
        self.radioButton_mean.setObjectName(u"radioButton_mean")

        self.mean_options_2_layout.addWidget(self.radioButton_mean)

        self.mean_help_label = QLabel(self.cohort_card)
        self.mean_help_label.setObjectName(u"mean_help_label")
        self.mean_help_label.setFont(font2)
        self.mean_help_label.setWordWrap(True)
        self.mean_help_label.setIndent(26)
        self.mean_help_label.setProperty(u"variant", u"help")

        self.mean_options_2_layout.addWidget(self.mean_help_label)


        self.mean_options.addLayout(self.mean_options_2_layout)


        self.display_mean_layout.addLayout(self.mean_options)

        self.display_mean_spacer = QSpacerItem(40, 20, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.display_mean_layout.addItem(self.display_mean_spacer)

        self.label_cohort_pic_shade_layout = QVBoxLayout()
        self.label_cohort_pic_shade_layout.setSpacing(4)
        self.label_cohort_pic_shade_layout.setObjectName(u"label_cohort_pic_shade_layout")
        self.label_cohort_pic_shade = QLabel(self.cohort_card)
        self.label_cohort_pic_shade.setObjectName(u"label_cohort_pic_shade")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Preferred)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.label_cohort_pic_shade.sizePolicy().hasHeightForWidth())
        self.label_cohort_pic_shade.setSizePolicy(sizePolicy1)
        self.label_cohort_pic_shade.setMinimumSize(QSize(0, 0))
        self.label_cohort_pic_shade.setMaximumSize(QSize(16777215, 16777215))
        self.label_cohort_pic_shade.setFrameShape(QFrame.Shape.NoFrame)
        self.label_cohort_pic_shade.setScaledContents(False)

        self.label_cohort_pic_shade_layout.addWidget(self.label_cohort_pic_shade)

        self.label_6 = QLabel(self.cohort_card)
        self.label_6.setObjectName(u"label_6")
        self.label_6.setFont(font2)
        self.label_6.setWordWrap(True)
        self.label_6.setProperty(u"variant", u"help")

        self.label_cohort_pic_shade_layout.addWidget(self.label_6)


        self.display_mean_layout.addLayout(self.label_cohort_pic_shade_layout)


        self.display_options_layout.addLayout(self.display_mean_layout)

        self.display_all_layout = QVBoxLayout()
        self.display_all_layout.setSpacing(4)
        self.display_all_layout.setObjectName(u"display_all_layout")
        self.radioButton_all = QRadioButton(self.cohort_card)
        self.buttonGroup_mean.addButton(self.radioButton_all)
        self.radioButton_all.setObjectName(u"radioButton_all")

        self.display_all_layout.addWidget(self.radioButton_all)

        self.all_help_label = QLabel(self.cohort_card)
        self.all_help_label.setObjectName(u"all_help_label")
        self.all_help_label.setFont(font2)
        self.all_help_label.setWordWrap(True)
        self.all_help_label.setIndent(26)
        self.all_help_label.setProperty(u"variant", u"help")

        self.display_all_layout.addWidget(self.all_help_label)

        self.display_all_spacer = QSpacerItem(40, 20, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.display_all_layout.addItem(self.display_all_spacer)

        self.label_cohort_pic_all_layout = QVBoxLayout()
        self.label_cohort_pic_all_layout.setSpacing(4)
        self.label_cohort_pic_all_layout.setObjectName(u"label_cohort_pic_all_layout")
        self.label_cohort_pic_all = QLabel(self.cohort_card)
        self.label_cohort_pic_all.setObjectName(u"label_cohort_pic_all")
        self.label_cohort_pic_all.setEnabled(True)
        sizePolicy1.setHeightForWidth(self.label_cohort_pic_all.sizePolicy().hasHeightForWidth())
        self.label_cohort_pic_all.setSizePolicy(sizePolicy1)
        self.label_cohort_pic_all.setMinimumSize(QSize(0, 0))
        self.label_cohort_pic_all.setMaximumSize(QSize(16777215, 16777215))
        self.label_cohort_pic_all.setFrameShape(QFrame.Shape.NoFrame)
        self.label_cohort_pic_all.setScaledContents(False)
        self.label_cohort_pic_all.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)

        self.label_cohort_pic_all_layout.addWidget(self.label_cohort_pic_all)

        self.label_7 = QLabel(self.cohort_card)
        self.label_7.setObjectName(u"label_7")
        self.label_7.setFont(font2)
        self.label_7.setWordWrap(True)
        self.label_7.setProperty(u"variant", u"help")

        self.label_cohort_pic_all_layout.addWidget(self.label_7)


        self.display_all_layout.addLayout(self.label_cohort_pic_all_layout)


        self.display_options_layout.addLayout(self.display_all_layout)

        self.display_options_layout.setStretch(0, 1)
        self.display_options_layout.setStretch(1, 1)

        self.cohort_card_layout.addLayout(self.display_options_layout)

        self.cohort_line = QFrame(self.cohort_card)
        self.cohort_line.setObjectName(u"cohort_line")
        self.cohort_line.setFrameShape(QFrame.Shape.HLine)
        self.cohort_line.setFrameShadow(QFrame.Shadow.Plain)

        self.cohort_card_layout.addWidget(self.cohort_line)

        self.checkBox_cohort_avg = QCheckBox(self.cohort_card)
        self.checkBox_cohort_avg.setObjectName(u"checkBox_cohort_avg")
        sizePolicy.setHeightForWidth(self.checkBox_cohort_avg.sizePolicy().hasHeightForWidth())
        self.checkBox_cohort_avg.setSizePolicy(sizePolicy)
        self.checkBox_cohort_avg.setChecked(True)

        self.cohort_card_layout.addWidget(self.checkBox_cohort_avg)

        self.label_11 = QLabel(self.cohort_card)
        self.label_11.setObjectName(u"label_11")
        self.label_11.setFont(font2)
        self.label_11.setWordWrap(True)
        self.label_11.setIndent(26)
        self.label_11.setProperty(u"variant", u"help")

        self.cohort_card_layout.addWidget(self.label_11)

        self.checkBox_cohort_sel = QCheckBox(self.cohort_card)
        self.checkBox_cohort_sel.setObjectName(u"checkBox_cohort_sel")
        sizePolicy.setHeightForWidth(self.checkBox_cohort_sel.sizePolicy().hasHeightForWidth())
        self.checkBox_cohort_sel.setSizePolicy(sizePolicy)

        self.cohort_card_layout.addWidget(self.checkBox_cohort_sel)

        self.label_12 = QLabel(self.cohort_card)
        self.label_12.setObjectName(u"label_12")
        self.label_12.setFont(font2)
        self.label_12.setWordWrap(True)
        self.label_12.setIndent(26)
        self.label_12.setProperty(u"variant", u"help")

        self.cohort_card_layout.addWidget(self.label_12)


        self.verticalLayout.addWidget(self.cohort_card)

        self.category_card = QFrame(OutputFiles)
        self.category_card.setObjectName(u"category_card")
        self.category_card.setFrameShape(QFrame.Shape.StyledPanel)
        self.category_card.setFrameShadow(QFrame.Shadow.Raised)
        self.category_card_layout = QVBoxLayout(self.category_card)
        self.category_card_layout.setSpacing(10)
        self.category_card_layout.setObjectName(u"category_card_layout")
        self.category_card_layout.setContentsMargins(10, 10, 10, 10)
        self.label_8 = QLabel(self.category_card)
        self.label_8.setObjectName(u"label_8")
        self.label_8.setFont(font3)

        self.category_card_layout.addWidget(self.label_8)

        self.checkBox_category = QCheckBox(self.category_card)
        self.checkBox_category.setObjectName(u"checkBox_category")
        sizePolicy.setHeightForWidth(self.checkBox_category.sizePolicy().hasHeightForWidth())
        self.checkBox_category.setSizePolicy(sizePolicy)

        self.category_card_layout.addWidget(self.checkBox_category)

        self.category_help_label = QLabel(self.category_card)
        self.category_help_label.setObjectName(u"category_help_label")
        self.category_help_label.setFont(font2)
        self.category_help_label.setWordWrap(True)
        self.category_help_label.setIndent(26)
        self.category_help_label.setProperty(u"variant", u"help")

        self.category_card_layout.addWidget(self.category_help_label)


        self.verticalLayout.addWidget(self.category_card)

        self.axes_card = QFrame(OutputFiles)
        self.axes_card.setObjectName(u"axes_card")
        self.axes_card.setFrameShape(QFrame.Shape.StyledPanel)
        self.axes_card.setFrameShadow(QFrame.Shadow.Raised)
        self.axes_card_layout = QVBoxLayout(self.axes_card)
        self.axes_card_layout.setSpacing(10)
        self.axes_card_layout.setObjectName(u"axes_card_layout")
        self.axes_card_layout.setContentsMargins(10, 10, 10, 10)
        self.label = QLabel(self.axes_card)
        self.label.setObjectName(u"label")
        self.label.setFont(font3)

        self.axes_card_layout.addWidget(self.label)

        self.checkBox_inverse = QCheckBox(self.axes_card)
        self.checkBox_inverse.setObjectName(u"checkBox_inverse")
        sizePolicy.setHeightForWidth(self.checkBox_inverse.sizePolicy().hasHeightForWidth())
        self.checkBox_inverse.setSizePolicy(sizePolicy)

        self.axes_card_layout.addWidget(self.checkBox_inverse)

        self.axis_layout = QVBoxLayout()
        self.axis_layout.setSpacing(6)
        self.axis_layout.setObjectName(u"axis_layout")
        self.checkBox_force_axis = QCheckBox(self.axes_card)
        self.checkBox_force_axis.setObjectName(u"checkBox_force_axis")
        sizePolicy.setHeightForWidth(self.checkBox_force_axis.sizePolicy().hasHeightForWidth())
        self.checkBox_force_axis.setSizePolicy(sizePolicy)

        self.axis_layout.addWidget(self.checkBox_force_axis)

        self.limits_layout = QHBoxLayout()
        self.limits_layout.setSpacing(8)
        self.limits_layout.setObjectName(u"limits_layout")
        self.limits_layout.setContentsMargins(26, 0, 0, 0)
        self.label_13 = QLabel(self.axes_card)
        self.label_13.setObjectName(u"label_13")

        self.limits_layout.addWidget(self.label_13)

        self.doubleSpinBox_xmin = DecimalSpinBox(self.axes_card)
        self.doubleSpinBox_xmin.setObjectName(u"doubleSpinBox_xmin")
        self.doubleSpinBox_xmin.setEnabled(False)
        self.doubleSpinBox_xmin.setDecimals(2)
        self.doubleSpinBox_xmin.setMinimum(-10.000000000000000)
        self.doubleSpinBox_xmin.setMaximum(10.000000000000000)
        self.doubleSpinBox_xmin.setSingleStep(0.500000000000000)

        self.limits_layout.addWidget(self.doubleSpinBox_xmin)

        self.label_14 = QLabel(self.axes_card)
        self.label_14.setObjectName(u"label_14")

        self.limits_layout.addWidget(self.label_14)

        self.doubleSpinBox_xmax = DecimalSpinBox(self.axes_card)
        self.doubleSpinBox_xmax.setObjectName(u"doubleSpinBox_xmax")
        self.doubleSpinBox_xmax.setEnabled(False)
        self.doubleSpinBox_xmax.setDecimals(2)
        self.doubleSpinBox_xmax.setMinimum(-10.000000000000000)
        self.doubleSpinBox_xmax.setMaximum(10.000000000000000)
        self.doubleSpinBox_xmax.setSingleStep(0.500000000000000)

        self.limits_layout.addWidget(self.doubleSpinBox_xmax)

        self.label_15 = QLabel(self.axes_card)
        self.label_15.setObjectName(u"label_15")

        self.limits_layout.addWidget(self.label_15)

        self.doubleSpinBox_ymin = DecimalSpinBox(self.axes_card)
        self.doubleSpinBox_ymin.setObjectName(u"doubleSpinBox_ymin")
        self.doubleSpinBox_ymin.setEnabled(False)
        self.doubleSpinBox_ymin.setDecimals(0)
        self.doubleSpinBox_ymin.setMinimum(-500.000000000000000)
        self.doubleSpinBox_ymin.setMaximum(500.000000000000000)
        self.doubleSpinBox_ymin.setSingleStep(50.000000000000000)

        self.limits_layout.addWidget(self.doubleSpinBox_ymin)

        self.label_16 = QLabel(self.axes_card)
        self.label_16.setObjectName(u"label_16")

        self.limits_layout.addWidget(self.label_16)

        self.doubleSpinBox_ymax = DecimalSpinBox(self.axes_card)
        self.doubleSpinBox_ymax.setObjectName(u"doubleSpinBox_ymax")
        self.doubleSpinBox_ymax.setEnabled(False)
        self.doubleSpinBox_ymax.setDecimals(0)
        self.doubleSpinBox_ymax.setMinimum(-500.000000000000000)
        self.doubleSpinBox_ymax.setMaximum(500.000000000000000)
        self.doubleSpinBox_ymax.setSingleStep(50.000000000000000)

        self.limits_layout.addWidget(self.doubleSpinBox_ymax)

        self.limits_spacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.limits_layout.addItem(self.limits_spacer)


        self.axis_layout.addLayout(self.limits_layout)


        self.axes_card_layout.addLayout(self.axis_layout)


        self.verticalLayout.addWidget(self.axes_card)

        self.output_card = QFrame(OutputFiles)
        self.output_card.setObjectName(u"output_card")
        self.output_card.setFrameShape(QFrame.Shape.StyledPanel)
        self.output_card.setFrameShadow(QFrame.Shadow.Raised)
        self.output_card_layout = QVBoxLayout(self.output_card)
        self.output_card_layout.setSpacing(10)
        self.output_card_layout.setObjectName(u"output_card_layout")
        self.output_card_layout.setContentsMargins(10, 10, 10, 10)
        self.label_4 = QLabel(self.output_card)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setFont(font3)

        self.output_card_layout.addWidget(self.label_4)

        self.output_layout = QHBoxLayout()
        self.output_layout.setSpacing(8)
        self.output_layout.setObjectName(u"output_layout")
        self.lineEdit_output = QLineEdit(self.output_card)
        self.lineEdit_output.setObjectName(u"lineEdit_output")
        self.lineEdit_output.setMinimumSize(QSize(0, 0))
        self.lineEdit_output.setMaximumSize(QSize(900, 16777215))

        self.output_layout.addWidget(self.lineEdit_output)

        self.pushButton_choose = QPushButton(self.output_card)
        self.pushButton_choose.setObjectName(u"pushButton_choose")
        self.pushButton_choose.setMinimumSize(QSize(80, 0))
        self.pushButton_choose.setMaximumSize(QSize(50, 16777215))

        self.output_layout.addWidget(self.pushButton_choose)


        self.output_card_layout.addLayout(self.output_layout)

        self.label_5 = QLabel(self.output_card)
        self.label_5.setObjectName(u"label_5")
        self.label_5.setFont(font2)
        self.label_5.setWordWrap(True)
        self.label_5.setProperty(u"variant", u"help")

        self.output_card_layout.addWidget(self.label_5)


        self.verticalLayout.addWidget(self.output_card)

        self.about_pictures_layout = QVBoxLayout()
        self.about_pictures_layout.setSpacing(6)
        self.about_pictures_layout.setObjectName(u"about_pictures_layout")
        self.about_pictures_title_label = QLabel(OutputFiles)
        self.about_pictures_title_label.setObjectName(u"about_pictures_title_label")
        self.about_pictures_title_label.setFont(font3)

        self.about_pictures_layout.addWidget(self.about_pictures_title_label)

        self.about_pictures_label = QLabel(OutputFiles)
        self.about_pictures_label.setObjectName(u"about_pictures_label")
        self.about_pictures_label.setTextFormat(Qt.TextFormat.RichText)
        self.about_pictures_label.setWordWrap(True)
        self.about_pictures_label.setProperty(u"variant", u"help")

        self.about_pictures_layout.addWidget(self.about_pictures_label)


        self.verticalLayout.addLayout(self.about_pictures_layout)


        self.retranslateUi(OutputFiles)
        self.pushButton_choose.clicked.connect(OutputFiles.choose_slot)
        self.checkBox_cohort_avg.clicked.connect(OutputFiles.out_options_slot)
        self.checkBox_cohort_sel.clicked.connect(OutputFiles.out_options_slot)
        self.buttonGroup_mean.buttonClicked.connect(OutputFiles.out_options_slot)
        self.checkBox_force_axis.clicked.connect(OutputFiles.out_options_slot)
        self.checkBox_enable_subject.clicked.connect(OutputFiles.out_options_slot)

        QMetaObject.connectSlotsByName(OutputFiles)
    # setupUi

    def retranslateUi(self, OutputFiles):
        OutputFiles.setWindowTitle("")
        self.title_label.setText(QCoreApplication.translate("OutputFiles", u"Output Files", None))
        self.subtitle_label.setText(QCoreApplication.translate("OutputFiles", u"Define the pictures to generate and the folder to save them in.", None))
        self.checkBox_enable_subject.setText(QCoreApplication.translate("OutputFiles", u"Subject level", None))
        self.subject_help_label.setText(QCoreApplication.translate("OutputFiles", u"Generates pictures for each individual subject.", None))
        self.radioButton_subject_avg.setText(QCoreApplication.translate("OutputFiles", u"One picture per subject", None))
        self.label_9.setText(QCoreApplication.translate("OutputFiles", u"All the channels or ROIs are shown on the same picture, with the mean and standard deviation (STD) across the slow waves of each channel or ROI. Useful for exploring topographic differences.", None))
        self.label_subject_pic_mean.setText("")
        self.label_17.setText(QCoreApplication.translate("OutputFiles", u"Example of a picture showing the averaged slow waves of two channels.", None))
        self.radioButton_subject_sel.setText(QCoreApplication.translate("OutputFiles", u"One picture per channel or ROI", None))
        self.label_10.setText(QCoreApplication.translate("OutputFiles", u"All the slow wave curves are displayed. Useful for exploring the set of slow wave events to identify outliers or artifacts.", None))
        self.label_subject_pic_all.setText("")
        self.label_18.setText(QCoreApplication.translate("OutputFiles", u"Example of a picture showing all the slow waves detected for one channel.", None))
        self.label_2.setText(QCoreApplication.translate("OutputFiles", u"Cohort level", None))
        self.cohort_help_label.setText(QCoreApplication.translate("OutputFiles", u"Generates pictures for the cohort. The groups are all displayed on the same picture.", None))
        self.label_3.setText(QCoreApplication.translate("OutputFiles", u"Display options", None))
        self.radioButton_meanstd.setText(QCoreApplication.translate("OutputFiles", u"MEAN + STD", None))
        self.meanstd_help_label.setText(QCoreApplication.translate("OutputFiles", u"Displays the mean slow wave curve in a bold line and its standard deviation in a shaded area.", None))
        self.radioButton_mean.setText(QCoreApplication.translate("OutputFiles", u"MEAN", None))
        self.mean_help_label.setText(QCoreApplication.translate("OutputFiles", u"Displays only the mean slow wave curve.", None))
        self.label_cohort_pic_shade.setText("")
        self.label_6.setText(QCoreApplication.translate("OutputFiles", u"Example of a picture showing the averaged slow waves of each group. The mean and STD are across the subjects of each group.", None))
        self.radioButton_all.setText(QCoreApplication.translate("OutputFiles", u"All the curves", None))
        self.all_help_label.setText(QCoreApplication.translate("OutputFiles", u"Displays all the slow wave signal curves on the picture.", None))
        self.label_cohort_pic_all.setText("")
        self.label_7.setText(QCoreApplication.translate("OutputFiles", u"Example of a picture showing the averaged slow waves of each recording. The averaged curve is computed across all the channels.", None))
        self.checkBox_cohort_avg.setText(QCoreApplication.translate("OutputFiles", u"One picture per cohort", None))
        self.label_11.setText(QCoreApplication.translate("OutputFiles", u"Each curve is the slow wave averaged across all the selected channels or ROIs, for a group of subjects.", None))
        self.checkBox_cohort_sel.setText(QCoreApplication.translate("OutputFiles", u"One picture per channel or ROI", None))
        self.label_12.setText(QCoreApplication.translate("OutputFiles", u"Each curve is the slow wave of a selected channel or ROI, for a group of subjects.", None))
        self.label_8.setText(QCoreApplication.translate("OutputFiles", u"Slow wave category", None))
        self.checkBox_category.setText(QCoreApplication.translate("OutputFiles", u"Differentiate the slow wave categories", None))
        self.category_help_label.setText(QCoreApplication.translate("OutputFiles", u"Uses patterned colors to distinguish the slow waves with different transition frequencies. Available when \"Classify Slow Waves\" has been run on the data.", None))
        self.label.setText(QCoreApplication.translate("OutputFiles", u"Axes options", None))
        self.checkBox_inverse.setText(QCoreApplication.translate("OutputFiles", u"Inverse the slow wave signal curves to display negative up", None))
#if QT_CONFIG(tooltip)
        self.checkBox_force_axis.setToolTip(QCoreApplication.translate("OutputFiles", u"Enable this option for consistent axes across all pictures and define the axes limits. Otherwise, the axes are automatically determined based on the data.", None))
#endif // QT_CONFIG(tooltip)
        self.checkBox_force_axis.setText(QCoreApplication.translate("OutputFiles", u"Force axis limits", None))
        self.label_13.setText(QCoreApplication.translate("OutputFiles", u"x-min", None))
        self.label_14.setText(QCoreApplication.translate("OutputFiles", u"x-max", None))
        self.label_15.setText(QCoreApplication.translate("OutputFiles", u"y-min", None))
        self.label_16.setText(QCoreApplication.translate("OutputFiles", u"y-max", None))
        self.label_4.setText(QCoreApplication.translate("OutputFiles", u"Output folder", None))
        self.lineEdit_output.setPlaceholderText(QCoreApplication.translate("OutputFiles", u"Select the folder where the pictures will be saved", None))
        self.pushButton_choose.setText(QCoreApplication.translate("OutputFiles", u"Choose", None))
        self.label_5.setText(QCoreApplication.translate("OutputFiles", u"The pictures are .pdf files named with the PSG file name and the channel or ROI label. Existing pictures with the same names are replaced.", None))
        self.about_pictures_title_label.setText(QCoreApplication.translate("OutputFiles", u"About the pictures", None))
        self.about_pictures_label.setText(QCoreApplication.translate("OutputFiles", u"<b>Display options</b><br/>\u2022 The display options are used by the pictures of the cohort level. At the subject level, \"One picture per subject\" always shows the mean and STD, and \"One picture per channel or ROI\" all the slow waves.<br/><br/><b>Picture names</b><br/>\u2022 At the subject level, a picture is named with the PSG file name, the slow wave annotation and the alignment reference (ZC, NP or PP), then the channel or ROI label and _all, or _avg. For example, learn-nsrr01_sw_carrier_ZC_EEG_all.pdf and learn-nsrr01_sw_carrier_ZC_avg.pdf.<br/>\u2022 At the cohort level, a picture is named with the slow wave annotation, the channel or ROI label for one picture per channel, the alignment reference and the display option. For example, sw_carrier_ZC_mean_std.pdf and sw_carrier_EEG_ZC_mean_std.pdf.", None))
    # retranslateUi

