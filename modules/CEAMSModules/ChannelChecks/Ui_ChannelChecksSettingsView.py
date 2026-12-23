# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'Ui_ChannelChecksSettingsView.ui'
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
from PySide6.QtWidgets import (QApplication, QDoubleSpinBox, QFrame, QGridLayout,
    QHBoxLayout, QLabel, QLineEdit, QSizePolicy,
    QSpacerItem, QVBoxLayout, QWidget)

class Ui_ChannelChecksSettingsView(object):
    def setupUi(self, ChannelChecksSettingsView):
        if not ChannelChecksSettingsView.objectName():
            ChannelChecksSettingsView.setObjectName(u"ChannelChecksSettingsView")
        ChannelChecksSettingsView.resize(711, 560)
        self.verticalLayout = QVBoxLayout(ChannelChecksSettingsView)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(19, 12, 19, 12)
        self.content_row = QHBoxLayout()
        self.content_row.setObjectName(u"content_row")
        self.content_widget = QWidget(ChannelChecksSettingsView)
        self.content_widget.setObjectName(u"content_widget")
        self.content_widget.setMaximumSize(QSize(800, 16777215))
        self.content_layout = QVBoxLayout(self.content_widget)
        self.content_layout.setSpacing(16)
        self.content_layout.setObjectName(u"content_layout")
        self.content_layout.setContentsMargins(0, 0, 0, 0)
        self.detection_card = QFrame(self.content_widget)
        self.detection_card.setObjectName(u"detection_card")
        self.detection_card.setFrameShape(QFrame.Shape.StyledPanel)
        self.detection_card.setFrameShadow(QFrame.Shadow.Raised)
        self.detection_card_layout = QVBoxLayout(self.detection_card)
        self.detection_card_layout.setSpacing(10)
        self.detection_card_layout.setObjectName(u"detection_card_layout")
        self.detection_card_layout.setContentsMargins(10, 10, 10, 10)
        self.detection_title_label = QLabel(self.detection_card)
        self.detection_title_label.setObjectName(u"detection_title_label")
        font = QFont()
        font.setBold(True)
        self.detection_title_label.setFont(font)

        self.detection_card_layout.addWidget(self.detection_title_label)

        self.detection_grid = QGridLayout()
        self.detection_grid.setObjectName(u"detection_grid")
        self.detection_grid.setHorizontalSpacing(12)
        self.detection_grid.setVerticalSpacing(10)
        self.exclusion_markers_label = QLabel(self.detection_card)
        self.exclusion_markers_label.setObjectName(u"exclusion_markers_label")

        self.detection_grid.addWidget(self.exclusion_markers_label, 0, 0, 1, 4)

        self.exclusion_markers_lineedit = QLineEdit(self.detection_card)
        self.exclusion_markers_lineedit.setObjectName(u"exclusion_markers_lineedit")

        self.detection_grid.addWidget(self.exclusion_markers_lineedit, 1, 0, 1, 4)

        self.analysed_groups_label = QLabel(self.detection_card)
        self.analysed_groups_label.setObjectName(u"analysed_groups_label")

        self.detection_grid.addWidget(self.analysed_groups_label, 2, 0, 1, 4)

        self.analysed_groups_lineedit = QLineEdit(self.detection_card)
        self.analysed_groups_lineedit.setObjectName(u"analysed_groups_lineedit")

        self.detection_grid.addWidget(self.analysed_groups_lineedit, 3, 0, 1, 4)

        self.detection_grid_spacer = QSpacerItem(0, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.detection_grid.addItem(self.detection_grid_spacer, 0, 3, 1, 1)

        self.detection_grid.setColumnStretch(3, 1)

        self.detection_card_layout.addLayout(self.detection_grid)

        self.detection_help_label = QLabel(self.detection_card)
        self.detection_help_label.setObjectName(u"detection_help_label")
        font1 = QFont()
        font1.setPointSize(10)
        self.detection_help_label.setFont(font1)
        self.detection_help_label.setWordWrap(True)
        self.detection_help_label.setProperty(u"variant", u"help")

        self.detection_card_layout.addWidget(self.detection_help_label)

        self.detection_card_spacer = QSpacerItem(20, 0, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.detection_card_layout.addItem(self.detection_card_spacer)


        self.content_layout.addWidget(self.detection_card)

        self.flat_clip_row = QHBoxLayout()
        self.flat_clip_row.setSpacing(16)
        self.flat_clip_row.setObjectName(u"flat_clip_row")
        self.flat_card = QFrame(self.content_widget)
        self.flat_card.setObjectName(u"flat_card")
        self.flat_card.setFrameShape(QFrame.Shape.StyledPanel)
        self.flat_card.setFrameShadow(QFrame.Shadow.Raised)
        self.flat_card_layout = QVBoxLayout(self.flat_card)
        self.flat_card_layout.setSpacing(10)
        self.flat_card_layout.setObjectName(u"flat_card_layout")
        self.flat_card_layout.setContentsMargins(10, 10, 10, 10)
        self.flat_title_label = QLabel(self.flat_card)
        self.flat_title_label.setObjectName(u"flat_title_label")
        self.flat_title_label.setFont(font)

        self.flat_card_layout.addWidget(self.flat_title_label)

        self.flat_grid = QGridLayout()
        self.flat_grid.setObjectName(u"flat_grid")
        self.flat_grid.setHorizontalSpacing(12)
        self.flat_grid.setVerticalSpacing(10)
        self.flat_window_label = QLabel(self.flat_card)
        self.flat_window_label.setObjectName(u"flat_window_label")

        self.flat_grid.addWidget(self.flat_window_label, 0, 0, 1, 1)

        self.flat_window_spinbox = QDoubleSpinBox(self.flat_card)
        self.flat_window_spinbox.setObjectName(u"flat_window_spinbox")
        self.flat_window_spinbox.setDecimals(0)
        self.flat_window_spinbox.setMinimum(1.000000000000000)
        self.flat_window_spinbox.setMaximum(600.000000000000000)
        self.flat_window_spinbox.setSingleStep(5.000000000000000)

        self.flat_grid.addWidget(self.flat_window_spinbox, 0, 1, 1, 1)

        self.flat_window_unit_label = QLabel(self.flat_card)
        self.flat_window_unit_label.setObjectName(u"flat_window_unit_label")
        self.flat_window_unit_label.setProperty(u"variant", u"help")

        self.flat_grid.addWidget(self.flat_window_unit_label, 0, 2, 1, 1)

        self.flat_relative_label = QLabel(self.flat_card)
        self.flat_relative_label.setObjectName(u"flat_relative_label")

        self.flat_grid.addWidget(self.flat_relative_label, 1, 0, 1, 1)

        self.flat_relative_spinbox = QDoubleSpinBox(self.flat_card)
        self.flat_relative_spinbox.setObjectName(u"flat_relative_spinbox")
        self.flat_relative_spinbox.setDecimals(1)
        self.flat_relative_spinbox.setMinimum(0.100000000000000)
        self.flat_relative_spinbox.setMaximum(50.000000000000000)
        self.flat_relative_spinbox.setSingleStep(0.500000000000000)

        self.flat_grid.addWidget(self.flat_relative_spinbox, 1, 1, 1, 1)

        self.flat_relative_unit_label = QLabel(self.flat_card)
        self.flat_relative_unit_label.setObjectName(u"flat_relative_unit_label")
        self.flat_relative_unit_label.setProperty(u"variant", u"help")

        self.flat_grid.addWidget(self.flat_relative_unit_label, 1, 2, 1, 1)

        self.flat_warn_label = QLabel(self.flat_card)
        self.flat_warn_label.setObjectName(u"flat_warn_label")

        self.flat_grid.addWidget(self.flat_warn_label, 2, 0, 1, 1)

        self.flat_warn_spinbox = QDoubleSpinBox(self.flat_card)
        self.flat_warn_spinbox.setObjectName(u"flat_warn_spinbox")
        self.flat_warn_spinbox.setDecimals(1)
        self.flat_warn_spinbox.setMinimum(0.000000000000000)
        self.flat_warn_spinbox.setMaximum(100.000000000000000)
        self.flat_warn_spinbox.setSingleStep(1.000000000000000)

        self.flat_grid.addWidget(self.flat_warn_spinbox, 2, 1, 1, 1)

        self.flat_warn_unit_label = QLabel(self.flat_card)
        self.flat_warn_unit_label.setObjectName(u"flat_warn_unit_label")
        self.flat_warn_unit_label.setProperty(u"variant", u"help")

        self.flat_grid.addWidget(self.flat_warn_unit_label, 2, 2, 1, 1)

        self.flat_exclude_label = QLabel(self.flat_card)
        self.flat_exclude_label.setObjectName(u"flat_exclude_label")

        self.flat_grid.addWidget(self.flat_exclude_label, 3, 0, 1, 1)

        self.flat_exclude_spinbox = QDoubleSpinBox(self.flat_card)
        self.flat_exclude_spinbox.setObjectName(u"flat_exclude_spinbox")
        self.flat_exclude_spinbox.setDecimals(1)
        self.flat_exclude_spinbox.setMinimum(0.000000000000000)
        self.flat_exclude_spinbox.setMaximum(100.000000000000000)
        self.flat_exclude_spinbox.setSingleStep(1.000000000000000)

        self.flat_grid.addWidget(self.flat_exclude_spinbox, 3, 1, 1, 1)

        self.flat_exclude_unit_label = QLabel(self.flat_card)
        self.flat_exclude_unit_label.setObjectName(u"flat_exclude_unit_label")
        self.flat_exclude_unit_label.setProperty(u"variant", u"help")

        self.flat_grid.addWidget(self.flat_exclude_unit_label, 3, 2, 1, 1)

        self.flat_grid_spacer = QSpacerItem(0, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.flat_grid.addItem(self.flat_grid_spacer, 0, 3, 1, 1)

        self.flat_grid.setColumnStretch(3, 1)

        self.flat_card_layout.addLayout(self.flat_grid)

        self.flat_help_label = QLabel(self.flat_card)
        self.flat_help_label.setObjectName(u"flat_help_label")
        self.flat_help_label.setFont(font1)
        self.flat_help_label.setWordWrap(True)
        self.flat_help_label.setProperty(u"variant", u"help")

        self.flat_card_layout.addWidget(self.flat_help_label)

        self.flat_card_spacer = QSpacerItem(20, 0, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.flat_card_layout.addItem(self.flat_card_spacer)


        self.flat_clip_row.addWidget(self.flat_card)

        self.clip_card = QFrame(self.content_widget)
        self.clip_card.setObjectName(u"clip_card")
        self.clip_card.setFrameShape(QFrame.Shape.StyledPanel)
        self.clip_card.setFrameShadow(QFrame.Shadow.Raised)
        self.clip_card_layout = QVBoxLayout(self.clip_card)
        self.clip_card_layout.setSpacing(10)
        self.clip_card_layout.setObjectName(u"clip_card_layout")
        self.clip_card_layout.setContentsMargins(10, 10, 10, 10)
        self.clip_title_label = QLabel(self.clip_card)
        self.clip_title_label.setObjectName(u"clip_title_label")
        self.clip_title_label.setFont(font)

        self.clip_card_layout.addWidget(self.clip_title_label)

        self.clip_grid = QGridLayout()
        self.clip_grid.setObjectName(u"clip_grid")
        self.clip_grid.setHorizontalSpacing(12)
        self.clip_grid.setVerticalSpacing(10)
        self.clip_warn_label = QLabel(self.clip_card)
        self.clip_warn_label.setObjectName(u"clip_warn_label")

        self.clip_grid.addWidget(self.clip_warn_label, 0, 0, 1, 1)

        self.clip_warn_spinbox = QDoubleSpinBox(self.clip_card)
        self.clip_warn_spinbox.setObjectName(u"clip_warn_spinbox")
        self.clip_warn_spinbox.setDecimals(1)
        self.clip_warn_spinbox.setMinimum(0.000000000000000)
        self.clip_warn_spinbox.setMaximum(100.000000000000000)
        self.clip_warn_spinbox.setSingleStep(1.000000000000000)

        self.clip_grid.addWidget(self.clip_warn_spinbox, 0, 1, 1, 1)

        self.clip_warn_unit_label = QLabel(self.clip_card)
        self.clip_warn_unit_label.setObjectName(u"clip_warn_unit_label")
        self.clip_warn_unit_label.setProperty(u"variant", u"help")

        self.clip_grid.addWidget(self.clip_warn_unit_label, 0, 2, 1, 1)

        self.clip_exclude_label = QLabel(self.clip_card)
        self.clip_exclude_label.setObjectName(u"clip_exclude_label")

        self.clip_grid.addWidget(self.clip_exclude_label, 1, 0, 1, 1)

        self.clip_exclude_spinbox = QDoubleSpinBox(self.clip_card)
        self.clip_exclude_spinbox.setObjectName(u"clip_exclude_spinbox")
        self.clip_exclude_spinbox.setDecimals(1)
        self.clip_exclude_spinbox.setMinimum(0.000000000000000)
        self.clip_exclude_spinbox.setMaximum(100.000000000000000)
        self.clip_exclude_spinbox.setSingleStep(1.000000000000000)

        self.clip_grid.addWidget(self.clip_exclude_spinbox, 1, 1, 1, 1)

        self.clip_exclude_unit_label = QLabel(self.clip_card)
        self.clip_exclude_unit_label.setObjectName(u"clip_exclude_unit_label")
        self.clip_exclude_unit_label.setProperty(u"variant", u"help")

        self.clip_grid.addWidget(self.clip_exclude_unit_label, 1, 2, 1, 1)

        self.clip_grid_spacer = QSpacerItem(0, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.clip_grid.addItem(self.clip_grid_spacer, 0, 3, 1, 1)

        self.clip_grid.setColumnStretch(3, 1)

        self.clip_card_layout.addLayout(self.clip_grid)

        self.clip_help_label = QLabel(self.clip_card)
        self.clip_help_label.setObjectName(u"clip_help_label")
        self.clip_help_label.setFont(font1)
        self.clip_help_label.setWordWrap(True)
        self.clip_help_label.setProperty(u"variant", u"help")

        self.clip_card_layout.addWidget(self.clip_help_label)

        self.clip_card_spacer = QSpacerItem(20, 0, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.clip_card_layout.addItem(self.clip_card_spacer)


        self.flat_clip_row.addWidget(self.clip_card)

        self.flat_clip_row.setStretch(0, 1)
        self.flat_clip_row.setStretch(1, 1)

        self.content_layout.addLayout(self.flat_clip_row)

        self.missing_card = QFrame(self.content_widget)
        self.missing_card.setObjectName(u"missing_card")
        self.missing_card.setFrameShape(QFrame.Shape.StyledPanel)
        self.missing_card.setFrameShadow(QFrame.Shadow.Raised)
        self.missing_card_layout = QVBoxLayout(self.missing_card)
        self.missing_card_layout.setSpacing(10)
        self.missing_card_layout.setObjectName(u"missing_card_layout")
        self.missing_card_layout.setContentsMargins(10, 10, 10, 10)
        self.missing_title_label = QLabel(self.missing_card)
        self.missing_title_label.setObjectName(u"missing_title_label")
        self.missing_title_label.setFont(font)

        self.missing_card_layout.addWidget(self.missing_title_label)

        self.missing_grid = QGridLayout()
        self.missing_grid.setObjectName(u"missing_grid")
        self.missing_grid.setHorizontalSpacing(12)
        self.missing_grid.setVerticalSpacing(10)
        self.nan_limit_label = QLabel(self.missing_card)
        self.nan_limit_label.setObjectName(u"nan_limit_label")

        self.missing_grid.addWidget(self.nan_limit_label, 0, 0, 1, 1)

        self.nan_limit_spinbox = QDoubleSpinBox(self.missing_card)
        self.nan_limit_spinbox.setObjectName(u"nan_limit_spinbox")
        self.nan_limit_spinbox.setDecimals(1)
        self.nan_limit_spinbox.setMinimum(0.000000000000000)
        self.nan_limit_spinbox.setMaximum(60.000000000000000)
        self.nan_limit_spinbox.setSingleStep(0.500000000000000)

        self.missing_grid.addWidget(self.nan_limit_spinbox, 0, 1, 1, 1)

        self.nan_limit_unit_label = QLabel(self.missing_card)
        self.nan_limit_unit_label.setObjectName(u"nan_limit_unit_label")
        self.nan_limit_unit_label.setProperty(u"variant", u"help")

        self.missing_grid.addWidget(self.nan_limit_unit_label, 0, 2, 1, 1)

        self.gap_limit_label = QLabel(self.missing_card)
        self.gap_limit_label.setObjectName(u"gap_limit_label")

        self.missing_grid.addWidget(self.gap_limit_label, 1, 0, 1, 1)

        self.gap_limit_spinbox = QDoubleSpinBox(self.missing_card)
        self.gap_limit_spinbox.setObjectName(u"gap_limit_spinbox")
        self.gap_limit_spinbox.setDecimals(0)
        self.gap_limit_spinbox.setMinimum(0.000000000000000)
        self.gap_limit_spinbox.setMaximum(3600.000000000000000)
        self.gap_limit_spinbox.setSingleStep(5.000000000000000)

        self.missing_grid.addWidget(self.gap_limit_spinbox, 1, 1, 1, 1)

        self.gap_limit_unit_label = QLabel(self.missing_card)
        self.gap_limit_unit_label.setObjectName(u"gap_limit_unit_label")
        self.gap_limit_unit_label.setProperty(u"variant", u"help")

        self.missing_grid.addWidget(self.gap_limit_unit_label, 1, 2, 1, 1)

        self.missing_grid_spacer = QSpacerItem(0, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.missing_grid.addItem(self.missing_grid_spacer, 0, 3, 1, 1)

        self.missing_grid.setColumnStretch(3, 1)

        self.missing_card_layout.addLayout(self.missing_grid)

        self.missing_help_label = QLabel(self.missing_card)
        self.missing_help_label.setObjectName(u"missing_help_label")
        self.missing_help_label.setFont(font1)
        self.missing_help_label.setWordWrap(True)
        self.missing_help_label.setProperty(u"variant", u"help")

        self.missing_card_layout.addWidget(self.missing_help_label)

        self.missing_card_spacer = QSpacerItem(20, 0, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.missing_card_layout.addItem(self.missing_card_spacer)


        self.content_layout.addWidget(self.missing_card)

        self.about_checks_layout = QVBoxLayout()
        self.about_checks_layout.setSpacing(6)
        self.about_checks_layout.setObjectName(u"about_checks_layout")
        self.about_checks_title_label = QLabel(self.content_widget)
        self.about_checks_title_label.setObjectName(u"about_checks_title_label")
        self.about_checks_title_label.setFont(font)

        self.about_checks_layout.addWidget(self.about_checks_title_label)

        self.about_checks_label = QLabel(self.content_widget)
        self.about_checks_label.setObjectName(u"about_checks_label")
        self.about_checks_label.setTextFormat(Qt.TextFormat.RichText)
        self.about_checks_label.setWordWrap(True)
        self.about_checks_label.setProperty(u"variant", u"help")

        self.about_checks_layout.addWidget(self.about_checks_label)


        self.content_layout.addLayout(self.about_checks_layout)


        self.content_row.addWidget(self.content_widget)

        self.content_spacer = QSpacerItem(0, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.content_row.addItem(self.content_spacer)

        self.content_row.setStretch(0, 1)

        self.verticalLayout.addLayout(self.content_row)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer)


        self.retranslateUi(ChannelChecksSettingsView)

        QMetaObject.connectSlotsByName(ChannelChecksSettingsView)
    # setupUi

    def retranslateUi(self, ChannelChecksSettingsView):
        ChannelChecksSettingsView.setWindowTitle(QCoreApplication.translate("ChannelChecksSettingsView", u"Form", None))
        self.detection_title_label.setText(QCoreApplication.translate("ChannelChecksSettingsView", u"Artifact detections", None))
#if QT_CONFIG(tooltip)
        self.exclusion_markers_label.setToolTip(QCoreApplication.translate("ChannelChecksSettingsView", u"Event groups that an artifact detection writes over a channel it excludes, such as art_snooz_channel of \"Detect EEG Artifacts\". A channel with such an event is excluded.", None))
#endif // QT_CONFIG(tooltip)
        self.exclusion_markers_label.setText(QCoreApplication.translate("ChannelChecksSettingsView", u"Exclusion markers", None))
#if QT_CONFIG(tooltip)
        self.analysed_groups_label.setToolTip(QCoreApplication.translate("ChannelChecksSettingsView", u"Event groups of the artifact detections, \"Detect EEG Artifacts\" and the oxygen saturation report by default. On a channel with such events, the flat parts and the clipping are left to the detection.", None))
#endif // QT_CONFIG(tooltip)
        self.analysed_groups_label.setText(QCoreApplication.translate("ChannelChecksSettingsView", u"Detection groups", None))
        self.detection_help_label.setText(QCoreApplication.translate("ChannelChecksSettingsView", u"Event groups separated by commas, * for any text.", None))
        self.flat_title_label.setText(QCoreApplication.translate("ChannelChecksSettingsView", u"Flat parts", None))
#if QT_CONFIG(tooltip)
        self.flat_window_label.setToolTip(QCoreApplication.translate("ChannelChecksSettingsView", u"Length of the windows in which the variation of the channel is measured.", None))
#endif // QT_CONFIG(tooltip)
        self.flat_window_label.setText(QCoreApplication.translate("ChannelChecksSettingsView", u"Window", None))
        self.flat_window_unit_label.setText(QCoreApplication.translate("ChannelChecksSettingsView", u"s", None))
#if QT_CONFIG(tooltip)
        self.flat_relative_label.setToolTip(QCoreApplication.translate("ChannelChecksSettingsView", u"A window is flat when its variation (standard deviation) is under this share of the variation of the active signal, the 95th percentile of the windows.", None))
#endif // QT_CONFIG(tooltip)
        self.flat_relative_label.setText(QCoreApplication.translate("ChannelChecksSettingsView", u"Flat under", None))
        self.flat_relative_unit_label.setText(QCoreApplication.translate("ChannelChecksSettingsView", u"%", None))
#if QT_CONFIG(tooltip)
        self.flat_warn_label.setToolTip(QCoreApplication.translate("ChannelChecksSettingsView", u"Share of flat windows above which the channel gets a warning.", None))
#endif // QT_CONFIG(tooltip)
        self.flat_warn_label.setText(QCoreApplication.translate("ChannelChecksSettingsView", u"Warning above", None))
        self.flat_warn_unit_label.setText(QCoreApplication.translate("ChannelChecksSettingsView", u"%", None))
#if QT_CONFIG(tooltip)
        self.flat_exclude_label.setToolTip(QCoreApplication.translate("ChannelChecksSettingsView", u"Share of flat windows above which the channel is excluded.", None))
#endif // QT_CONFIG(tooltip)
        self.flat_exclude_label.setText(QCoreApplication.translate("ChannelChecksSettingsView", u"Excluded above", None))
        self.flat_exclude_unit_label.setText(QCoreApplication.translate("ChannelChecksSettingsView", u"%", None))
        self.flat_help_label.setText(QCoreApplication.translate("ChannelChecksSettingsView", u"The shares are of the windows of the recording.", None))
        self.clip_title_label.setText(QCoreApplication.translate("ChannelChecksSettingsView", u"Clipping", None))
#if QT_CONFIG(tooltip)
        self.clip_warn_label.setToolTip(QCoreApplication.translate("ChannelChecksSettingsView", u"Share of clipped samples above which the channel gets a warning.", None))
#endif // QT_CONFIG(tooltip)
        self.clip_warn_label.setText(QCoreApplication.translate("ChannelChecksSettingsView", u"Warning above", None))
        self.clip_warn_unit_label.setText(QCoreApplication.translate("ChannelChecksSettingsView", u"%", None))
#if QT_CONFIG(tooltip)
        self.clip_exclude_label.setToolTip(QCoreApplication.translate("ChannelChecksSettingsView", u"Share of clipped samples above which the channel is excluded.", None))
#endif // QT_CONFIG(tooltip)
        self.clip_exclude_label.setText(QCoreApplication.translate("ChannelChecksSettingsView", u"Excluded above", None))
        self.clip_exclude_unit_label.setText(QCoreApplication.translate("ChannelChecksSettingsView", u"%", None))
        self.clip_help_label.setText(QCoreApplication.translate("ChannelChecksSettingsView", u"The shares are of the samples of the channel.", None))
        self.missing_title_label.setText(QCoreApplication.translate("ChannelChecksSettingsView", u"Missing values and gaps", None))
#if QT_CONFIG(tooltip)
        self.nan_limit_label.setToolTip(QCoreApplication.translate("ChannelChecksSettingsView", u"Runs of missing values in a channel are filled up to this length. A longer run excludes the channel.", None))
#endif // QT_CONFIG(tooltip)
        self.nan_limit_label.setText(QCoreApplication.translate("ChannelChecksSettingsView", u"Fill runs up to", None))
        self.nan_limit_unit_label.setText(QCoreApplication.translate("ChannelChecksSettingsView", u"s", None))
#if QT_CONFIG(tooltip)
        self.gap_limit_label.setToolTip(QCoreApplication.translate("ChannelChecksSettingsView", u"Gaps between two sections of a discontinuous recording are filled up to this length. After a longer gap, only the longest part of the recording is kept.", None))
#endif // QT_CONFIG(tooltip)
        self.gap_limit_label.setText(QCoreApplication.translate("ChannelChecksSettingsView", u"Fill gaps up to", None))
        self.gap_limit_unit_label.setText(QCoreApplication.translate("ChannelChecksSettingsView", u"s", None))
        self.missing_help_label.setText(QCoreApplication.translate("ChannelChecksSettingsView", u"A longer run excludes the channel. After a longer gap, only the longest part of the recording is kept.", None))
        self.about_checks_title_label.setText(QCoreApplication.translate("ChannelChecksSettingsView", u"About the checks", None))
        self.about_checks_label.setText(QCoreApplication.translate("ChannelChecksSettingsView", u"Each channel is usable, usable with a warning, or excluded.<br/>\u2022 An exclusion marker of an artifact detection excludes its channel. On the channels a detection analysed, the flat parts and the clipping are left to it.<br/>\u2022 A window is flat when its variation is under the share set in \"Flat under\" of the variation of the active signal.<br/>\u2022 A sample is clipped when it is at the limit of the header range (EDF files) or at the lowest or highest value of the channel.<br/>\u2022 Flat parts and clipping are not checked on the channels whose values change in steps, such as SpO2 or a heart rate.", None))
    # retranslateUi

