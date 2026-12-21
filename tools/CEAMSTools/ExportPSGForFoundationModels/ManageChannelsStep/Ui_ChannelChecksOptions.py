# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'Ui_ChannelChecksOptions.ui'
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
from PySide6.QtWidgets import (QApplication, QCheckBox, QFrame, QGridLayout,
    QHBoxLayout, QLabel, QPushButton, QSizePolicy,
    QSpacerItem, QSpinBox, QVBoxLayout, QWidget)

class Ui_ChannelChecksOptions(object):
    def setupUi(self, ChannelChecksOptions):
        if not ChannelChecksOptions.objectName():
            ChannelChecksOptions.setObjectName(u"ChannelChecksOptions")
        ChannelChecksOptions.resize(900, 700)
        self.verticalLayout = QVBoxLayout(ChannelChecksOptions)
        self.verticalLayout.setSpacing(16)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(19, 12, 19, 12)
        self.header_widget = QWidget(ChannelChecksOptions)
        self.header_widget.setObjectName(u"header_widget")
        self.header_widget_layout = QVBoxLayout(self.header_widget)
        self.header_widget_layout.setObjectName(u"header_widget_layout")
        self.header_widget_layout.setContentsMargins(0, 0, 0, 0)
        self.header_layout = QVBoxLayout()
        self.header_layout.setSpacing(6)
        self.header_layout.setObjectName(u"header_layout")
        self.title_label = QLabel(self.header_widget)
        self.title_label.setObjectName(u"title_label")
        font = QFont()
        font.setPointSize(18)
        font.setBold(True)
        self.title_label.setFont(font)

        self.header_layout.addWidget(self.title_label)

        self.subtitle_label = QLabel(self.header_widget)
        self.subtitle_label.setObjectName(u"subtitle_label")
        self.subtitle_label.setWordWrap(True)
        self.subtitle_label.setProperty(u"variant", u"help")

        self.header_layout.addWidget(self.subtitle_label)


        self.header_widget_layout.addLayout(self.header_layout)


        self.verticalLayout.addWidget(self.header_widget)

        self.checks_card = QFrame(ChannelChecksOptions)
        self.checks_card.setObjectName(u"checks_card")
        self.checks_card.setFrameShape(QFrame.Shape.StyledPanel)
        self.checks_card.setFrameShadow(QFrame.Shadow.Raised)
        self.checks_card_layout = QVBoxLayout(self.checks_card)
        self.checks_card_layout.setSpacing(10)
        self.checks_card_layout.setObjectName(u"checks_card_layout")
        self.checks_card_layout.setContentsMargins(10, 10, 10, 10)
        self.checks_title_label = QLabel(self.checks_card)
        self.checks_title_label.setObjectName(u"checks_title_label")
        font1 = QFont()
        font1.setBold(True)
        self.checks_title_label.setFont(font1)

        self.checks_card_layout.addWidget(self.checks_title_label)

        self.checks_help_label = QLabel(self.checks_card)
        self.checks_help_label.setObjectName(u"checks_help_label")
        self.checks_help_label.setWordWrap(True)
        self.checks_help_label.setProperty(u"variant", u"help")

        self.checks_card_layout.addWidget(self.checks_help_label)

        self.choices_grid = QGridLayout()
        self.choices_grid.setObjectName(u"choices_grid")
        self.choices_grid.setHorizontalSpacing(8)
        self.choices_grid.setVerticalSpacing(8)
        self.flat_checkbox = QCheckBox(self.checks_card)
        self.flat_checkbox.setObjectName(u"flat_checkbox")
        self.flat_checkbox.setChecked(True)

        self.choices_grid.addWidget(self.flat_checkbox, 0, 0, 1, 1)

        self.flat_spinbox = QSpinBox(self.checks_card)
        self.flat_spinbox.setObjectName(u"flat_spinbox")
        self.flat_spinbox.setMinimumSize(QSize(70, 0))
        self.flat_spinbox.setMinimum(5)
        self.flat_spinbox.setMaximum(100)
        self.flat_spinbox.setValue(50)

        self.choices_grid.addWidget(self.flat_spinbox, 0, 1, 1, 1)

        self.flat_unit_label = QLabel(self.checks_card)
        self.flat_unit_label.setObjectName(u"flat_unit_label")

        self.choices_grid.addWidget(self.flat_unit_label, 0, 2, 1, 1)

        self.clip_checkbox = QCheckBox(self.checks_card)
        self.clip_checkbox.setObjectName(u"clip_checkbox")
        self.clip_checkbox.setChecked(False)

        self.choices_grid.addWidget(self.clip_checkbox, 1, 0, 1, 1)

        self.clip_spinbox = QSpinBox(self.checks_card)
        self.clip_spinbox.setObjectName(u"clip_spinbox")
        self.clip_spinbox.setMinimumSize(QSize(70, 0))
        self.clip_spinbox.setMinimum(1)
        self.clip_spinbox.setMaximum(100)
        self.clip_spinbox.setValue(20)

        self.choices_grid.addWidget(self.clip_spinbox, 1, 1, 1, 1)

        self.clip_unit_label = QLabel(self.checks_card)
        self.clip_unit_label.setObjectName(u"clip_unit_label")

        self.choices_grid.addWidget(self.clip_unit_label, 1, 2, 1, 1)

        self.choices_spacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.choices_grid.addItem(self.choices_spacer, 0, 3, 1, 1)

        self.choices_grid.setColumnStretch(3, 1)

        self.checks_card_layout.addLayout(self.choices_grid)


        self.verticalLayout.addWidget(self.checks_card)

        self.about_checks_container = QWidget(ChannelChecksOptions)
        self.about_checks_container.setObjectName(u"about_checks_container")
        self.about_checks_container_layout = QVBoxLayout(self.about_checks_container)
        self.about_checks_container_layout.setObjectName(u"about_checks_container_layout")
        self.about_checks_container_layout.setContentsMargins(0, 0, 0, 0)
        self.about_checks_layout = QVBoxLayout()
        self.about_checks_layout.setSpacing(2)
        self.about_checks_layout.setObjectName(u"about_checks_layout")
        self.about_checks_buttons_layout = QHBoxLayout()
        self.about_checks_buttons_layout.setSpacing(0)
        self.about_checks_buttons_layout.setObjectName(u"about_checks_buttons_layout")
        self.about_checks_show_button = QPushButton(self.about_checks_container)
        self.about_checks_show_button.setObjectName(u"about_checks_show_button")
        self.about_checks_show_button.setFocusPolicy(Qt.FocusPolicy.TabFocus)
        self.about_checks_show_button.setFlat(True)
        self.about_checks_show_button.setProperty(u"variant", u"link")

        self.about_checks_buttons_layout.addWidget(self.about_checks_show_button)

        self.about_checks_hide_button = QPushButton(self.about_checks_container)
        self.about_checks_hide_button.setObjectName(u"about_checks_hide_button")
        self.about_checks_hide_button.setFocusPolicy(Qt.FocusPolicy.TabFocus)
        self.about_checks_hide_button.setVisible(False)
        self.about_checks_hide_button.setFlat(True)
        self.about_checks_hide_button.setProperty(u"variant", u"link")

        self.about_checks_buttons_layout.addWidget(self.about_checks_hide_button)

        self.about_checks_buttons_spacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.about_checks_buttons_layout.addItem(self.about_checks_buttons_spacer)


        self.about_checks_layout.addLayout(self.about_checks_buttons_layout)

        self.about_checks_widget = QWidget(self.about_checks_container)
        self.about_checks_widget.setObjectName(u"about_checks_widget")
        self.about_checks_widget.setVisible(False)
        self.about_checks_widget_layout = QVBoxLayout(self.about_checks_widget)
        self.about_checks_widget_layout.setSpacing(6)
        self.about_checks_widget_layout.setObjectName(u"about_checks_widget_layout")
        self.about_checks_widget_layout.setContentsMargins(0, 6, 0, 0)
        self.about_checks_label = QLabel(self.about_checks_widget)
        self.about_checks_label.setObjectName(u"about_checks_label")
        self.about_checks_label.setTextFormat(Qt.TextFormat.RichText)
        self.about_checks_label.setWordWrap(True)
        self.about_checks_label.setProperty(u"variant", u"help")

        self.about_checks_widget_layout.addWidget(self.about_checks_label)


        self.about_checks_layout.addWidget(self.about_checks_widget)


        self.about_checks_container_layout.addLayout(self.about_checks_layout)


        self.verticalLayout.addWidget(self.about_checks_container)


        self.retranslateUi(ChannelChecksOptions)
        self.about_checks_show_button.clicked.connect(self.about_checks_widget.show)
        self.about_checks_show_button.clicked.connect(self.about_checks_hide_button.show)
        self.about_checks_show_button.clicked.connect(self.about_checks_show_button.hide)
        self.about_checks_hide_button.clicked.connect(self.about_checks_widget.hide)
        self.about_checks_hide_button.clicked.connect(self.about_checks_hide_button.hide)
        self.about_checks_hide_button.clicked.connect(self.about_checks_show_button.show)

        QMetaObject.connectSlotsByName(ChannelChecksOptions)
    # setupUi

    def retranslateUi(self, ChannelChecksOptions):
        ChannelChecksOptions.setWindowTitle("")
        self.title_label.setText(QCoreApplication.translate("ChannelChecksOptions", u"Manage Channels", None))
        self.subtitle_label.setText(QCoreApplication.translate("ChannelChecksOptions", u"Check the channel names with the channel dictionary, then choose the corrupted, flat or clipped channels to leave out.", None))
        self.checks_title_label.setText(QCoreApplication.translate("ChannelChecksOptions", u"Flat and clipped channels", None))
        self.checks_help_label.setText(QCoreApplication.translate("ChannelChecksOptions", u"A ticked choice leaves out the channels beyond its share. The other flat or clipped channels are exported, with a warning in the log.", None))
        self.flat_checkbox.setText(QCoreApplication.translate("ChannelChecksOptions", u"Leave out the channels flat for more than", None))
#if QT_CONFIG(tooltip)
        self.flat_checkbox.setToolTip(QCoreApplication.translate("ChannelChecksOptions", u"Share of the windows of 30 s of the recording that are flat. From 5 %, the channel gets a warning in the log.", None))
#endif // QT_CONFIG(tooltip)
        self.flat_unit_label.setText(QCoreApplication.translate("ChannelChecksOptions", u"% of the recording", None))
        self.clip_checkbox.setText(QCoreApplication.translate("ChannelChecksOptions", u"Leave out the channels clipped for more than", None))
#if QT_CONFIG(tooltip)
        self.clip_checkbox.setToolTip(QCoreApplication.translate("ChannelChecksOptions", u"Share of the samples of the channel that are clipped. From 1 %, the channel gets a warning in the log.", None))
#endif // QT_CONFIG(tooltip)
        self.clip_unit_label.setText(QCoreApplication.translate("ChannelChecksOptions", u"% of the samples", None))
        self.about_checks_show_button.setText(QCoreApplication.translate("ChannelChecksOptions", u"\u203a About the flat and clipped channels", None))
        self.about_checks_hide_button.setText(QCoreApplication.translate("ChannelChecksOptions", u"\u2304 About the flat and clipped channels", None))
        self.about_checks_label.setText(QCoreApplication.translate("ChannelChecksOptions", u"\"Channel Checks\" checks the channels that no artifact detection has analysed, such as the ECG, the EMG or the breathing.<br/><b>Flat channels</b><br/>\u2022 The recording is cut into windows of 30 s. A window is flat when the signal barely moves in it, with less than 1 % of the variation of the most active windows of the channel.<br/>\u2022 The share of the flat windows is the \"% of the recording\" of the choice.<br/><b>Clipped channels</b><br/>\u2022 A signal is clipped when it goes beyond the range that the device or the file can record. Its peaks are cut off and stay at the edge of this range.<br/>\u2022 A sample is counted as clipped when it is at this edge. In an EDF file, the edge is the range written in its header. In the other files, it is the lowest or the highest value of the channel.<br/>\u2022 The share of the clipped samples is the \"% of the samples\" of the choice.<br/><b>Warnings</b><br/>\u2022 A channel flat for more than 5 % of the recording, or clipped for more than 1 % of its samples, ge"
                        "ts a warning in the log, even when it is exported.<br/><b>Channels not checked</b><br/>\u2022 The values of some channels change by steps and often stay the same for minutes, such as the SpO2 (97 %, then 96 %), the heart rate, the body position or the light. These channels would look flat or clipped while they are normal, so they are not checked.<br/>\u2022 A channel is taken as such when most of its consecutive samples are equal.", None))
    # retranslateUi

