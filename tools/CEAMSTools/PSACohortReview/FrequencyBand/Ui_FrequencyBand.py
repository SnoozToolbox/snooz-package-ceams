# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'Ui_FrequencyBand.ui'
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
from PySide6.QtWidgets import (QAbstractItemView, QApplication, QFrame, QHBoxLayout,
    QHeaderView, QLabel, QPushButton, QSizePolicy,
    QSpacerItem, QTableView, QVBoxLayout, QWidget)
import themes_rc

class Ui_FrequencyBand(object):
    def setupUi(self, FrequencyBand):
        if not FrequencyBand.objectName():
            FrequencyBand.setObjectName(u"FrequencyBand")
        FrequencyBand.resize(961, 906)
        self.verticalLayout = QVBoxLayout(FrequencyBand)
        self.verticalLayout.setSpacing(16)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(19, 12, 19, 12)
        self.header_layout = QVBoxLayout()
        self.header_layout.setSpacing(6)
        self.header_layout.setObjectName(u"header_layout")
        self.title_label = QLabel(FrequencyBand)
        self.title_label.setObjectName(u"title_label")
        font = QFont()
        font.setPointSize(18)
        font.setBold(True)
        self.title_label.setFont(font)

        self.header_layout.addWidget(self.title_label)

        self.subtitle_label = QLabel(FrequencyBand)
        self.subtitle_label.setObjectName(u"subtitle_label")
        self.subtitle_label.setWordWrap(True)
        self.subtitle_label.setProperty(u"variant", u"help")

        self.header_layout.addWidget(self.subtitle_label)


        self.verticalLayout.addLayout(self.header_layout)

        self.lists_layout = QHBoxLayout()
        self.lists_layout.setSpacing(16)
        self.lists_layout.setObjectName(u"lists_layout")
        self.bins_card = QFrame(FrequencyBand)
        self.bins_card.setObjectName(u"bins_card")
        self.bins_card.setFrameShape(QFrame.Shape.StyledPanel)
        self.bins_card.setFrameShadow(QFrame.Shadow.Raised)
        self.bins_card_layout = QVBoxLayout(self.bins_card)
        self.bins_card_layout.setSpacing(10)
        self.bins_card_layout.setObjectName(u"bins_card_layout")
        self.bins_card_layout.setContentsMargins(10, 10, 10, 10)
        self.label_5 = QLabel(self.bins_card)
        self.label_5.setObjectName(u"label_5")
        font1 = QFont()
        font1.setBold(True)
        self.label_5.setFont(font1)

        self.bins_card_layout.addWidget(self.label_5)

        self.tiny_band_tableView = QTableView(self.bins_card)
        self.tiny_band_tableView.setObjectName(u"tiny_band_tableView")
        self.tiny_band_tableView.setMinimumSize(QSize(0, 240))
        self.tiny_band_tableView.setMaximumSize(QSize(350, 16777215))
        font2 = QFont()
        font2.setBold(False)
        font2.setItalic(False)
        self.tiny_band_tableView.setFont(font2)
        self.tiny_band_tableView.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)

        self.bins_card_layout.addWidget(self.tiny_band_tableView)


        self.lists_layout.addWidget(self.bins_card)

        self.bands_card = QFrame(FrequencyBand)
        self.bands_card.setObjectName(u"bands_card")
        self.bands_card.setFrameShape(QFrame.Shape.StyledPanel)
        self.bands_card.setFrameShadow(QFrame.Shadow.Raised)
        self.bands_card_layout = QVBoxLayout(self.bands_card)
        self.bands_card_layout.setSpacing(10)
        self.bands_card_layout.setObjectName(u"bands_card_layout")
        self.bands_card_layout.setContentsMargins(10, 10, 10, 10)
        self.label_6 = QLabel(self.bands_card)
        self.label_6.setObjectName(u"label_6")
        self.label_6.setFont(font1)

        self.bands_card_layout.addWidget(self.label_6)

        self.bands_help_label = QLabel(self.bands_card)
        self.bands_help_label.setObjectName(u"bands_help_label")
        font3 = QFont()
        font3.setPointSize(10)
        self.bands_help_label.setFont(font3)
        self.bands_help_label.setWordWrap(True)
        self.bands_help_label.setProperty(u"variant", u"help")

        self.bands_card_layout.addWidget(self.bands_help_label)

        self.new_band_tableView = QTableView(self.bands_card)
        self.new_band_tableView.setObjectName(u"new_band_tableView")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.new_band_tableView.sizePolicy().hasHeightForWidth())
        self.new_band_tableView.setSizePolicy(sizePolicy)
        self.new_band_tableView.setMinimumSize(QSize(0, 240))
        self.new_band_tableView.setMaximumSize(QSize(16777215, 16777215))
        self.new_band_tableView.setFont(font2)
        self.new_band_tableView.setFocusPolicy(Qt.FocusPolicy.ClickFocus)
        self.new_band_tableView.setEditTriggers(QAbstractItemView.EditTrigger.AllEditTriggers)
        self.new_band_tableView.setAlternatingRowColors(False)
        self.new_band_tableView.setSelectionMode(QAbstractItemView.SelectionMode.ExtendedSelection)
        self.new_band_tableView.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.new_band_tableView.setTextElideMode(Qt.TextElideMode.ElideLeft)

        self.bands_card_layout.addWidget(self.new_band_tableView)

        self.bands_buttons_layout = QHBoxLayout()
        self.bands_buttons_layout.setSpacing(8)
        self.bands_buttons_layout.setObjectName(u"bands_buttons_layout")
        self.add_pushButton = QPushButton(self.bands_card)
        self.add_pushButton.setObjectName(u"add_pushButton")
        self.add_pushButton.setFont(font2)

        self.bands_buttons_layout.addWidget(self.add_pushButton)

        self.rem_pushButton = QPushButton(self.bands_card)
        self.rem_pushButton.setObjectName(u"rem_pushButton")
        self.rem_pushButton.setFont(font2)

        self.bands_buttons_layout.addWidget(self.rem_pushButton)

        self.bands_buttons_spacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.bands_buttons_layout.addItem(self.bands_buttons_spacer)

        self.load_pushButton = QPushButton(self.bands_card)
        self.load_pushButton.setObjectName(u"load_pushButton")
        self.load_pushButton.setFont(font2)

        self.bands_buttons_layout.addWidget(self.load_pushButton)

        self.save_pushButton = QPushButton(self.bands_card)
        self.save_pushButton.setObjectName(u"save_pushButton")
        self.save_pushButton.setFont(font2)

        self.bands_buttons_layout.addWidget(self.save_pushButton)

        self.bands_buttons_layout.setStretch(2, 1)

        self.bands_card_layout.addLayout(self.bands_buttons_layout)


        self.lists_layout.addWidget(self.bands_card)

        self.lists_layout.setStretch(0, 1)
        self.lists_layout.setStretch(1, 2)

        self.verticalLayout.addLayout(self.lists_layout)

        self.absolute_power_warning = QFrame(FrequencyBand)
        self.absolute_power_warning.setObjectName(u"absolute_power_warning")
        self.absolute_power_warning.setFrameShape(QFrame.Shape.NoFrame)
        self.absolute_power_warning.setProperty(u"variant", u"warning")
        self.absolute_power_warning_layout = QHBoxLayout(self.absolute_power_warning)
        self.absolute_power_warning_layout.setObjectName(u"absolute_power_warning_layout")
        self.absolute_power_warning_layout.setContentsMargins(14, 10, 14, 10)
        self.absolute_power_warning_label = QLabel(self.absolute_power_warning)
        self.absolute_power_warning_label.setObjectName(u"absolute_power_warning_label")
        self.absolute_power_warning_label.setTextFormat(Qt.TextFormat.RichText)
        self.absolute_power_warning_label.setWordWrap(True)

        self.absolute_power_warning_layout.addWidget(self.absolute_power_warning_label)


        self.verticalLayout.addWidget(self.absolute_power_warning)

        self.about_bands_layout = QVBoxLayout()
        self.about_bands_layout.setSpacing(6)
        self.about_bands_layout.setObjectName(u"about_bands_layout")
        self.about_bands_label = QLabel(FrequencyBand)
        self.about_bands_label.setObjectName(u"about_bands_label")
        self.about_bands_label.setTextFormat(Qt.TextFormat.RichText)
        self.about_bands_label.setWordWrap(True)
        self.about_bands_label.setProperty(u"variant", u"help")

        self.about_bands_layout.addWidget(self.about_bands_label)


        self.verticalLayout.addLayout(self.about_bands_layout)


        self.retranslateUi(FrequencyBand)
        self.add_pushButton.clicked.connect(FrequencyBand.add_row_freq_band_slot)
        self.rem_pushButton.clicked.connect(FrequencyBand.rem_row_freq_band_slot)
        self.load_pushButton.clicked.connect(FrequencyBand.load_freq_band_slot)
        self.save_pushButton.clicked.connect(FrequencyBand.save_freq_band_slot)

        QMetaObject.connectSlotsByName(FrequencyBand)
    # setupUi

    def retranslateUi(self, FrequencyBand):
        FrequencyBand.setWindowTitle("")
        self.title_label.setText(QCoreApplication.translate("FrequencyBand", u"Frequency Band", None))
        self.subtitle_label.setText(QCoreApplication.translate("FrequencyBand", u"Define the frequency bands to compute from the frequency bins of the reports.", None))
#if QT_CONFIG(tooltip)
        self.label_5.setToolTip(QCoreApplication.translate("FrequencyBand", u"A frequency band includes its low bin and excludes its high bin, so the power of a frequency bin is never averaged twice.", None))
#endif // QT_CONFIG(tooltip)
        self.label_5.setText(QCoreApplication.translate("FrequencyBand", u"Frequency bins available [low, high[", None))
        self.label_6.setText(QCoreApplication.translate("FrequencyBand", u"Frequency bands to compute", None))
        self.bands_help_label.setText(QCoreApplication.translate("FrequencyBand", u"Fill only the numerator for absolute power, or the numerator and the denominator for relative power. ", None))
        self.add_pushButton.setText(QCoreApplication.translate("FrequencyBand", u"Add", None))
        self.rem_pushButton.setText(QCoreApplication.translate("FrequencyBand", u"Remove", None))
        self.load_pushButton.setText(QCoreApplication.translate("FrequencyBand", u"&Load", None))
        self.save_pushButton.setText(QCoreApplication.translate("FrequencyBand", u"&Save", None))
        self.absolute_power_warning_label.setText(QCoreApplication.translate("FrequencyBand", u"<b>Absolute power correction</b><br/>Absolute band power sums the powers of its frequency bins and applies a 2/3 factor to obtain integrated band power. This factor is appropriate for the Hann window and RMS normalization used by <i>Analyze EEG Spectral Power</i>; other window or normalization settings may make it inaccurate. Relative power and the clean report are unchanged.", None))
        self.about_bands_label.setText(QCoreApplication.translate(
            "FrequencyBand",
            u"<html><head/><body><p><span style=\" font-weight:700;\">Frequency bands</span></p>"
            "<p>Add a band with &quot;Add&quot;, or load a saved band file with &quot;Load&quot;. Loaded bands can be edited."
            "<br/>Double-click a cell to edit it. First add reports in step 1, &quot;Input Files&quot;, to load the available frequency bins."
            "<br/>Select a band and choose &quot;Remove&quot; to delete it. Choose &quot;Save&quot; to save the edited bands to a .tsv file, which you can load later.</p>"
            "<p><span style=\" font-weight:700;\">Absolute and relative power</span></p>"
            "<p>For absolute power, enter only the numerator limits, &quot;num-start(Hz)&quot; and &quot;num-end(Hz)&quot;. Leave &quot;den-start(Hz)&quot; and &quot;den-end(Hz)&quot; as nan (not a number)."
            "<br/>For relative power, enter both numerator and denominator limits. The result is the numerator band power divided by the denominator band power, expressed as a percentage."
            "<br/>For example, 1 to 4 Hz over 0.5 to 32 Hz reports the power in the 1 to 4 Hz band as a percentage of the power in the 0.5 to 32 Hz band.</p>"
            "<p><span style=\" font-weight:700;\">Frequency bins</span></p>"
            "<p>A band includes its low-frequency bin and excludes its high-frequency bin, [low, high[. This prevents a bin from being counted in two adjacent bands."
            "<br/>Use frequency-bin boundaries as band limits. If a report is missing any bin in a band, the result for that channel is left empty.</p></body></html>",
            None))
    # retranslateUi

