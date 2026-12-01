# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'Ui_OximeterView.ui'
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
    QLabel, QPushButton, QSizePolicy, QSpacerItem,
    QVBoxLayout, QWidget)

from CEAMSApps.Oximeter.OximeterDrawArea import OximeterDrawArea

class Ui_OximeterView(object):
    def setupUi(self, OximeterView):
        if not OximeterView.objectName():
            OximeterView.setObjectName(u"OximeterView")
        OximeterView.resize(900, 700)
        self.verticalLayout = QVBoxLayout(OximeterView)
        self.verticalLayout.setSpacing(16)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(19, 12, 19, 12)
        self.app_layout = QVBoxLayout()
        self.app_layout.setSpacing(12)
        self.app_layout.setObjectName(u"app_layout")
        self.app_layout.setContentsMargins(0, 0, 0, 0)
        self.header_layout = QVBoxLayout()
        self.header_layout.setSpacing(6)
        self.header_layout.setObjectName(u"header_layout")
        self.title_label = QLabel(OximeterView)
        self.title_label.setObjectName(u"title_label")
        font = QFont()
        font.setPointSize(18)
        font.setBold(True)
        self.title_label.setFont(font)

        self.header_layout.addWidget(self.title_label)

        self.subtitle_label = QLabel(OximeterView)
        self.subtitle_label.setObjectName(u"subtitle_label")
        self.subtitle_label.setWordWrap(True)
        self.subtitle_label.setProperty(u"variant", u"help")

        self.header_layout.addWidget(self.subtitle_label)


        self.app_layout.addLayout(self.header_layout)

        self.controls_layout = QHBoxLayout()
        self.controls_layout.setSpacing(8)
        self.controls_layout.setObjectName(u"controls_layout")
        self.label = QLabel(OximeterView)
        self.label.setObjectName(u"label")

        self.controls_layout.addWidget(self.label)

        self.ymin_comboBox = QComboBox(OximeterView)
        self.ymin_comboBox.addItem("")
        self.ymin_comboBox.addItem("")
        self.ymin_comboBox.addItem("")
        self.ymin_comboBox.addItem("")
        self.ymin_comboBox.addItem("")
        self.ymin_comboBox.addItem("")
        self.ymin_comboBox.addItem("")
        self.ymin_comboBox.addItem("")
        self.ymin_comboBox.addItem("")
        self.ymin_comboBox.addItem("")
        self.ymin_comboBox.setObjectName(u"ymin_comboBox")

        self.controls_layout.addWidget(self.ymin_comboBox)

        self.controls_gap = QSpacerItem(20, 20, QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Minimum)

        self.controls_layout.addItem(self.controls_gap)

        self.label_filename = QLabel(OximeterView)
        self.label_filename.setObjectName(u"label_filename")

        self.controls_layout.addWidget(self.label_filename)

        self.controls_spacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.controls_layout.addItem(self.controls_spacer)


        self.app_layout.addLayout(self.controls_layout)

        self.plot_card = QFrame(OximeterView)
        self.plot_card.setObjectName(u"plot_card")
        self.plot_card.setFrameShape(QFrame.Shape.StyledPanel)
        self.plot_card.setFrameShadow(QFrame.Shadow.Raised)
        self.plot_card_layout = QVBoxLayout(self.plot_card)
        self.plot_card_layout.setSpacing(10)
        self.plot_card_layout.setObjectName(u"plot_card_layout")
        self.plot_card_layout.setContentsMargins(10, 10, 10, 10)
        self.oximeter_draw_area = OximeterDrawArea(self.plot_card)
        self.oximeter_draw_area.setObjectName(u"oximeter_draw_area")

        self.plot_card_layout.addWidget(self.oximeter_draw_area)


        self.app_layout.addWidget(self.plot_card)

        self.note = QFrame(OximeterView)
        self.note.setObjectName(u"note")
        self.note.setFrameShape(QFrame.Shape.NoFrame)
        self.note.setProperty(u"variant", u"warning")
        self.note_layout = QHBoxLayout(self.note)
        self.note_layout.setObjectName(u"note_layout")
        self.note_layout.setContentsMargins(14, 10, 14, 10)
        self.note_label = QLabel(self.note)
        self.note_label.setObjectName(u"note_label")
        self.note_label.setTextFormat(Qt.TextFormat.RichText)
        self.note_label.setWordWrap(True)

        self.note_layout.addWidget(self.note_label)


        self.app_layout.addWidget(self.note)

        self.line = QFrame(OximeterView)
        self.line.setObjectName(u"line")
        self.line.setFrameShape(QFrame.Shape.HLine)
        self.line.setFrameShadow(QFrame.Shadow.Plain)

        self.app_layout.addWidget(self.line)

        self.actions_layout = QHBoxLayout()
        self.actions_layout.setSpacing(8)
        self.actions_layout.setObjectName(u"actions_layout")
        self.label_3 = QLabel(OximeterView)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setWordWrap(True)

        self.actions_layout.addWidget(self.label_3)

        self.remove_new_pushButton = QPushButton(OximeterView)
        self.remove_new_pushButton.setObjectName(u"remove_new_pushButton")

        self.actions_layout.addWidget(self.remove_new_pushButton)

        self.remove_all_pushButton = QPushButton(OximeterView)
        self.remove_all_pushButton.setObjectName(u"remove_all_pushButton")

        self.actions_layout.addWidget(self.remove_all_pushButton)

        self.actions_layout.setStretch(0, 1)

        self.app_layout.addLayout(self.actions_layout)

        self.app_layout.setStretch(2, 1)

        self.verticalLayout.addLayout(self.app_layout)


        self.retranslateUi(OximeterView)
        self.remove_all_pushButton.clicked.connect(OximeterView.remove_all_clicked)
        self.remove_new_pushButton.clicked.connect(OximeterView.remove_new_clicked)
        self.ymin_comboBox.currentTextChanged.connect(OximeterView.min_saturation_change)

        QMetaObject.connectSlotsByName(OximeterView)
    # setupUi

    def retranslateUi(self, OximeterView):
        OximeterView.setWindowTitle("")
        self.title_label.setText(QCoreApplication.translate("OximeterView", u"Inspect Oximeter channel", None))
        self.subtitle_label.setText(QCoreApplication.translate("OximeterView", u"Mark the invalid sections of the oximeter channel to get a valid report from \"Report Oxygen Saturation\".", None))
        self.label.setText(QCoreApplication.translate("OximeterView", u"Min. Saturation (%)", None))
        self.ymin_comboBox.setItemText(0, QCoreApplication.translate("OximeterView", u"0", None))
        self.ymin_comboBox.setItemText(1, QCoreApplication.translate("OximeterView", u"10", None))
        self.ymin_comboBox.setItemText(2, QCoreApplication.translate("OximeterView", u"20", None))
        self.ymin_comboBox.setItemText(3, QCoreApplication.translate("OximeterView", u"30", None))
        self.ymin_comboBox.setItemText(4, QCoreApplication.translate("OximeterView", u"40", None))
        self.ymin_comboBox.setItemText(5, QCoreApplication.translate("OximeterView", u"50", None))
        self.ymin_comboBox.setItemText(6, QCoreApplication.translate("OximeterView", u"60", None))
        self.ymin_comboBox.setItemText(7, QCoreApplication.translate("OximeterView", u"70", None))
        self.ymin_comboBox.setItemText(8, QCoreApplication.translate("OximeterView", u"80", None))
        self.ymin_comboBox.setItemText(9, QCoreApplication.translate("OximeterView", u"90", None))

        self.label_filename.setText("")
        self.note_label.setText(QCoreApplication.translate("OximeterView", u"<b>Note</b><br/>\u2022 Gray sections mark signal discontinuities.<br/>\u2022 The round marker shows the minimum saturation value. Exclude additional sections if this minimum looks invalid.<br/>\u2022 Invalid sections are saved as annotations in the group \"SpO2\" with the name \"art_SpO2\".", None))
        self.label_3.setText(QCoreApplication.translate("OximeterView", u"Left-click and drag to select sections to exclude.\n"
"Sudden drops in the oximeter signal are typically artifacts and don\u2019t reflect true oxygen saturation.", None))
#if QT_CONFIG(tooltip)
        self.remove_new_pushButton.setToolTip(QCoreApplication.translate("OximeterView", u"Remove all new selections, keep the ones that we already saved.", None))
#endif // QT_CONFIG(tooltip)
        self.remove_new_pushButton.setText(QCoreApplication.translate("OximeterView", u"Remove new selections", None))
#if QT_CONFIG(tooltip)
        self.remove_all_pushButton.setToolTip(QCoreApplication.translate("OximeterView", u"Remove all selections, including the ones that we already saved.", None))
#endif // QT_CONFIG(tooltip)
        self.remove_all_pushButton.setText(QCoreApplication.translate("OximeterView", u"Remove all selections", None))
    # retranslateUi

