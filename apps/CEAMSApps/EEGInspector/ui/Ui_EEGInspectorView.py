# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'Ui_EEGInspectorView.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QFrame, QHBoxLayout,
    QLabel, QLineEdit, QPushButton, QSizePolicy,
    QSpacerItem, QStackedWidget, QVBoxLayout, QWidget)
import themes_rc

class Ui_EEGInspectorView(object):
    def setupUi(self, EEGInspectorView):
        if not EEGInspectorView.objectName():
            EEGInspectorView.setObjectName(u"EEGInspectorView")
        EEGInspectorView.resize(900, 700)
        self.verticalLayout = QVBoxLayout(EEGInspectorView)
        self.verticalLayout.setSpacing(16)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(19, 12, 19, 12)
        self.app_layout = QVBoxLayout()
        self.app_layout.setSpacing(8)
        self.app_layout.setObjectName(u"app_layout")
        self.app_layout.setContentsMargins(0, 0, 0, 0)
        self.header_layout = QVBoxLayout()
        self.header_layout.setSpacing(6)
        self.header_layout.setObjectName(u"header_layout")
        self.title_label = QLabel(EEGInspectorView)
        self.title_label.setObjectName(u"title_label")
        font = QFont()
        font.setPointSize(18)
        font.setBold(True)
        self.title_label.setFont(font)

        self.header_layout.addWidget(self.title_label)

        self.subtitle_label = QLabel(EEGInspectorView)
        self.subtitle_label.setObjectName(u"subtitle_label")
        self.subtitle_label.setWordWrap(True)
        self.subtitle_label.setProperty(u"variant", u"help")

        self.header_layout.addWidget(self.subtitle_label)


        self.app_layout.addLayout(self.header_layout)

        self.file_name_label1 = QLabel(EEGInspectorView)
        self.file_name_label1.setObjectName(u"file_name_label1")
        font1 = QFont()
        font1.setBold(False)
        font1.setItalic(False)
        self.file_name_label1.setFont(font1)

        self.app_layout.addWidget(self.file_name_label1)

        self.StackedWidget = QStackedWidget(EEGInspectorView)
        self.StackedWidget.setObjectName(u"StackedWidget")
        self.Page1 = QWidget()
        self.Page1.setObjectName(u"Page1")
        self.Page1_layout = QVBoxLayout(self.Page1)
        self.Page1_layout.setSpacing(12)
        self.Page1_layout.setObjectName(u"Page1_layout")
        self.Page1_layout.setContentsMargins(0, 8, 0, 0)
        self.label = QLabel(self.Page1)
        self.label.setObjectName(u"label")
        self.label.setWordWrap(True)
        self.label.setProperty(u"variant", u"help")

        self.Page1_layout.addWidget(self.label)

        self.desc_label11 = QLabel(self.Page1)
        self.desc_label11.setObjectName(u"desc_label11")
        self.desc_label11.setFont(font1)

        self.Page1_layout.addWidget(self.desc_label11)

        self.file_layout = QHBoxLayout()
        self.file_layout.setSpacing(8)
        self.file_layout.setObjectName(u"file_layout")
        self.edf_lineEdit = QLineEdit(self.Page1)
        self.edf_lineEdit.setObjectName(u"edf_lineEdit")
        self.edf_lineEdit.setFont(font1)

        self.file_layout.addWidget(self.edf_lineEdit)

        self.edf_pushButton = QPushButton(self.Page1)
        self.edf_pushButton.setObjectName(u"edf_pushButton")
        self.edf_pushButton.setFont(font1)

        self.file_layout.addWidget(self.edf_pushButton)


        self.Page1_layout.addLayout(self.file_layout)

        self.figure_placeholder1 = QWidget(self.Page1)
        self.figure_placeholder1.setObjectName(u"figure_placeholder1")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.figure_placeholder1.sizePolicy().hasHeightForWidth())
        self.figure_placeholder1.setSizePolicy(sizePolicy)
        self.figure_placeholder1.setMinimumSize(QSize(0, 0))

        self.Page1_layout.addWidget(self.figure_placeholder1)

        self.page1_buttons_layout = QHBoxLayout()
        self.page1_buttons_layout.setSpacing(8)
        self.page1_buttons_layout.setObjectName(u"page1_buttons_layout")
        self.page1_buttons_spacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.page1_buttons_layout.addItem(self.page1_buttons_spacer)

        self.desc_label13 = QLabel(self.Page1)
        self.desc_label13.setObjectName(u"desc_label13")
        self.desc_label13.setFont(font1)

        self.page1_buttons_layout.addWidget(self.desc_label13)

        self.NextButton1 = QPushButton(self.Page1)
        self.NextButton1.setObjectName(u"NextButton1")
        self.NextButton1.setEnabled(False)
        self.NextButton1.setFont(font1)

        self.page1_buttons_layout.addWidget(self.NextButton1)

        self.SkipButton1 = QPushButton(self.Page1)
        self.SkipButton1.setObjectName(u"SkipButton1")
        self.SkipButton1.setEnabled(False)
        self.SkipButton1.setFont(font1)

        self.page1_buttons_layout.addWidget(self.SkipButton1)


        self.Page1_layout.addLayout(self.page1_buttons_layout)

        self.Page1_layout.setStretch(3, 1)
        self.StackedWidget.addWidget(self.Page1)
        self.Page2 = QWidget()
        self.Page2.setObjectName(u"Page2")
        self.Page2_layout = QVBoxLayout(self.Page2)
        self.Page2_layout.setSpacing(12)
        self.Page2_layout.setObjectName(u"Page2_layout")
        self.Page2_layout.setContentsMargins(0, 8, 0, 0)
        self.page2_top_layout = QHBoxLayout()
        self.page2_top_layout.setSpacing(16)
        self.page2_top_layout.setObjectName(u"page2_top_layout")
        self.textEdit = QLabel(self.Page2)
        self.textEdit.setObjectName(u"textEdit")
        self.textEdit.setTextFormat(Qt.TextFormat.RichText)
        self.textEdit.setWordWrap(True)

        self.page2_top_layout.addWidget(self.textEdit)

        self.channels_warning = QFrame(self.Page2)
        self.channels_warning.setObjectName(u"channels_warning")
        self.channels_warning.setFrameShape(QFrame.Shape.NoFrame)
        self.channels_warning.setProperty(u"variant", u"warning")
        self.channels_warning.setMaximumSize(QSize(380, 16777215))
        self.channels_warning_layout = QHBoxLayout(self.channels_warning)
        self.channels_warning_layout.setObjectName(u"channels_warning_layout")
        self.channels_warning_layout.setContentsMargins(14, 10, 14, 10)
        self.channels_warning_label = QLabel(self.channels_warning)
        self.channels_warning_label.setObjectName(u"channels_warning_label")
        self.channels_warning_label.setTextFormat(Qt.TextFormat.RichText)
        self.channels_warning_label.setWordWrap(True)

        self.channels_warning_layout.addWidget(self.channels_warning_label)


        self.page2_top_layout.addWidget(self.channels_warning)

        self.page2_top_layout.setStretch(0, 1)

        self.Page2_layout.addLayout(self.page2_top_layout)

        self.figure_placeholder2 = QWidget(self.Page2)
        self.figure_placeholder2.setObjectName(u"figure_placeholder2")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Expanding)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.figure_placeholder2.sizePolicy().hasHeightForWidth())
        self.figure_placeholder2.setSizePolicy(sizePolicy1)
        self.figure_placeholder2.setMinimumSize(QSize(0, 0))

        self.Page2_layout.addWidget(self.figure_placeholder2)

        self.page2_buttons_layout = QHBoxLayout()
        self.page2_buttons_layout.setSpacing(8)
        self.page2_buttons_layout.setObjectName(u"page2_buttons_layout")
        self.BackButton2 = QPushButton(self.Page2)
        self.BackButton2.setObjectName(u"BackButton2")
        self.BackButton2.setFont(font1)

        self.page2_buttons_layout.addWidget(self.BackButton2)

        self.HelpButton2 = QPushButton(self.Page2)
        self.HelpButton2.setObjectName(u"HelpButton2")

        self.page2_buttons_layout.addWidget(self.HelpButton2)

        self.page2_buttons_spacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.page2_buttons_layout.addItem(self.page2_buttons_spacer)

        self.desc_label22 = QLabel(self.Page2)
        self.desc_label22.setObjectName(u"desc_label22")
        self.desc_label22.setFont(font1)

        self.page2_buttons_layout.addWidget(self.desc_label22)

        self.NextButton2 = QPushButton(self.Page2)
        self.NextButton2.setObjectName(u"NextButton2")
        self.NextButton2.setEnabled(True)
        self.NextButton2.setFont(font1)

        self.page2_buttons_layout.addWidget(self.NextButton2)


        self.Page2_layout.addLayout(self.page2_buttons_layout)

        self.Page2_layout.setStretch(1, 1)
        self.StackedWidget.addWidget(self.Page2)
        self.Page3 = QWidget()
        self.Page3.setObjectName(u"Page3")
        self.Page3_layout = QVBoxLayout(self.Page3)
        self.Page3_layout.setSpacing(12)
        self.Page3_layout.setObjectName(u"Page3_layout")
        self.Page3_layout.setContentsMargins(0, 8, 0, 0)
        self.page3_top_layout = QHBoxLayout()
        self.page3_top_layout.setSpacing(16)
        self.page3_top_layout.setObjectName(u"page3_top_layout")
        self.textEdit_2 = QLabel(self.Page3)
        self.textEdit_2.setObjectName(u"textEdit_2")
        self.textEdit_2.setTextFormat(Qt.TextFormat.RichText)
        self.textEdit_2.setWordWrap(True)

        self.page3_top_layout.addWidget(self.textEdit_2)

        self.epochs_warning = QFrame(self.Page3)
        self.epochs_warning.setObjectName(u"epochs_warning")
        self.epochs_warning.setFrameShape(QFrame.Shape.NoFrame)
        self.epochs_warning.setProperty(u"variant", u"warning")
        self.epochs_warning.setMaximumSize(QSize(380, 16777215))
        self.epochs_warning_layout = QHBoxLayout(self.epochs_warning)
        self.epochs_warning_layout.setObjectName(u"epochs_warning_layout")
        self.epochs_warning_layout.setContentsMargins(14, 10, 14, 10)
        self.epochs_warning_label = QLabel(self.epochs_warning)
        self.epochs_warning_label.setObjectName(u"epochs_warning_label")
        self.epochs_warning_label.setTextFormat(Qt.TextFormat.RichText)
        self.epochs_warning_label.setWordWrap(True)

        self.epochs_warning_layout.addWidget(self.epochs_warning_label)


        self.page3_top_layout.addWidget(self.epochs_warning)

        self.page3_top_layout.setStretch(0, 1)

        self.Page3_layout.addLayout(self.page3_top_layout)

        self.line_3 = QFrame(self.Page3)
        self.line_3.setObjectName(u"line_3")
        self.line_3.setFrameShape(QFrame.Shape.HLine)
        self.line_3.setFrameShadow(QFrame.Shadow.Plain)

        self.Page3_layout.addWidget(self.line_3)

        self.window_layout = QHBoxLayout()
        self.window_layout.setSpacing(8)
        self.window_layout.setObjectName(u"window_layout")
        self.desc_label32 = QLabel(self.Page3)
        self.desc_label32.setObjectName(u"desc_label32")
        self.desc_label32.setFont(font1)

        self.window_layout.addWidget(self.desc_label32)

        self.Epoch_len_comboBox = QComboBox(self.Page3)
        self.Epoch_len_comboBox.addItem("")
        self.Epoch_len_comboBox.addItem("")
        self.Epoch_len_comboBox.setObjectName(u"Epoch_len_comboBox")
        self.Epoch_len_comboBox.setFont(font1)

        self.window_layout.addWidget(self.Epoch_len_comboBox)

        self.ApplyButton = QPushButton(self.Page3)
        self.ApplyButton.setObjectName(u"ApplyButton")
        self.ApplyButton.setFont(font1)

        self.window_layout.addWidget(self.ApplyButton)

        self.window_spacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.window_layout.addItem(self.window_spacer)


        self.Page3_layout.addLayout(self.window_layout)

        self.figure_placeholder3 = QWidget(self.Page3)
        self.figure_placeholder3.setObjectName(u"figure_placeholder3")
        sizePolicy.setHeightForWidth(self.figure_placeholder3.sizePolicy().hasHeightForWidth())
        self.figure_placeholder3.setSizePolicy(sizePolicy)
        self.figure_placeholder3.setMinimumSize(QSize(0, 0))

        self.Page3_layout.addWidget(self.figure_placeholder3)

        self.page3_buttons_layout = QHBoxLayout()
        self.page3_buttons_layout.setSpacing(8)
        self.page3_buttons_layout.setObjectName(u"page3_buttons_layout")
        self.BackButton3 = QPushButton(self.Page3)
        self.BackButton3.setObjectName(u"BackButton3")
        self.BackButton3.setFont(font1)

        self.page3_buttons_layout.addWidget(self.BackButton3)

        self.HelpButton3 = QPushButton(self.Page3)
        self.HelpButton3.setObjectName(u"HelpButton3")

        self.page3_buttons_layout.addWidget(self.HelpButton3)

        self.page3_buttons_spacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.page3_buttons_layout.addItem(self.page3_buttons_spacer)

        self.desc_label_33 = QLabel(self.Page3)
        self.desc_label_33.setObjectName(u"desc_label_33")
        self.desc_label_33.setFont(font1)

        self.page3_buttons_layout.addWidget(self.desc_label_33)

        self.NextButton3 = QPushButton(self.Page3)
        self.NextButton3.setObjectName(u"NextButton3")
        self.NextButton3.setEnabled(False)
        self.NextButton3.setFont(font1)

        self.page3_buttons_layout.addWidget(self.NextButton3)


        self.Page3_layout.addLayout(self.page3_buttons_layout)

        self.Page3_layout.setStretch(3, 1)
        self.StackedWidget.addWidget(self.Page3)
        self.Page4 = QWidget()
        self.Page4.setObjectName(u"Page4")
        self.Page4_layout = QVBoxLayout(self.Page4)
        self.Page4_layout.setSpacing(12)
        self.Page4_layout.setObjectName(u"Page4_layout")
        self.Page4_layout.setContentsMargins(0, 8, 0, 0)
        self.desc_label41 = QLabel(self.Page4)
        self.desc_label41.setObjectName(u"desc_label41")
        self.desc_label41.setFont(font1)
        self.desc_label41.setWordWrap(True)

        self.Page4_layout.addWidget(self.desc_label41)

        self.save_warning = QFrame(self.Page4)
        self.save_warning.setObjectName(u"save_warning")
        self.save_warning.setFrameShape(QFrame.Shape.NoFrame)
        self.save_warning.setProperty(u"variant", u"warning")
        self.save_warning.setMaximumSize(QSize(380, 16777215))
        self.save_warning_layout = QHBoxLayout(self.save_warning)
        self.save_warning_layout.setObjectName(u"save_warning_layout")
        self.save_warning_layout.setContentsMargins(14, 10, 14, 10)
        self.save_warning_label = QLabel(self.save_warning)
        self.save_warning_label.setObjectName(u"save_warning_label")
        self.save_warning_label.setTextFormat(Qt.TextFormat.RichText)
        self.save_warning_label.setWordWrap(True)

        self.save_warning_layout.addWidget(self.save_warning_label)


        self.Page4_layout.addWidget(self.save_warning)

        self.line_4 = QFrame(self.Page4)
        self.line_4.setObjectName(u"line_4")
        self.line_4.setFrameShape(QFrame.Shape.HLine)
        self.line_4.setFrameShadow(QFrame.Shadow.Plain)

        self.Page4_layout.addWidget(self.line_4)

        self.figure_placeholder4 = QWidget(self.Page4)
        self.figure_placeholder4.setObjectName(u"figure_placeholder4")
        self.figure_placeholder4.setMinimumSize(QSize(0, 0))

        self.Page4_layout.addWidget(self.figure_placeholder4)

        self.page4_buttons_layout = QHBoxLayout()
        self.page4_buttons_layout.setSpacing(8)
        self.page4_buttons_layout.setObjectName(u"page4_buttons_layout")
        self.BackButton4 = QPushButton(self.Page4)
        self.BackButton4.setObjectName(u"BackButton4")
        self.BackButton4.setFont(font1)

        self.page4_buttons_layout.addWidget(self.BackButton4)

        self.page4_buttons_spacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.page4_buttons_layout.addItem(self.page4_buttons_spacer)

        self.SaveButton = QPushButton(self.Page4)
        self.SaveButton.setObjectName(u"SaveButton")
        self.SaveButton.setEnabled(True)
        self.SaveButton.setFont(font1)

        self.page4_buttons_layout.addWidget(self.SaveButton)


        self.Page4_layout.addLayout(self.page4_buttons_layout)

        self.Page4_layout.setStretch(3, 1)
        self.StackedWidget.addWidget(self.Page4)

        self.app_layout.addWidget(self.StackedWidget)

        self.app_layout.setStretch(2, 1)

        self.verticalLayout.addLayout(self.app_layout)


        self.retranslateUi(EEGInspectorView)

        self.StackedWidget.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(EEGInspectorView)
    # setupUi

    def retranslateUi(self, EEGInspectorView):
        EEGInspectorView.setWindowTitle("")
        self.title_label.setText(QCoreApplication.translate("EEGInspectorView", u"Inspect EEG channels", None))
        self.subtitle_label.setText(QCoreApplication.translate("EEGInspectorView", u"Visually inspect EEG signals to quickly identify and select bad channels and epochs for exclusion.", None))
        self.file_name_label1.setText("")
        self.label.setText(QCoreApplication.translate("EEGInspectorView", u"Performance may be slower for long recordings with many channels.", None))
        self.desc_label11.setText(QCoreApplication.translate("EEGInspectorView", u"Browse to your EEG file, select the montage, and wait for the data to load.\n"
"Then, mark the non-brain channels for exclusion, confirm your selection, and click Next to proceed with further analysis.", None))
        self.edf_pushButton.setText(QCoreApplication.translate("EEGInspectorView", u"Choose", None))
        self.desc_label13.setText(QCoreApplication.translate("EEGInspectorView", u"Click on \"Next\" once your selection is finished or click on \"Skip\" if you want to skip this step.", None))
        self.NextButton1.setText(QCoreApplication.translate("EEGInspectorView", u"Next", None))
        self.SkipButton1.setText(QCoreApplication.translate("EEGInspectorView", u"Skip", None))
        self.textEdit.setText(QCoreApplication.translate("EEGInspectorView", u"\u2022 Select noisy channels to exclude them from further analysis.<br/>\u2022 Select channels that appear different from the others.<br/>\u2022 Click on the signal view, then use <b>+</b> / <b>\u2013</b> to adjust display sensitivity.", None))
        self.channels_warning_label.setText(QCoreApplication.translate("EEGInspectorView", u"<b>Warning</b><br/>EEG inspector events previously saved in the PSG file are not displayed.", None))
        self.BackButton2.setText(QCoreApplication.translate("EEGInspectorView", u"Back", None))
        self.HelpButton2.setText(QCoreApplication.translate("EEGInspectorView", u"Help", None))
        self.desc_label22.setText(QCoreApplication.translate("EEGInspectorView", u"Click on \"Next\" once your selection is finished.", None))
        self.NextButton2.setText(QCoreApplication.translate("EEGInspectorView", u"Next", None))
        self.textEdit_2.setText(QCoreApplication.translate("EEGInspectorView", u"\u2022 Select bad epochs to exclude them from further analysis.<br/>\u2022 Click on the signal view, then use <b>+</b> / <b>\u2013</b> to adjust display sensitivity.<br/>\u2022 When viewing the entire recording (long recordings only), right-click on the signal view to display 30-second windows.", None))
        self.epochs_warning_label.setText(QCoreApplication.translate("EEGInspectorView", u"<b>Warning</b><br/>EEG inspector events previously saved in the PSG file are not displayed.", None))
        self.desc_label32.setText(QCoreApplication.translate("EEGInspectorView", u"Size of sliding windows:", None))
        self.Epoch_len_comboBox.setItemText(0, QCoreApplication.translate("EEGInspectorView", u"10 seconds", None))
        self.Epoch_len_comboBox.setItemText(1, QCoreApplication.translate("EEGInspectorView", u"30 seconds", None))

        self.ApplyButton.setText(QCoreApplication.translate("EEGInspectorView", u"Apply", None))
        self.BackButton3.setText(QCoreApplication.translate("EEGInspectorView", u"Back", None))
        self.HelpButton3.setText(QCoreApplication.translate("EEGInspectorView", u"Help", None))
        self.desc_label_33.setText(QCoreApplication.translate("EEGInspectorView", u"Click on \"Next\" once your selection is finished.", None))
        self.NextButton3.setText(QCoreApplication.translate("EEGInspectorView", u"Next", None))
        self.desc_label41.setText(QCoreApplication.translate("EEGInspectorView", u"EEG visual inspection is complete. The Power Spectral Density (PSD) is displayed without bad channels or epochs.\n"
"If you are satisfied with the results, click Save.", None))
        self.save_warning_label.setText(QCoreApplication.translate("EEGInspectorView", u"<b>Warning</b><br/>Any previous EEG Inspector annotations will be replaced with the new ones.", None))
        self.BackButton4.setText(QCoreApplication.translate("EEGInspectorView", u"Back", None))
        self.SaveButton.setText(QCoreApplication.translate("EEGInspectorView", u"Save", None))
    # retranslateUi

