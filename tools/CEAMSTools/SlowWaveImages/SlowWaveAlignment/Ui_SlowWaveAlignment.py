# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'Ui_SlowWaveAlignment.ui'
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
    QRadioButton, QSizePolicy, QSpacerItem, QVBoxLayout,
    QWidget)

class Ui_SlowWaveAlignment(object):
    def setupUi(self, SlowWaveAlignment):
        if not SlowWaveAlignment.objectName():
            SlowWaveAlignment.setObjectName(u"SlowWaveAlignment")
        SlowWaveAlignment.resize(900, 700)
        self.verticalLayout = QVBoxLayout(SlowWaveAlignment)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(19, 12, 19, 12)
        self.content_row = QHBoxLayout()
        self.content_row.setObjectName(u"content_row")
        self.content_row.setContentsMargins(0, 0, 0, 0)
        self.content_widget = QWidget(SlowWaveAlignment)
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

        self.alignment_card = QFrame(self.content_widget)
        self.alignment_card.setObjectName(u"alignment_card")
        self.alignment_card.setFrameShape(QFrame.Shape.StyledPanel)
        self.alignment_card.setFrameShadow(QFrame.Shadow.Raised)
        self.alignment_card_layout = QVBoxLayout(self.alignment_card)
        self.alignment_card_layout.setSpacing(10)
        self.alignment_card_layout.setObjectName(u"alignment_card_layout")
        self.alignment_card_layout.setContentsMargins(10, 10, 10, 10)
        self.label_6 = QLabel(self.alignment_card)
        self.label_6.setObjectName(u"label_6")
        font1 = QFont()
        font1.setBold(True)
        self.label_6.setFont(font1)

        self.alignment_card_layout.addWidget(self.label_6)

        self.label = QLabel(self.alignment_card)
        self.label.setObjectName(u"label")
        self.label.setWordWrap(True)
        self.label.setProperty(u"variant", u"help")

        self.alignment_card_layout.addWidget(self.label)

        self.alignment_layout = QHBoxLayout()
        self.alignment_layout.setSpacing(32)
        self.alignment_layout.setObjectName(u"alignment_layout")
        self.references_layout = QVBoxLayout()
        self.references_layout.setSpacing(8)
        self.references_layout.setObjectName(u"references_layout")
        self.radioButton_zc = QRadioButton(self.alignment_card)
        self.radioButton_zc.setObjectName(u"radioButton_zc")
        self.radioButton_zc.setChecked(True)

        self.references_layout.addWidget(self.radioButton_zc)

        self.radioButton_np = QRadioButton(self.alignment_card)
        self.radioButton_np.setObjectName(u"radioButton_np")

        self.references_layout.addWidget(self.radioButton_np)

        self.radioButton_pp = QRadioButton(self.alignment_card)
        self.radioButton_pp.setObjectName(u"radioButton_pp")

        self.references_layout.addWidget(self.radioButton_pp)

        self.references_spacer = QSpacerItem(40, 20, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.references_layout.addItem(self.references_spacer)


        self.alignment_layout.addLayout(self.references_layout)

        self.label_7 = QLabel(self.alignment_card)
        self.label_7.setObjectName(u"label_7")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.label_7.sizePolicy().hasHeightForWidth())
        self.label_7.setSizePolicy(sizePolicy)
        self.label_7.setContextMenuPolicy(Qt.ContextMenuPolicy.NoContextMenu)
        self.label_7.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.label_7.setAutoFillBackground(False)
        self.label_7.setWordWrap(False)
        self.label_7.setMargin(0)
        self.label_7.setIndent(0)

        self.alignment_layout.addWidget(self.label_7)

        self.alignment_spacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.alignment_layout.addItem(self.alignment_spacer)


        self.alignment_card_layout.addLayout(self.alignment_layout)


        self.content_layout.addWidget(self.alignment_card)


        self.content_row.addWidget(self.content_widget)

        self.content_spacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.content_row.addItem(self.content_spacer)

        self.content_row.setStretch(0, 1)

        self.verticalLayout.addLayout(self.content_row)

        self.verticalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer)


        self.retranslateUi(SlowWaveAlignment)

        QMetaObject.connectSlotsByName(SlowWaveAlignment)
    # setupUi

    def retranslateUi(self, SlowWaveAlignment):
        SlowWaveAlignment.setWindowTitle("")
        self.title_label.setText(QCoreApplication.translate("SlowWaveAlignment", u"Slow Wave Alignment", None))
        self.subtitle_label.setText(QCoreApplication.translate("SlowWaveAlignment", u"Choose the point of the slow waves used to align their curves.", None))
        self.label_6.setText(QCoreApplication.translate("SlowWaveAlignment", u"Slow wave alignment reference", None))
        self.label.setText(QCoreApplication.translate("SlowWaveAlignment", u"Defines how the slow wave curves are aligned with each other in the pictures.", None))
        self.radioButton_zc.setText(QCoreApplication.translate("SlowWaveAlignment", u"Zero-crossing point (ZC)", None))
        self.radioButton_np.setText(QCoreApplication.translate("SlowWaveAlignment", u"Negative peak (NP)", None))
        self.radioButton_pp.setText(QCoreApplication.translate("SlowWaveAlignment", u"Positive peak (PP)", None))
        self.label_7.setText("")
    # retranslateUi

