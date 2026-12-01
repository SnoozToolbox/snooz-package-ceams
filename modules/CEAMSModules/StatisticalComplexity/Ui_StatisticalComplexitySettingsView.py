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
from PySide6.QtWidgets import (QApplication, QHBoxLayout, QLabel, QLineEdit,
    QSizePolicy, QSpacerItem, QVBoxLayout, QWidget)
import themes_rc

class Ui_StatisticalComplexitySettingsView(object):
    def setupUi(self, StatisticalComplexitySettingsView):
        if not StatisticalComplexitySettingsView.objectName():
            StatisticalComplexitySettingsView.setObjectName(u"StatisticalComplexitySettingsView")
        StatisticalComplexitySettingsView.resize(711, 333)
        self.verticalLayout = QVBoxLayout(StatisticalComplexitySettingsView)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.recording_path_horizontalLayout = QHBoxLayout()
        self.recording_path_horizontalLayout.setObjectName(u"recording_path_horizontalLayout")
        self.recording_path_label = QLabel(StatisticalComplexitySettingsView)
        self.recording_path_label.setObjectName(u"recording_path_label")

        self.recording_path_horizontalLayout.addWidget(self.recording_path_label)

        self.recording_path_lineedit = QLineEdit(StatisticalComplexitySettingsView)
        self.recording_path_lineedit.setObjectName(u"recording_path_lineedit")

        self.recording_path_horizontalLayout.addWidget(self.recording_path_lineedit)


        self.verticalLayout.addLayout(self.recording_path_horizontalLayout)

        self.subject_info_horizontalLayout = QHBoxLayout()
        self.subject_info_horizontalLayout.setObjectName(u"subject_info_horizontalLayout")
        self.subject_info_label = QLabel(StatisticalComplexitySettingsView)
        self.subject_info_label.setObjectName(u"subject_info_label")

        self.subject_info_horizontalLayout.addWidget(self.subject_info_label)

        self.subject_info_lineedit = QLineEdit(StatisticalComplexitySettingsView)
        self.subject_info_lineedit.setObjectName(u"subject_info_lineedit")

        self.subject_info_horizontalLayout.addWidget(self.subject_info_lineedit)


        self.verticalLayout.addLayout(self.subject_info_horizontalLayout)

        self.epochs_horizontalLayout = QHBoxLayout()
        self.epochs_horizontalLayout.setObjectName(u"epochs_horizontalLayout")
        self.epochs_label = QLabel(StatisticalComplexitySettingsView)
        self.epochs_label.setObjectName(u"epochs_label")

        self.epochs_horizontalLayout.addWidget(self.epochs_label)

        self.epochs_lineedit = QLineEdit(StatisticalComplexitySettingsView)
        self.epochs_lineedit.setObjectName(u"epochs_lineedit")

        self.epochs_horizontalLayout.addWidget(self.epochs_lineedit)


        self.verticalLayout.addLayout(self.epochs_horizontalLayout)

        self.events_horizontalLayout = QHBoxLayout()
        self.events_horizontalLayout.setObjectName(u"events_horizontalLayout")
        self.events_label = QLabel(StatisticalComplexitySettingsView)
        self.events_label.setObjectName(u"events_label")

        self.events_horizontalLayout.addWidget(self.events_label)

        self.events_lineedit = QLineEdit(StatisticalComplexitySettingsView)
        self.events_lineedit.setObjectName(u"events_lineedit")

        self.events_horizontalLayout.addWidget(self.events_lineedit)


        self.verticalLayout.addLayout(self.events_horizontalLayout)

        self.embedding_dimension_horizontalLayout = QHBoxLayout()
        self.embedding_dimension_horizontalLayout.setObjectName(u"embedding_dimension_horizontalLayout")
        self.embedding_dimension_label = QLabel(StatisticalComplexitySettingsView)
        self.embedding_dimension_label.setObjectName(u"embedding_dimension_label")

        self.embedding_dimension_horizontalLayout.addWidget(self.embedding_dimension_label)

        self.embedding_dimension_lineedit = QLineEdit(StatisticalComplexitySettingsView)
        self.embedding_dimension_lineedit.setObjectName(u"embedding_dimension_lineedit")

        self.embedding_dimension_horizontalLayout.addWidget(self.embedding_dimension_lineedit)


        self.verticalLayout.addLayout(self.embedding_dimension_horizontalLayout)

        self.embedding_delay_horizontalLayout = QHBoxLayout()
        self.embedding_delay_horizontalLayout.setObjectName(u"embedding_delay_horizontalLayout")
        self.embedding_delay_label = QLabel(StatisticalComplexitySettingsView)
        self.embedding_delay_label.setObjectName(u"embedding_delay_label")

        self.embedding_delay_horizontalLayout.addWidget(self.embedding_delay_label)

        self.embedding_delay_lineedit = QLineEdit(StatisticalComplexitySettingsView)
        self.embedding_delay_lineedit.setObjectName(u"embedding_delay_lineedit")

        self.embedding_delay_horizontalLayout.addWidget(self.embedding_delay_lineedit)


        self.verticalLayout.addLayout(self.embedding_delay_horizontalLayout)

        self.cohort_filename_horizontalLayout = QHBoxLayout()
        self.cohort_filename_horizontalLayout.setObjectName(u"cohort_filename_horizontalLayout")
        self.cohort_filename_label = QLabel(StatisticalComplexitySettingsView)
        self.cohort_filename_label.setObjectName(u"cohort_filename_label")

        self.cohort_filename_horizontalLayout.addWidget(self.cohort_filename_label)

        self.cohort_filename_lineedit = QLineEdit(StatisticalComplexitySettingsView)
        self.cohort_filename_lineedit.setObjectName(u"cohort_filename_lineedit")

        self.cohort_filename_horizontalLayout.addWidget(self.cohort_filename_lineedit)


        self.verticalLayout.addLayout(self.cohort_filename_horizontalLayout)

        self.export_details_horizontalLayout = QHBoxLayout()
        self.export_details_horizontalLayout.setObjectName(u"export_details_horizontalLayout")
        self.export_details_label = QLabel(StatisticalComplexitySettingsView)
        self.export_details_label.setObjectName(u"export_details_label")

        self.export_details_horizontalLayout.addWidget(self.export_details_label)

        self.export_details_lineedit = QLineEdit(StatisticalComplexitySettingsView)
        self.export_details_lineedit.setObjectName(u"export_details_lineedit")

        self.export_details_horizontalLayout.addWidget(self.export_details_lineedit)


        self.verticalLayout.addLayout(self.export_details_horizontalLayout)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer)


        self.retranslateUi(StatisticalComplexitySettingsView)

        QMetaObject.connectSlotsByName(StatisticalComplexitySettingsView)
    # setupUi

    def retranslateUi(self, StatisticalComplexitySettingsView):
        StatisticalComplexitySettingsView.setWindowTitle(QCoreApplication.translate("StatisticalComplexitySettingsView", u"Form", None))
        self.recording_path_label.setText(QCoreApplication.translate("StatisticalComplexitySettingsView", u"recording_path", None))
        self.subject_info_label.setText(QCoreApplication.translate("StatisticalComplexitySettingsView", u"subject_info", None))
        self.epochs_label.setText(QCoreApplication.translate("StatisticalComplexitySettingsView", u"epochs", None))
        self.events_label.setText(QCoreApplication.translate("StatisticalComplexitySettingsView", u"events", None))
        self.embedding_dimension_label.setText(QCoreApplication.translate("StatisticalComplexitySettingsView", u"embedding_dimension", None))
        self.embedding_delay_label.setText(QCoreApplication.translate("StatisticalComplexitySettingsView", u"embedding_delay", None))
        self.cohort_filename_label.setText(QCoreApplication.translate("StatisticalComplexitySettingsView", u"cohort_filename", None))
        self.export_details_label.setText(QCoreApplication.translate("StatisticalComplexitySettingsView", u"export_details", None))
    # retranslateUi

