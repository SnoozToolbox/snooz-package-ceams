# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'Ui_ResampleSettingsView.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QFrame, QGridLayout,
    QHBoxLayout, QLabel, QLineEdit, QSizePolicy,
    QSpacerItem, QVBoxLayout, QWidget)

class Ui_ResampleSettingsView(object):
    def setupUi(self, ResampleSettingsView):
        if not ResampleSettingsView.objectName():
            ResampleSettingsView.setObjectName(u"ResampleSettingsView")
        ResampleSettingsView.resize(711, 420)
        self.verticalLayout = QVBoxLayout(ResampleSettingsView)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(19, 12, 19, 12)
        self.content_row = QHBoxLayout()
        self.content_row.setObjectName(u"content_row")
        self.content_widget = QWidget(ResampleSettingsView)
        self.content_widget.setObjectName(u"content_widget")
        self.content_widget.setMaximumSize(QSize(800, 16777215))
        self.content_layout = QVBoxLayout(self.content_widget)
        self.content_layout.setSpacing(16)
        self.content_layout.setObjectName(u"content_layout")
        self.content_layout.setContentsMargins(0, 0, 0, 0)
        self.settings_card = QFrame(self.content_widget)
        self.settings_card.setObjectName(u"settings_card")
        self.settings_card.setFrameShape(QFrame.Shape.StyledPanel)
        self.settings_card.setFrameShadow(QFrame.Shadow.Raised)
        self.settings_card_layout = QVBoxLayout(self.settings_card)
        self.settings_card_layout.setSpacing(10)
        self.settings_card_layout.setObjectName(u"settings_card_layout")
        self.settings_card_layout.setContentsMargins(10, 10, 10, 10)
        self.settings_title_label = QLabel(self.settings_card)
        self.settings_title_label.setObjectName(u"settings_title_label")
        font = QFont()
        font.setBold(True)
        self.settings_title_label.setFont(font)

        self.settings_card_layout.addWidget(self.settings_title_label)

        self.settings_grid = QGridLayout()
        self.settings_grid.setObjectName(u"settings_grid")
        self.settings_grid.setHorizontalSpacing(12)
        self.settings_grid.setVerticalSpacing(10)
        self.target_sample_rate_label = QLabel(self.settings_card)
        self.target_sample_rate_label.setObjectName(u"target_sample_rate_label")

        self.settings_grid.addWidget(self.target_sample_rate_label, 0, 0, 1, 1)

        self.target_sample_rate_lineedit = QLineEdit(self.settings_card)
        self.target_sample_rate_lineedit.setObjectName(u"target_sample_rate_lineedit")

        self.settings_grid.addWidget(self.target_sample_rate_lineedit, 0, 1, 1, 1)

        self.target_sample_rate_unit_label = QLabel(self.settings_card)
        self.target_sample_rate_unit_label.setObjectName(u"target_sample_rate_unit_label")
        self.target_sample_rate_unit_label.setProperty(u"variant", u"help")

        self.settings_grid.addWidget(self.target_sample_rate_unit_label, 0, 2, 1, 1)

        self.settings_grid_spacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.settings_grid.addItem(self.settings_grid_spacer, 0, 3, 1, 1)

        self.method_label = QLabel(self.settings_card)
        self.method_label.setObjectName(u"method_label")

        self.settings_grid.addWidget(self.method_label, 1, 0, 1, 1)

        self.method_combobox = QComboBox(self.settings_card)
        self.method_combobox.addItem("")
        self.method_combobox.addItem("")
        self.method_combobox.setObjectName(u"method_combobox")

        self.settings_grid.addWidget(self.method_combobox, 1, 1, 1, 2)

        self.settings_grid.setColumnStretch(3, 1)

        self.settings_card_layout.addLayout(self.settings_grid)

        self.method_help_label = QLabel(self.settings_card)
        self.method_help_label.setObjectName(u"method_help_label")
        font1 = QFont()
        font1.setPointSize(10)
        self.method_help_label.setFont(font1)
        self.method_help_label.setWordWrap(True)
        self.method_help_label.setProperty(u"variant", u"help")

        self.settings_card_layout.addWidget(self.method_help_label)


        self.content_layout.addWidget(self.settings_card)

        self.about_methods_layout = QVBoxLayout()
        self.about_methods_layout.setSpacing(6)
        self.about_methods_layout.setObjectName(u"about_methods_layout")
        self.about_methods_title_label = QLabel(self.content_widget)
        self.about_methods_title_label.setObjectName(u"about_methods_title_label")
        self.about_methods_title_label.setFont(font)

        self.about_methods_layout.addWidget(self.about_methods_title_label)

        self.about_methods_label = QLabel(self.content_widget)
        self.about_methods_label.setObjectName(u"about_methods_label")
        self.about_methods_label.setTextFormat(Qt.TextFormat.RichText)
        self.about_methods_label.setWordWrap(True)
        self.about_methods_label.setProperty(u"variant", u"help")

        self.about_methods_layout.addWidget(self.about_methods_label)


        self.content_layout.addLayout(self.about_methods_layout)


        self.content_row.addWidget(self.content_widget)

        self.content_spacer = QSpacerItem(0, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.content_row.addItem(self.content_spacer)

        self.content_row.setStretch(0, 1)

        self.verticalLayout.addLayout(self.content_row)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer)


        self.retranslateUi(ResampleSettingsView)

        QMetaObject.connectSlotsByName(ResampleSettingsView)
    # setupUi

    def retranslateUi(self, ResampleSettingsView):
        ResampleSettingsView.setWindowTitle(QCoreApplication.translate("ResampleSettingsView", u"Form", None))
        self.settings_title_label.setText(QCoreApplication.translate("ResampleSettingsView", u"Resample settings", None))
#if QT_CONFIG(tooltip)
        self.target_sample_rate_label.setToolTip(QCoreApplication.translate("ResampleSettingsView", u"The sample rate of the signals after resampling.", None))
#endif // QT_CONFIG(tooltip)
        self.target_sample_rate_label.setText(QCoreApplication.translate("ResampleSettingsView", u"Target sample rate", None))
        self.target_sample_rate_unit_label.setText(QCoreApplication.translate("ResampleSettingsView", u"Hz", None))
#if QT_CONFIG(tooltip)
        self.method_label.setToolTip(QCoreApplication.translate("ResampleSettingsView", u"How the samples at the new sample rate are computed. The two methods give different values. For a model, use the method it was trained with.", None))
#endif // QT_CONFIG(tooltip)
        self.method_label.setText(QCoreApplication.translate("ResampleSettingsView", u"Method", None))
        self.method_combobox.setItemText(0, QCoreApplication.translate("ResampleSettingsView", u"FFT", None))
        self.method_combobox.setItemText(1, QCoreApplication.translate("ResampleSettingsView", u"Linear interpolation", None))

        self.method_help_label.setText(QCoreApplication.translate("ResampleSettingsView", u"Choose \"FFT\" for the analyses in Snooz. Choose \"Linear interpolation\" to prepare signals for a model trained on signals resampled this way, such as the sleep foundation model SleepFM.", None))
        self.about_methods_title_label.setText(QCoreApplication.translate("ResampleSettingsView", u"About the methods", None))
        self.about_methods_label.setText(QCoreApplication.translate("ResampleSettingsView", u"Two methods compute the new samples.<br/>\u2022 \"FFT\" resamples in the frequency domain.<br/>\u2022 \"Linear interpolation\" draws straight lines between the original samples. When the sample rate goes down, a zero-phase Butterworth low-pass filter of order 4 first removes the frequencies above half the target sample rate.", None))
    # retranslateUi

