# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'Ui_StatisticalComplexitySettingsView.ui'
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
    QHBoxLayout, QLabel, QLineEdit, QPushButton,
    QSizePolicy, QSpacerItem, QSpinBox, QVBoxLayout,
    QWidget)
import themes_rc

class Ui_StatisticalComplexitySettingsView(object):
    def setupUi(self, StatisticalComplexitySettingsView):
        if not StatisticalComplexitySettingsView.objectName():
            StatisticalComplexitySettingsView.setObjectName(u"StatisticalComplexitySettingsView")
        StatisticalComplexitySettingsView.resize(700, 900)
        self.verticalLayout = QVBoxLayout(StatisticalComplexitySettingsView)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(19, 12, 19, 12)
        self.content_row = QHBoxLayout()
        self.content_row.setObjectName(u"content_row")
        self.content_row.setContentsMargins(0, 0, 0, 0)
        self.content_widget = QWidget(StatisticalComplexitySettingsView)
        self.content_widget.setObjectName(u"content_widget")
        self.content_widget.setMaximumSize(QSize(800, 16777215))
        self.content_layout = QVBoxLayout(self.content_widget)
        self.content_layout.setSpacing(16)
        self.content_layout.setObjectName(u"content_layout")
        self.content_layout.setContentsMargins(0, 0, 0, 0)
        self.patterns_card = QFrame(self.content_widget)
        self.patterns_card.setObjectName(u"patterns_card")
        self.patterns_card.setFrameShape(QFrame.Shape.StyledPanel)
        self.patterns_card.setFrameShadow(QFrame.Shadow.Raised)
        self.patterns_card_layout = QVBoxLayout(self.patterns_card)
        self.patterns_card_layout.setSpacing(10)
        self.patterns_card_layout.setObjectName(u"patterns_card_layout")
        self.patterns_card_layout.setContentsMargins(10, 10, 10, 10)
        self.patterns_title_label = QLabel(self.patterns_card)
        self.patterns_title_label.setObjectName(u"patterns_title_label")
        font = QFont()
        font.setBold(True)
        self.patterns_title_label.setFont(font)

        self.patterns_card_layout.addWidget(self.patterns_title_label)

        self.patterns_grid = QGridLayout()
        self.patterns_grid.setObjectName(u"patterns_grid")
        self.patterns_grid.setHorizontalSpacing(12)
        self.patterns_grid.setVerticalSpacing(10)
        self.embedding_dimension_label = QLabel(self.patterns_card)
        self.embedding_dimension_label.setObjectName(u"embedding_dimension_label")

        self.patterns_grid.addWidget(self.embedding_dimension_label, 0, 0, 1, 1)

        self.embedding_dimension_spinBox = QSpinBox(self.patterns_card)
        self.embedding_dimension_spinBox.setObjectName(u"embedding_dimension_spinBox")
        self.embedding_dimension_spinBox.setMaximumSize(QSize(80, 16777215))
        self.embedding_dimension_spinBox.setMinimum(3)
        self.embedding_dimension_spinBox.setMaximum(7)
        self.embedding_dimension_spinBox.setValue(5)

        self.patterns_grid.addWidget(self.embedding_dimension_spinBox, 0, 1, 1, 1)

        self.embedding_dimension_unit_label = QLabel(self.patterns_card)
        self.embedding_dimension_unit_label.setObjectName(u"embedding_dimension_unit_label")
        self.embedding_dimension_unit_label.setProperty(u"variant", u"help")

        self.patterns_grid.addWidget(self.embedding_dimension_unit_label, 0, 2, 1, 1)

        self.patterns_grid_spacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.patterns_grid.addItem(self.patterns_grid_spacer, 0, 3, 1, 1)

        self.embedding_delay_label = QLabel(self.patterns_card)
        self.embedding_delay_label.setObjectName(u"embedding_delay_label")

        self.patterns_grid.addWidget(self.embedding_delay_label, 1, 0, 1, 1)

        self.embedding_delay_spinBox = QSpinBox(self.patterns_card)
        self.embedding_delay_spinBox.setObjectName(u"embedding_delay_spinBox")
        self.embedding_delay_spinBox.setMaximumSize(QSize(80, 16777215))
        self.embedding_delay_spinBox.setMinimum(1)
        self.embedding_delay_spinBox.setMaximum(100)
        self.embedding_delay_spinBox.setValue(1)

        self.patterns_grid.addWidget(self.embedding_delay_spinBox, 1, 1, 1, 1)

        self.embedding_delay_unit_label = QLabel(self.patterns_card)
        self.embedding_delay_unit_label.setObjectName(u"embedding_delay_unit_label")
        self.embedding_delay_unit_label.setProperty(u"variant", u"help")

        self.patterns_grid.addWidget(self.embedding_delay_unit_label, 1, 2, 1, 1)


        self.patterns_card_layout.addLayout(self.patterns_grid)


        self.content_layout.addWidget(self.patterns_card)

        self.cohort_card = QFrame(self.content_widget)
        self.cohort_card.setObjectName(u"cohort_card")
        self.cohort_card.setFrameShape(QFrame.Shape.StyledPanel)
        self.cohort_card.setFrameShadow(QFrame.Shadow.Raised)
        self.cohort_card_layout = QVBoxLayout(self.cohort_card)
        self.cohort_card_layout.setSpacing(10)
        self.cohort_card_layout.setObjectName(u"cohort_card_layout")
        self.cohort_card_layout.setContentsMargins(10, 10, 10, 10)
        self.cohort_title_label = QLabel(self.cohort_card)
        self.cohort_title_label.setObjectName(u"cohort_title_label")
        self.cohort_title_label.setFont(font)

        self.cohort_card_layout.addWidget(self.cohort_title_label)

        self.cohort_help_label = QLabel(self.cohort_card)
        self.cohort_help_label.setObjectName(u"cohort_help_label")
        self.cohort_help_label.setWordWrap(True)
        self.cohort_help_label.setProperty(u"variant", u"help")

        self.cohort_card_layout.addWidget(self.cohort_help_label)

        self.cohort_file_layout = QHBoxLayout()
        self.cohort_file_layout.setSpacing(8)
        self.cohort_file_layout.setObjectName(u"cohort_file_layout")
        self.cohort_filename_lineedit = QLineEdit(self.cohort_card)
        self.cohort_filename_lineedit.setObjectName(u"cohort_filename_lineedit")

        self.cohort_file_layout.addWidget(self.cohort_filename_lineedit)

        self.cohort_pushButton = QPushButton(self.cohort_card)
        self.cohort_pushButton.setObjectName(u"cohort_pushButton")

        self.cohort_file_layout.addWidget(self.cohort_pushButton)


        self.cohort_card_layout.addLayout(self.cohort_file_layout)

        self.cohort_append_help_label = QLabel(self.cohort_card)
        self.cohort_append_help_label.setObjectName(u"cohort_append_help_label")
        font1 = QFont()
        font1.setPointSize(10)
        self.cohort_append_help_label.setFont(font1)
        self.cohort_append_help_label.setWordWrap(True)
        self.cohort_append_help_label.setProperty(u"variant", u"help")

        self.cohort_card_layout.addWidget(self.cohort_append_help_label)

        self.cohort_line = QFrame(self.cohort_card)
        self.cohort_line.setObjectName(u"cohort_line")
        self.cohort_line.setFrameShape(QFrame.Shape.HLine)
        self.cohort_line.setFrameShadow(QFrame.Shadow.Plain)

        self.cohort_card_layout.addWidget(self.cohort_line)

        self.export_details_layout = QVBoxLayout()
        self.export_details_layout.setSpacing(2)
        self.export_details_layout.setObjectName(u"export_details_layout")
        self.export_details_checkBox = QCheckBox(self.cohort_card)
        self.export_details_checkBox.setObjectName(u"export_details_checkBox")
        self.export_details_checkBox.setChecked(True)

        self.export_details_layout.addWidget(self.export_details_checkBox)

        self.export_details_help_label = QLabel(self.cohort_card)
        self.export_details_help_label.setObjectName(u"export_details_help_label")
        self.export_details_help_label.setFont(font1)
        self.export_details_help_label.setWordWrap(True)
        self.export_details_help_label.setIndent(26)
        self.export_details_help_label.setProperty(u"variant", u"help")

        self.export_details_layout.addWidget(self.export_details_help_label)


        self.cohort_card_layout.addLayout(self.export_details_layout)


        self.content_layout.addWidget(self.cohort_card)

        self.patterns_warning = QFrame(self.content_widget)
        self.patterns_warning.setObjectName(u"patterns_warning")
        self.patterns_warning.setFrameShape(QFrame.Shape.NoFrame)
        self.patterns_warning.setProperty(u"variant", u"warning")
        self.patterns_warning_layout = QHBoxLayout(self.patterns_warning)
        self.patterns_warning_layout.setObjectName(u"patterns_warning_layout")
        self.patterns_warning_layout.setContentsMargins(14, 10, 14, 10)
        self.patterns_warning_label = QLabel(self.patterns_warning)
        self.patterns_warning_label.setObjectName(u"patterns_warning_label")
        self.patterns_warning_label.setTextFormat(Qt.TextFormat.RichText)
        self.patterns_warning_label.setWordWrap(True)

        self.patterns_warning_layout.addWidget(self.patterns_warning_label)


        self.content_layout.addWidget(self.patterns_warning)


        self.content_row.addWidget(self.content_widget)

        self.content_spacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.content_row.addItem(self.content_spacer)

        self.content_row.setStretch(0, 1)

        self.verticalLayout.addLayout(self.content_row)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer)


        self.retranslateUi(StatisticalComplexitySettingsView)
        self.cohort_pushButton.clicked.connect(StatisticalComplexitySettingsView.on_choose_cohort_file)

        QMetaObject.connectSlotsByName(StatisticalComplexitySettingsView)
    # setupUi

    def retranslateUi(self, StatisticalComplexitySettingsView):
        StatisticalComplexitySettingsView.setWindowTitle("")
        self.patterns_title_label.setText(QCoreApplication.translate("StatisticalComplexitySettingsView", u"Ordinal patterns", None))
#if QT_CONFIG(tooltip)
        self.embedding_dimension_label.setToolTip(QCoreApplication.translate("StatisticalComplexitySettingsView", u"D, the number of samples of an ordinal pattern, from 3 to 7. There are D! possible patterns: 120 for D = 5.", None))
#endif // QT_CONFIG(tooltip)
        self.embedding_dimension_label.setText(QCoreApplication.translate("StatisticalComplexitySettingsView", u"Embedding dimension (D)", None))
        self.embedding_dimension_unit_label.setText(QCoreApplication.translate("StatisticalComplexitySettingsView", u"samples", None))
#if QT_CONFIG(tooltip)
        self.embedding_delay_label.setToolTip(QCoreApplication.translate("StatisticalComplexitySettingsView", u"\u03c4, the number of samples between two samples of an ordinal pattern. With 1, the samples of a pattern are consecutive, 4 ms apart at 250 Hz.", None))
#endif // QT_CONFIG(tooltip)
        self.embedding_delay_label.setText(QCoreApplication.translate("StatisticalComplexitySettingsView", u"Embedding delay (\u03c4)", None))
        self.embedding_delay_unit_label.setText(QCoreApplication.translate("StatisticalComplexitySettingsView", u"samples", None))
        self.cohort_title_label.setText(QCoreApplication.translate("StatisticalComplexitySettingsView", u"Cohort report", None))
        self.cohort_help_label.setText(QCoreApplication.translate("StatisticalComplexitySettingsView", u"Optional. One row per recording and per channel, with the permutation entropy and the statistical complexity.", None))
        self.cohort_filename_lineedit.setPlaceholderText(QCoreApplication.translate("StatisticalComplexitySettingsView", u"Select a .tsv file", None))
        self.cohort_pushButton.setText(QCoreApplication.translate("StatisticalComplexitySettingsView", u"Choose", None))
        self.cohort_append_help_label.setText(QCoreApplication.translate("StatisticalComplexitySettingsView", u"The results are appended at the end of the file at each run. A file describing the columns (_info) is created with it. One measure per cohort report.", None))
        self.export_details_checkBox.setText(QCoreApplication.translate("StatisticalComplexitySettingsView", u"Save the detailed tables", None))
        self.export_details_help_label.setText(QCoreApplication.translate("StatisticalComplexitySettingsView", u"One file per recording with the values of each epoch and channel, in the folder complexity_details next to the cohort report (without one, next to the recording).", None))
        self.patterns_warning_label.setText(QCoreApplication.translate("StatisticalComplexitySettingsView", u"<b>Length of the epochs and sampling rate</b><br/>Each epoch must hold at least 5 \u00d7 D! ordinal patterns, 2.4 s for D = 5 and 14.4 s for D = 6 with \u03c4 = 1 at 250 Hz. Shorter epochs underestimate the permutation entropy and overestimate the statistical complexity. D and \u03c4 count samples, so resample the recordings to the same rate to compare them.", None))
    # retranslateUi

