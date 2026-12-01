# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'Ui_SlowWaveCharacteristics.ui'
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
import themes_rc

class Ui_SlowWaveCharacteristics(object):
    def setupUi(self, SlowWaveCharacteristics):
        if not SlowWaveCharacteristics.objectName():
            SlowWaveCharacteristics.setObjectName(u"SlowWaveCharacteristics")
        SlowWaveCharacteristics.resize(900, 700)
        self.verticalLayout = QVBoxLayout(SlowWaveCharacteristics)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(19, 12, 19, 12)
        self.content_row = QHBoxLayout()
        self.content_row.setObjectName(u"content_row")
        self.content_row.setContentsMargins(0, 0, 0, 0)
        self.content_widget = QWidget(SlowWaveCharacteristics)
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

        self.folder_card = QFrame(self.content_widget)
        self.folder_card.setObjectName(u"folder_card")
        self.folder_card.setFrameShape(QFrame.Shape.StyledPanel)
        self.folder_card.setFrameShadow(QFrame.Shadow.Raised)
        self.folder_card_layout = QVBoxLayout(self.folder_card)
        self.folder_card_layout.setSpacing(10)
        self.folder_card_layout.setObjectName(u"folder_card_layout")
        self.folder_card_layout.setContentsMargins(10, 10, 10, 10)
        self.label = QLabel(self.folder_card)
        self.label.setObjectName(u"label")
        font1 = QFont()
        font1.setBold(True)
        self.label.setFont(font1)

        self.folder_card_layout.addWidget(self.label)

        self.characteristics_text_layout = QVBoxLayout()
        self.characteristics_text_layout.setSpacing(4)
        self.characteristics_text_layout.setObjectName(u"characteristics_text_layout")
        self.label_2 = QLabel(self.folder_card)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setWordWrap(True)
        self.label_2.setProperty(u"variant", u"help")

        self.characteristics_text_layout.addWidget(self.label_2)

        self.label_3 = QLabel(self.folder_card)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setWordWrap(True)
        self.label_3.setProperty(u"variant", u"help")

        self.characteristics_text_layout.addWidget(self.label_3)


        self.folder_card_layout.addLayout(self.characteristics_text_layout)

        self.folder_layout = QHBoxLayout()
        self.folder_layout.setSpacing(8)
        self.folder_layout.setObjectName(u"folder_layout")
        self.folder_label = QLabel(self.folder_card)
        self.folder_label.setObjectName(u"folder_label")

        self.folder_layout.addWidget(self.folder_label)

        self.lineEdit = QLineEdit(self.folder_card)
        self.lineEdit.setObjectName(u"lineEdit")
        self.lineEdit.setMinimumSize(QSize(400, 0))
        self.lineEdit.setMaximumSize(QSize(570, 16777215))

        self.folder_layout.addWidget(self.lineEdit)

        self.pushButton = QPushButton(self.folder_card)
        self.pushButton.setObjectName(u"pushButton")

        self.folder_layout.addWidget(self.pushButton)


        self.folder_card_layout.addLayout(self.folder_layout)

        self.folder_help_label = QLabel(self.folder_card)
        self.folder_help_label.setObjectName(u"folder_help_label")
        font2 = QFont()
        font2.setPointSize(10)
        self.folder_help_label.setFont(font2)
        self.folder_help_label.setWordWrap(True)
        self.folder_help_label.setProperty(u"variant", u"help")

        self.folder_card_layout.addWidget(self.folder_help_label)


        self.content_layout.addWidget(self.folder_card)


        self.content_row.addWidget(self.content_widget)

        self.content_spacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.content_row.addItem(self.content_spacer)

        self.content_row.setStretch(0, 1)

        self.verticalLayout.addLayout(self.content_row)

        self.verticalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer)


        self.retranslateUi(SlowWaveCharacteristics)
        self.pushButton.clicked.connect(SlowWaveCharacteristics.choose_slot)

        QMetaObject.connectSlotsByName(SlowWaveCharacteristics)
    # setupUi

    def retranslateUi(self, SlowWaveCharacteristics):
        SlowWaveCharacteristics.setWindowTitle("")
        self.title_label.setText(QCoreApplication.translate("SlowWaveCharacteristics", u"SW Characteristics", None))
        self.subtitle_label.setText(QCoreApplication.translate("SlowWaveCharacteristics", u"Choose the folder of the slow wave characteristics files.", None))
        self.label.setText(QCoreApplication.translate("SlowWaveCharacteristics", u"Slow wave characteristics files", None))
        self.label_2.setText(QCoreApplication.translate("SlowWaveCharacteristics", u"The characteristics are used as references to properly align the superimposed signals of slow waves.", None))
        self.label_3.setText(QCoreApplication.translate("SlowWaveCharacteristics", u"If the slow wave category is included in the files, the information can be used to group the slow wave signals in the pictures.", None))
        self.folder_label.setText(QCoreApplication.translate("SlowWaveCharacteristics", u"Folder", None))
        self.lineEdit.setPlaceholderText(QCoreApplication.translate("SlowWaveCharacteristics", u"Select the folder where the slow wave characteristics files are saved", None))
        self.pushButton.setText(QCoreApplication.translate("SlowWaveCharacteristics", u"Choose", None))
        self.folder_help_label.setText(QCoreApplication.translate("SlowWaveCharacteristics", u"The files written by \"Detect Slow Waves\", from the \"Processing\" menu. The file of each PSG file is found by its name. For example, learn-nsrr01.edf with the slow wave annotation sw_carrier uses learn-nsrr01_sw_carrier.tsv.", None))
    # retranslateUi

