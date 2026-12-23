# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'Ui_ComplexitySettings.ui'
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
from PySide6.QtWidgets import (QApplication, QButtonGroup, QCheckBox, QDoubleSpinBox,
    QFrame, QGridLayout, QHBoxLayout, QLabel,
    QLineEdit, QPushButton, QRadioButton, QSizePolicy,
    QSpacerItem, QSpinBox, QVBoxLayout, QWidget)
import themes_rc

class Ui_ComplexitySettings(object):
    def setupUi(self, ComplexitySettings):
        if not ComplexitySettings.objectName():
            ComplexitySettings.setObjectName(u"ComplexitySettings")
        ComplexitySettings.resize(900, 1000)
        self.verticalLayout = QVBoxLayout(ComplexitySettings)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(19, 12, 19, 12)
        self.content_row = QHBoxLayout()
        self.content_row.setObjectName(u"content_row")
        self.content_widget = QWidget(ComplexitySettings)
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

        self.measure_card = QFrame(self.content_widget)
        self.measure_card.setObjectName(u"measure_card")
        self.measure_card.setFrameShape(QFrame.Shape.StyledPanel)
        self.measure_card.setFrameShadow(QFrame.Shadow.Raised)
        self.measure_card_layout = QVBoxLayout(self.measure_card)
        self.measure_card_layout.setSpacing(10)
        self.measure_card_layout.setObjectName(u"measure_card_layout")
        self.measure_card_layout.setContentsMargins(10, 10, 10, 10)
        self.measure_title_label = QLabel(self.measure_card)
        self.measure_title_label.setObjectName(u"measure_title_label")
        font1 = QFont()
        font1.setBold(True)
        self.measure_title_label.setFont(font1)

        self.measure_card_layout.addWidget(self.measure_title_label)

        self.measure_help_label = QLabel(self.measure_card)
        self.measure_help_label.setObjectName(u"measure_help_label")
        self.measure_help_label.setWordWrap(True)
        self.measure_help_label.setProperty(u"variant", u"help")

        self.measure_card_layout.addWidget(self.measure_help_label)

        self.measure_layout = QVBoxLayout()
        self.measure_layout.setSpacing(10)
        self.measure_layout.setObjectName(u"measure_layout")
        self.lzc_layout = QVBoxLayout()
        self.lzc_layout.setSpacing(2)
        self.lzc_layout.setObjectName(u"lzc_layout")
        self.lzc_radioButton = QRadioButton(self.measure_card)
        self.measure_buttonGroup = QButtonGroup(ComplexitySettings)
        self.measure_buttonGroup.setObjectName(u"measure_buttonGroup")
        self.measure_buttonGroup.addButton(self.lzc_radioButton)
        self.lzc_radioButton.setObjectName(u"lzc_radioButton")
        self.lzc_radioButton.setChecked(True)

        self.lzc_layout.addWidget(self.lzc_radioButton)

        self.lzc_help_label = QLabel(self.measure_card)
        self.lzc_help_label.setObjectName(u"lzc_help_label")
        font2 = QFont()
        font2.setPointSize(10)
        self.lzc_help_label.setFont(font2)
        self.lzc_help_label.setWordWrap(True)
        self.lzc_help_label.setIndent(26)
        self.lzc_help_label.setProperty(u"variant", u"help")

        self.lzc_layout.addWidget(self.lzc_help_label)


        self.measure_layout.addLayout(self.lzc_layout)

        self.lzc_modes_layout = QVBoxLayout()
        self.lzc_modes_layout.setSpacing(6)
        self.lzc_modes_layout.setObjectName(u"lzc_modes_layout")
        self.lzc_modes_layout.setContentsMargins(26, 0, 0, 0)
        self.univariate_layout = QVBoxLayout()
        self.univariate_layout.setSpacing(2)
        self.univariate_layout.setObjectName(u"univariate_layout")
        self.univariate_radioButton = QRadioButton(self.measure_card)
        self.buttonGroup = QButtonGroup(ComplexitySettings)
        self.buttonGroup.setObjectName(u"buttonGroup")
        self.buttonGroup.addButton(self.univariate_radioButton)
        self.univariate_radioButton.setObjectName(u"univariate_radioButton")
        self.univariate_radioButton.setChecked(True)

        self.univariate_layout.addWidget(self.univariate_radioButton)

        self.univariate_help_label = QLabel(self.measure_card)
        self.univariate_help_label.setObjectName(u"univariate_help_label")
        self.univariate_help_label.setFont(font2)
        self.univariate_help_label.setWordWrap(True)
        self.univariate_help_label.setIndent(26)
        self.univariate_help_label.setProperty(u"variant", u"help")

        self.univariate_layout.addWidget(self.univariate_help_label)


        self.lzc_modes_layout.addLayout(self.univariate_layout)

        self.joint_layout = QVBoxLayout()
        self.joint_layout.setSpacing(2)
        self.joint_layout.setObjectName(u"joint_layout")
        self.joint_radioButton = QRadioButton(self.measure_card)
        self.buttonGroup.addButton(self.joint_radioButton)
        self.joint_radioButton.setObjectName(u"joint_radioButton")

        self.joint_layout.addWidget(self.joint_radioButton)

        self.joint_help_label = QLabel(self.measure_card)
        self.joint_help_label.setObjectName(u"joint_help_label")
        self.joint_help_label.setFont(font2)
        self.joint_help_label.setWordWrap(True)
        self.joint_help_label.setIndent(26)
        self.joint_help_label.setProperty(u"variant", u"help")

        self.joint_layout.addWidget(self.joint_help_label)


        self.lzc_modes_layout.addLayout(self.joint_layout)

        self.concat_layout = QVBoxLayout()
        self.concat_layout.setSpacing(2)
        self.concat_layout.setObjectName(u"concat_layout")
        self.concat_radioButton = QRadioButton(self.measure_card)
        self.buttonGroup.addButton(self.concat_radioButton)
        self.concat_radioButton.setObjectName(u"concat_radioButton")

        self.concat_layout.addWidget(self.concat_radioButton)

        self.concat_help_label = QLabel(self.measure_card)
        self.concat_help_label.setObjectName(u"concat_help_label")
        self.concat_help_label.setFont(font2)
        self.concat_help_label.setWordWrap(True)
        self.concat_help_label.setIndent(26)
        self.concat_help_label.setProperty(u"variant", u"help")

        self.concat_layout.addWidget(self.concat_help_label)


        self.lzc_modes_layout.addLayout(self.concat_layout)


        self.measure_layout.addLayout(self.lzc_modes_layout)

        self.measure_line = QFrame(self.measure_card)
        self.measure_line.setObjectName(u"measure_line")
        self.measure_line.setFrameShape(QFrame.Shape.HLine)
        self.measure_line.setFrameShadow(QFrame.Shadow.Plain)

        self.measure_layout.addWidget(self.measure_line)

        self.sc_layout = QVBoxLayout()
        self.sc_layout.setSpacing(2)
        self.sc_layout.setObjectName(u"sc_layout")
        self.sc_radioButton = QRadioButton(self.measure_card)
        self.measure_buttonGroup.addButton(self.sc_radioButton)
        self.sc_radioButton.setObjectName(u"sc_radioButton")

        self.sc_layout.addWidget(self.sc_radioButton)

        self.sc_help_label = QLabel(self.measure_card)
        self.sc_help_label.setObjectName(u"sc_help_label")
        self.sc_help_label.setFont(font2)
        self.sc_help_label.setWordWrap(True)
        self.sc_help_label.setIndent(26)
        self.sc_help_label.setProperty(u"variant", u"help")

        self.sc_layout.addWidget(self.sc_help_label)


        self.measure_layout.addLayout(self.sc_layout)

        self.embedding_grid = QGridLayout()
        self.embedding_grid.setObjectName(u"embedding_grid")
        self.embedding_grid.setHorizontalSpacing(12)
        self.embedding_grid.setVerticalSpacing(10)
        self.embedding_grid.setContentsMargins(26, 0, 0, 0)
        self.embedding_dimension_label = QLabel(self.measure_card)
        self.embedding_dimension_label.setObjectName(u"embedding_dimension_label")

        self.embedding_grid.addWidget(self.embedding_dimension_label, 0, 0, 1, 1)

        self.embedding_dimension_spinBox = QSpinBox(self.measure_card)
        self.embedding_dimension_spinBox.setObjectName(u"embedding_dimension_spinBox")
        self.embedding_dimension_spinBox.setMaximumSize(QSize(110, 16777215))
        self.embedding_dimension_spinBox.setMinimum(3)
        self.embedding_dimension_spinBox.setMaximum(7)
        self.embedding_dimension_spinBox.setValue(5)

        self.embedding_grid.addWidget(self.embedding_dimension_spinBox, 0, 1, 1, 1)

        self.embedding_dimension_unit_label = QLabel(self.measure_card)
        self.embedding_dimension_unit_label.setObjectName(u"embedding_dimension_unit_label")
        self.embedding_dimension_unit_label.setProperty(u"variant", u"help")

        self.embedding_grid.addWidget(self.embedding_dimension_unit_label, 0, 2, 1, 1)

        self.embedding_delay_label = QLabel(self.measure_card)
        self.embedding_delay_label.setObjectName(u"embedding_delay_label")

        self.embedding_grid.addWidget(self.embedding_delay_label, 1, 0, 1, 1)

        self.embedding_delay_spinBox = QSpinBox(self.measure_card)
        self.embedding_delay_spinBox.setObjectName(u"embedding_delay_spinBox")
        self.embedding_delay_spinBox.setMaximumSize(QSize(110, 16777215))
        self.embedding_delay_spinBox.setMinimum(1)
        self.embedding_delay_spinBox.setMaximum(100)
        self.embedding_delay_spinBox.setValue(1)

        self.embedding_grid.addWidget(self.embedding_delay_spinBox, 1, 1, 1, 1)

        self.embedding_delay_unit_label = QLabel(self.measure_card)
        self.embedding_delay_unit_label.setObjectName(u"embedding_delay_unit_label")
        self.embedding_delay_unit_label.setProperty(u"variant", u"help")

        self.embedding_grid.addWidget(self.embedding_delay_unit_label, 1, 2, 1, 1)

        self.embedding_grid_spacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.embedding_grid.addItem(self.embedding_grid_spacer, 0, 3, 1, 1)


        self.measure_layout.addLayout(self.embedding_grid)


        self.measure_card_layout.addLayout(self.measure_layout)


        self.content_layout.addWidget(self.measure_card)

        self.epochs_row = QHBoxLayout()
        self.epochs_row.setSpacing(16)
        self.epochs_row.setObjectName(u"epochs_row")
        self.epochs_card = QFrame(self.content_widget)
        self.epochs_card.setObjectName(u"epochs_card")
        self.epochs_card.setFrameShape(QFrame.Shape.StyledPanel)
        self.epochs_card.setFrameShadow(QFrame.Shadow.Raised)
        self.epochs_card_layout = QVBoxLayout(self.epochs_card)
        self.epochs_card_layout.setSpacing(10)
        self.epochs_card_layout.setObjectName(u"epochs_card_layout")
        self.epochs_card_layout.setContentsMargins(10, 10, 10, 10)
        self.epochs_title_label = QLabel(self.epochs_card)
        self.epochs_title_label.setObjectName(u"epochs_title_label")
        self.epochs_title_label.setFont(font1)

        self.epochs_card_layout.addWidget(self.epochs_title_label)

        self.epochs_grid = QGridLayout()
        self.epochs_grid.setObjectName(u"epochs_grid")
        self.epochs_grid.setHorizontalSpacing(12)
        self.epochs_grid.setVerticalSpacing(10)
        self.epoch_length_label = QLabel(self.epochs_card)
        self.epoch_length_label.setObjectName(u"epoch_length_label")

        self.epochs_grid.addWidget(self.epoch_length_label, 0, 0, 1, 1)

        self.epoch_length_doubleSpinBox = QDoubleSpinBox(self.epochs_card)
        self.epoch_length_doubleSpinBox.setObjectName(u"epoch_length_doubleSpinBox")
        self.epoch_length_doubleSpinBox.setMaximumSize(QSize(110, 16777215))
        self.epoch_length_doubleSpinBox.setMinimum(1.000000000000000)
        self.epoch_length_doubleSpinBox.setMaximum(30.000000000000000)
        self.epoch_length_doubleSpinBox.setSingleStep(0.500000000000000)
        self.epoch_length_doubleSpinBox.setValue(10.000000000000000)

        self.epochs_grid.addWidget(self.epoch_length_doubleSpinBox, 0, 1, 1, 1)

        self.epoch_length_unit_label = QLabel(self.epochs_card)
        self.epoch_length_unit_label.setObjectName(u"epoch_length_unit_label")
        self.epoch_length_unit_label.setProperty(u"variant", u"help")

        self.epochs_grid.addWidget(self.epoch_length_unit_label, 0, 2, 1, 1)

        self.epoch_overlap_label = QLabel(self.epochs_card)
        self.epoch_overlap_label.setObjectName(u"epoch_overlap_label")

        self.epochs_grid.addWidget(self.epoch_overlap_label, 1, 0, 1, 1)

        self.overlap_length_doubleSpinBox = QDoubleSpinBox(self.epochs_card)
        self.overlap_length_doubleSpinBox.setObjectName(u"overlap_length_doubleSpinBox")
        self.overlap_length_doubleSpinBox.setMaximumSize(QSize(110, 16777215))
        self.overlap_length_doubleSpinBox.setMinimum(0.000000000000000)
        self.overlap_length_doubleSpinBox.setMaximum(29.000000000000000)
        self.overlap_length_doubleSpinBox.setSingleStep(0.500000000000000)
        self.overlap_length_doubleSpinBox.setValue(0.000000000000000)

        self.epochs_grid.addWidget(self.overlap_length_doubleSpinBox, 1, 1, 1, 1)

        self.epoch_overlap_unit_label = QLabel(self.epochs_card)
        self.epoch_overlap_unit_label.setObjectName(u"epoch_overlap_unit_label")
        self.epoch_overlap_unit_label.setProperty(u"variant", u"help")

        self.epochs_grid.addWidget(self.epoch_overlap_unit_label, 1, 2, 1, 1)

        self.epochs_grid_spacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.epochs_grid.addItem(self.epochs_grid_spacer, 0, 3, 1, 1)


        self.epochs_card_layout.addLayout(self.epochs_grid)

        self.epochs_help_label = QLabel(self.epochs_card)
        self.epochs_help_label.setObjectName(u"epochs_help_label")
        self.epochs_help_label.setFont(font2)
        self.epochs_help_label.setWordWrap(True)
        self.epochs_help_label.setProperty(u"variant", u"help")

        self.epochs_card_layout.addWidget(self.epochs_help_label)


        self.epochs_row.addWidget(self.epochs_card)

        self.epochs_row_gap = QSpacerItem(16, 20, QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Minimum)

        self.epochs_row.addItem(self.epochs_row_gap)

        self.epochs_row_spacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.epochs_row.addItem(self.epochs_row_spacer)

        self.epochs_row.setStretch(0, 1)
        self.epochs_row.setStretch(2, 1)

        self.content_layout.addLayout(self.epochs_row)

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
        self.cohort_title_label.setFont(font1)

        self.cohort_card_layout.addWidget(self.cohort_title_label)

        self.cohort_help_label = QLabel(self.cohort_card)
        self.cohort_help_label.setObjectName(u"cohort_help_label")
        self.cohort_help_label.setWordWrap(True)
        self.cohort_help_label.setProperty(u"variant", u"help")

        self.cohort_card_layout.addWidget(self.cohort_help_label)

        self.cohort_file_layout = QHBoxLayout()
        self.cohort_file_layout.setSpacing(12)
        self.cohort_file_layout.setObjectName(u"cohort_file_layout")
        self.cohort_lineEdit = QLineEdit(self.cohort_card)
        self.cohort_lineEdit.setObjectName(u"cohort_lineEdit")
        self.cohort_lineEdit.setReadOnly(True)

        self.cohort_file_layout.addWidget(self.cohort_lineEdit)

        self.cohort_pushButton = QPushButton(self.cohort_card)
        self.cohort_pushButton.setObjectName(u"cohort_pushButton")

        self.cohort_file_layout.addWidget(self.cohort_pushButton)


        self.cohort_card_layout.addLayout(self.cohort_file_layout)

        self.cohort_append_help_label = QLabel(self.cohort_card)
        self.cohort_append_help_label.setObjectName(u"cohort_append_help_label")
        self.cohort_append_help_label.setFont(font2)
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
        self.export_details_help_label.setFont(font2)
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

        self.about_measures_layout = QVBoxLayout()
        self.about_measures_layout.setSpacing(6)
        self.about_measures_layout.setObjectName(u"about_measures_layout")
        self.about_measures_title_label = QLabel(self.content_widget)
        self.about_measures_title_label.setObjectName(u"about_measures_title_label")
        self.about_measures_title_label.setFont(font1)

        self.about_measures_layout.addWidget(self.about_measures_title_label)

        self.about_measures_label = QLabel(self.content_widget)
        self.about_measures_label.setObjectName(u"about_measures_label")
        self.about_measures_label.setTextFormat(Qt.TextFormat.RichText)
        self.about_measures_label.setWordWrap(True)
        self.about_measures_label.setProperty(u"variant", u"help")

        self.about_measures_layout.addWidget(self.about_measures_label)


        self.content_layout.addLayout(self.about_measures_layout)


        self.content_row.addWidget(self.content_widget)

        self.content_spacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.content_row.addItem(self.content_spacer)

        self.content_row.setStretch(0, 1)

        self.verticalLayout.addLayout(self.content_row)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer)


        self.retranslateUi(ComplexitySettings)

        QMetaObject.connectSlotsByName(ComplexitySettings)
    # setupUi

    def retranslateUi(self, ComplexitySettings):
        ComplexitySettings.setWindowTitle("")
        self.title_label.setText(QCoreApplication.translate("ComplexitySettings", u"Complexity Settings", None))
        self.subtitle_label.setText(QCoreApplication.translate("ComplexitySettings", u"Choose the complexity measure and its settings, the epochs and the cohort report.", None))
        self.measure_title_label.setText(QCoreApplication.translate("ComplexitySettings", u"Complexity measure", None))
        self.measure_help_label.setText(QCoreApplication.translate("ComplexitySettings", u"Choose the complexity measure to compute. To use both measures, run the tool once for each.", None))
        self.lzc_radioButton.setText(QCoreApplication.translate("ComplexitySettings", u"Lempel-Ziv complexity (LZC)", None))
        self.lzc_help_label.setText(QCoreApplication.translate("ComplexitySettings", u"Compressibility of the amplitude envelope of the signal, normalized by a surrogate signal of the same power spectrum.", None))
        self.univariate_radioButton.setText(QCoreApplication.translate("ComplexitySettings", u"Univariate", None))
        self.univariate_help_label.setText(QCoreApplication.translate("ComplexitySettings", u"One value per channel, and their median for each epoch. Recommended for high-density EEG.", None))
        self.joint_radioButton.setText(QCoreApplication.translate("ComplexitySettings", u"Joint", None))
        self.joint_help_label.setText(QCoreApplication.translate("ComplexitySettings", u"One value for all the channels together. With many channels (high-density EEG), the values get close to 1.", None))
        self.concat_radioButton.setText(QCoreApplication.translate("ComplexitySettings", u"Concatenated", None))
        self.concat_help_label.setText(QCoreApplication.translate("ComplexitySettings", u"One value for the channels concatenated into one sequence. Slow on high-density EEG.", None))
        self.sc_radioButton.setText(QCoreApplication.translate("ComplexitySettings", u"Statistical complexity", None))
        self.sc_help_label.setText(QCoreApplication.translate("ComplexitySettings", u"Permutation entropy and statistical complexity of the ordinal patterns of each channel.", None))
#if QT_CONFIG(tooltip)
        self.embedding_dimension_label.setToolTip(QCoreApplication.translate("ComplexitySettings", u"D, the number of samples of an ordinal pattern, from 3 to 7. There are D! possible patterns: 120 for D = 5.", None))
#endif // QT_CONFIG(tooltip)
        self.embedding_dimension_label.setText(QCoreApplication.translate("ComplexitySettings", u"Embedding dimension (D)", None))
        self.embedding_dimension_unit_label.setText(QCoreApplication.translate("ComplexitySettings", u"samples", None))
#if QT_CONFIG(tooltip)
        self.embedding_delay_label.setToolTip(QCoreApplication.translate("ComplexitySettings", u"\u03c4, the number of samples between two samples of an ordinal pattern. With 1, the samples of a pattern are consecutive.", None))
#endif // QT_CONFIG(tooltip)
        self.embedding_delay_label.setText(QCoreApplication.translate("ComplexitySettings", u"Embedding delay (\u03c4)", None))
        self.embedding_delay_unit_label.setText(QCoreApplication.translate("ComplexitySettings", u"sample (4 ms at 250 Hz)", None))
        self.epochs_title_label.setText(QCoreApplication.translate("ComplexitySettings", u"Epochs", None))
#if QT_CONFIG(tooltip)
        self.epoch_length_label.setToolTip(QCoreApplication.translate("ComplexitySettings", u"Length of the epochs on which the complexity is computed.", None))
#endif // QT_CONFIG(tooltip)
        self.epoch_length_label.setText(QCoreApplication.translate("ComplexitySettings", u"Epoch length", None))
        self.epoch_length_unit_label.setText(QCoreApplication.translate("ComplexitySettings", u"s", None))
#if QT_CONFIG(tooltip)
        self.epoch_overlap_label.setToolTip(QCoreApplication.translate("ComplexitySettings", u"Overlap between two consecutive epochs. It must be shorter than the epoch length.", None))
#endif // QT_CONFIG(tooltip)
        self.epoch_overlap_label.setText(QCoreApplication.translate("ComplexitySettings", u"Epoch overlap", None))
        self.epoch_overlap_unit_label.setText(QCoreApplication.translate("ComplexitySettings", u"s", None))
        self.epochs_help_label.setText(QCoreApplication.translate("ComplexitySettings", u"The epochs that contain an excluded event are rejected. Both measures.", None))
        self.cohort_title_label.setText(QCoreApplication.translate("ComplexitySettings", u"Cohort report", None))
        self.cohort_help_label.setText(QCoreApplication.translate("ComplexitySettings", u"One row per recording, and per channel in the univariate mode, with the Lempel-Ziv complexity.", None))
        self.cohort_lineEdit.setPlaceholderText(QCoreApplication.translate("ComplexitySettings", u"Choose the file of the cohort report", None))
        self.cohort_pushButton.setText(QCoreApplication.translate("ComplexitySettings", u"Choose", None))
        self.cohort_append_help_label.setText(QCoreApplication.translate("ComplexitySettings", u"The results are added (appended) at the end of the file, so the file is modified each time the tool is run. A cohort report holds the results of one measure only.", None))
        self.export_details_checkBox.setText(QCoreApplication.translate("ComplexitySettings", u"Save the detailed tables", None))
        self.export_details_help_label.setText(QCoreApplication.translate("ComplexitySettings", u"One file per recording with the values of each epoch, in the folder complexity_details next to the cohort report.", None))
        self.patterns_warning_label.setText(QCoreApplication.translate("ComplexitySettings", u"<b>Length of the epochs</b><br/>Each epoch must hold at least 5 \u00d7 D! ordinal patterns. With D = 5, it is 600 patterns, about 2.4 s at 250 Hz with \u03c4 = 1. With D = 6, it is 3600 patterns, about 14.4 s. Shorter epochs underestimate the permutation entropy and overestimate the statistical complexity.", None))
        self.about_measures_title_label.setText(QCoreApplication.translate("ComplexitySettings", u"About the measures", None))
        self.about_measures_label.setText(QCoreApplication.translate("ComplexitySettings", u"<b>Lempel-Ziv complexity</b><br/>The amplitude envelope of each channel is binarized at its mean. The number of distinct patterns of this binary sequence is divided by the one of a surrogate signal with the same power spectrum. A value close to 1 means no structure beyond the power spectrum.<br/><br/><b>Statistical complexity</b><br/>Each group of D samples, taken every \u03c4 samples, is replaced by the order of its values, its ordinal pattern. There are D! possible patterns. The permutation entropy (0 to 1) is high when all the patterns are equally frequent, as in a random signal. The statistical complexity is 0 for a completely regular and for a completely random signal, and it is the highest for structured signals. A channel that is flat during an epoch is excluded for that epoch.<br/><br/>The methods and their references are on the first page of the tool, \"EEG Complexity\".", None))
    # retranslateUi

