# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'Ui_ROIStep.ui'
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
    QListWidget, QListWidgetItem, QPushButton, QSizePolicy,
    QSpacerItem, QVBoxLayout, QWidget)
import themes_rc

class Ui_ROIStep(object):
    def setupUi(self, ROIStep):
        if not ROIStep.objectName():
            ROIStep.setObjectName(u"ROIStep")
        ROIStep.resize(900, 700)
        self.verticalLayout = QVBoxLayout(ROIStep)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(19, 12, 19, 12)
        self.content_row = QHBoxLayout()
        self.content_row.setObjectName(u"content_row")
        self.content_row.setContentsMargins(0, 0, 0, 0)
        self.content_widget = QWidget(ROIStep)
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

        self.channels_row = QHBoxLayout()
        self.channels_row.setSpacing(16)
        self.channels_row.setObjectName(u"channels_row")
        self.channels_card = QFrame(self.content_widget)
        self.channels_card.setObjectName(u"channels_card")
        self.channels_card.setFrameShape(QFrame.Shape.StyledPanel)
        self.channels_card.setFrameShadow(QFrame.Shadow.Raised)
        self.channels_card_layout = QVBoxLayout(self.channels_card)
        self.channels_card_layout.setSpacing(10)
        self.channels_card_layout.setObjectName(u"channels_card_layout")
        self.channels_card_layout.setContentsMargins(10, 10, 10, 10)
        self.label_3 = QLabel(self.channels_card)
        self.label_3.setObjectName(u"label_3")
        font1 = QFont()
        font1.setBold(True)
        self.label_3.setFont(font1)

        self.channels_card_layout.addWidget(self.label_3)

        self.chan_cohort_listWidget = QListWidget(self.channels_card)
        self.chan_cohort_listWidget.setObjectName(u"chan_cohort_listWidget")
        self.chan_cohort_listWidget.setMinimumSize(QSize(0, 240))

        self.channels_card_layout.addWidget(self.chan_cohort_listWidget)

        self.roi_buttons_layout = QHBoxLayout()
        self.roi_buttons_layout.setSpacing(8)
        self.roi_buttons_layout.setObjectName(u"roi_buttons_layout")
        self.pushButton_rem_ROI = QPushButton(self.channels_card)
        self.pushButton_rem_ROI.setObjectName(u"pushButton_rem_ROI")

        self.roi_buttons_layout.addWidget(self.pushButton_rem_ROI)

        self.roi_buttons_spacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.roi_buttons_layout.addItem(self.roi_buttons_spacer)

        self.add_ROI_pushButton = QPushButton(self.channels_card)
        self.add_ROI_pushButton.setObjectName(u"add_ROI_pushButton")

        self.roi_buttons_layout.addWidget(self.add_ROI_pushButton)


        self.channels_card_layout.addLayout(self.roi_buttons_layout)


        self.channels_row.addWidget(self.channels_card)

        self.channels_row_gap = QSpacerItem(16, 20, QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Minimum)

        self.channels_row.addItem(self.channels_row_gap)

        self.channels_row_spacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.channels_row.addItem(self.channels_row_spacer)

        self.channels_row.setStretch(0, 1)
        self.channels_row.setStretch(2, 1)

        self.content_layout.addLayout(self.channels_row)

        self.about_rois_layout = QVBoxLayout()
        self.about_rois_layout.setSpacing(6)
        self.about_rois_layout.setObjectName(u"about_rois_layout")
        self.about_rois_title_label = QLabel(self.content_widget)
        self.about_rois_title_label.setObjectName(u"about_rois_title_label")
        self.about_rois_title_label.setFont(font1)

        self.about_rois_layout.addWidget(self.about_rois_title_label)

        self.about_rois_label = QLabel(self.content_widget)
        self.about_rois_label.setObjectName(u"about_rois_label")
        self.about_rois_label.setTextFormat(Qt.TextFormat.RichText)
        self.about_rois_label.setWordWrap(True)
        self.about_rois_label.setProperty(u"variant", u"help")

        self.about_rois_layout.addWidget(self.about_rois_label)


        self.content_layout.addLayout(self.about_rois_layout)


        self.content_row.addWidget(self.content_widget)

        self.content_spacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.content_row.addItem(self.content_spacer)

        self.content_row.setStretch(0, 1)

        self.verticalLayout.addLayout(self.content_row)

        self.verticalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer)


        self.retranslateUi(ROIStep)
        self.add_ROI_pushButton.clicked.connect(ROIStep.add_ROI_slot)
        self.pushButton_rem_ROI.clicked.connect(ROIStep.rem_ROI_slot)

        QMetaObject.connectSlotsByName(ROIStep)
    # setupUi

    def retranslateUi(self, ROIStep):
        ROIStep.setWindowTitle("")
        self.title_label.setText(QCoreApplication.translate("ROIStep", u"ROIs", None))
        self.subtitle_label.setText(QCoreApplication.translate("ROIStep", u"Add regions of interest (ROIs) and select the channels or ROIs to display.", None))
        self.label_3.setText(QCoreApplication.translate("ROIStep", u"Channels of the cohort", None))
        self.pushButton_rem_ROI.setText(QCoreApplication.translate("ROIStep", u"Remove ROI", None))
        self.add_ROI_pushButton.setText(QCoreApplication.translate("ROIStep", u"Add ROI", None))
        self.about_rois_title_label.setText(QCoreApplication.translate("ROIStep", u"About the ROIs", None))
        self.about_rois_label.setText(QCoreApplication.translate("ROIStep", u"\u2022 Add regions of interest (ROIs) and label them. An ROI groups channels with similar labels together, for example C3-A2, C3-M2 and C3.<br/>\u2022 Click \"Add ROI\", check the channels, then name the ROI. Check \"blank\" to leave the ROI empty when data are missing for the mean. Otherwise the missing data are ignored.<br/>\u2022 The ROI is named with your label, ROI_ added at the start when the label does not hold \"roi\", followed by its channels. For example, the label C3 with C3-A2 and C3-M2 gives ROI_C3['C3-A2', 'C3-M2'].<br/>\u2022 Select the channels or ROIs you are interested in. You can display channels, ROIs, or both. Uncheck the channels to display only the ROIs.<br/>\u2022 \"Remove ROI\" removes the selected ROI.", None))
    # retranslateUi

