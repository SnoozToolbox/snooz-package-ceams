# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'Ui_ChannelSelection.ui'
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
from PySide6.QtWidgets import (QAbstractButton, QApplication, QComboBox, QDialog,
    QDialogButtonBox, QFrame, QGridLayout, QLabel,
    QSizePolicy, QSpacerItem, QVBoxLayout, QWidget)

class Ui_ChannelSelection(object):
    def setupUi(self, ChannelSelection):
        if not ChannelSelection.objectName():
            ChannelSelection.setObjectName(u"ChannelSelection")
        ChannelSelection.resize(380, 230)
        self.verticalLayout = QVBoxLayout(ChannelSelection)
        self.verticalLayout.setSpacing(16)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(19, 12, 19, 12)
        self.label = QLabel(ChannelSelection)
        self.label.setObjectName(u"label")
        font = QFont()
        font.setBold(True)
        self.label.setFont(font)

        self.verticalLayout.addWidget(self.label)

        self.fields_card = QFrame(ChannelSelection)
        self.fields_card.setObjectName(u"fields_card")
        self.fields_card.setFrameShape(QFrame.Shape.StyledPanel)
        self.fields_card.setFrameShadow(QFrame.Shadow.Raised)
        self.fields_card_layout = QVBoxLayout(self.fields_card)
        self.fields_card_layout.setSpacing(10)
        self.fields_card_layout.setObjectName(u"fields_card_layout")
        self.fields_card_layout.setContentsMargins(10, 10, 10, 10)
        self.fields_layout = QGridLayout()
        self.fields_layout.setObjectName(u"fields_layout")
        self.fields_layout.setHorizontalSpacing(12)
        self.fields_layout.setVerticalSpacing(4)
        self.montage_label = QLabel(self.fields_card)
        self.montage_label.setObjectName(u"montage_label")

        self.fields_layout.addWidget(self.montage_label, 0, 0, 1, 1)

        self.montages_comboBox = QComboBox(self.fields_card)
        self.montages_comboBox.setObjectName(u"montages_comboBox")

        self.fields_layout.addWidget(self.montages_comboBox, 0, 1, 1, 1)

        self.fields_layout_spacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.fields_layout.addItem(self.fields_layout_spacer, 0, 2, 1, 1)

        self.fields_layout_gap_1 = QSpacerItem(20, 4, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)

        self.fields_layout.addItem(self.fields_layout_gap_1, 1, 0, 1, 1)

        self.oximeter_label = QLabel(self.fields_card)
        self.oximeter_label.setObjectName(u"oximeter_label")

        self.fields_layout.addWidget(self.oximeter_label, 2, 0, 1, 1)

        self.oxy_channel_comboBox = QComboBox(self.fields_card)
        self.oxy_channel_comboBox.setObjectName(u"oxy_channel_comboBox")

        self.fields_layout.addWidget(self.oxy_channel_comboBox, 2, 1, 1, 1)


        self.fields_card_layout.addLayout(self.fields_layout)


        self.verticalLayout.addWidget(self.fields_card)

        self.dialog_spacer = QSpacerItem(40, 20, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout.addItem(self.dialog_spacer)

        self.buttonBox = QDialogButtonBox(ChannelSelection)
        self.buttonBox.setObjectName(u"buttonBox")
        self.buttonBox.setOrientation(Qt.Horizontal)
        self.buttonBox.setStandardButtons(QDialogButtonBox.Cancel|QDialogButtonBox.Ok)

        self.verticalLayout.addWidget(self.buttonBox)


        self.retranslateUi(ChannelSelection)
        self.buttonBox.accepted.connect(ChannelSelection.accept)
        self.buttonBox.rejected.connect(ChannelSelection.reject)

        QMetaObject.connectSlotsByName(ChannelSelection)
    # setupUi

    def retranslateUi(self, ChannelSelection):
        ChannelSelection.setWindowTitle(QCoreApplication.translate("ChannelSelection", u"Channels selection", None))
        self.label.setText(QCoreApplication.translate("ChannelSelection", u"Please select the oximeter channel", None))
        self.montage_label.setText(QCoreApplication.translate("ChannelSelection", u"Montage", None))
        self.oximeter_label.setText(QCoreApplication.translate("ChannelSelection", u"Oximeter channel", None))
    # retranslateUi

