# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'Ui_ChannelExclusion.ui'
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
from PySide6.QtWidgets import (QApplication, QCheckBox, QDoubleSpinBox, QFrame,
    QGridLayout, QHBoxLayout, QLabel, QLineEdit,
    QSizePolicy, QSpacerItem, QVBoxLayout, QWidget)

class Ui_ChannelExclusion(object):
    def setupUi(self, ChannelExclusion):
        if not ChannelExclusion.objectName():
            ChannelExclusion.setObjectName(u"ChannelExclusion")
        self.exclusion_container = QVBoxLayout(ChannelExclusion)
        self.exclusion_container.setObjectName(u"exclusion_container")
        self.exclusion_container.setContentsMargins(0, 0, 0, 0)
        self.exclusion_card = QFrame(ChannelExclusion)
        self.exclusion_card.setObjectName(u"exclusion_card")
        self.exclusion_card.setFrameShape(QFrame.StyledPanel)
        self.exclusion_card.setFrameShadow(QFrame.Raised)
        self.exclusion_layout = QVBoxLayout(self.exclusion_card)
        self.exclusion_layout.setSpacing(10)
        self.exclusion_layout.setObjectName(u"exclusion_layout")
        self.exclusion_layout.setContentsMargins(10, 10, 10, 10)
        self.exclude_channels_checkBox = QCheckBox(self.exclusion_card)
        self.exclude_channels_checkBox.setObjectName(u"exclude_channels_checkBox")
        font = QFont()
        font.setBold(True)
        self.exclude_channels_checkBox.setFont(font)

        self.exclusion_layout.addWidget(self.exclude_channels_checkBox)

        self.exclusion_preview_label = QLabel(self.exclusion_card)
        self.exclusion_preview_label.setObjectName(u"exclusion_preview_label")
        self.exclusion_preview_label.setWordWrap(True)
        self.exclusion_preview_label.setProperty(u"variant", u"help")

        self.exclusion_layout.addWidget(self.exclusion_preview_label)

        self.exclusion_settings = QWidget(self.exclusion_card)
        self.exclusion_settings.setObjectName(u"exclusion_settings")
        self.exclusion_settings.setEnabled(False)
        self.exclusion_settings_layout = QVBoxLayout(self.exclusion_settings)
        self.exclusion_settings_layout.setSpacing(10)
        self.exclusion_settings_layout.setObjectName(u"exclusion_settings_layout")
        self.exclusion_settings_layout.setContentsMargins(0, 0, 0, 0)
        self.exclusion_rule_label = QLabel(self.exclusion_settings)
        self.exclusion_rule_label.setObjectName(u"exclusion_rule_label")
        self.exclusion_rule_label.setWordWrap(True)
        self.exclusion_rule_label.setProperty(u"variant", u"help")

        self.exclusion_settings_layout.addWidget(self.exclusion_rule_label)

        self.exclusion_fields = QGridLayout()
        self.exclusion_fields.setObjectName(u"exclusion_fields")
        self.exclusion_fields.setHorizontalSpacing(12)
        self.exclusion_fields.setVerticalSpacing(10)
        self.threshold_label = QLabel(self.exclusion_settings)
        self.threshold_label.setObjectName(u"threshold_label")

        self.exclusion_fields.addWidget(self.threshold_label, 0, 0, 1, 1)

        self.threshold_spinBox = QDoubleSpinBox(self.exclusion_settings)
        self.threshold_spinBox.setObjectName(u"threshold_spinBox")
        self.threshold_spinBox.setMaximumSize(QSize(100, 16777215))
        self.threshold_spinBox.setMaximum(100.000000000000000)
        self.threshold_spinBox.setValue(10.000000000000000)

        self.exclusion_fields.addWidget(self.threshold_spinBox, 0, 1, 1, 1)

        self.threshold_unit_label = QLabel(self.exclusion_settings)
        self.threshold_unit_label.setObjectName(u"threshold_unit_label")
        self.threshold_unit_label.setProperty(u"variant", u"help")

        self.exclusion_fields.addWidget(self.threshold_unit_label, 0, 2, 1, 1)

        self.threshold_spacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.exclusion_fields.addItem(self.threshold_spacer, 0, 3, 1, 1)


        self.exclusion_settings_layout.addLayout(self.exclusion_fields)

        self.stages_label = QLabel(self.exclusion_settings)
        self.stages_label.setObjectName(u"stages_label")
        self.stages_label.setFont(font)

        self.exclusion_settings_layout.addWidget(self.stages_label)

        self.stages_layout = QHBoxLayout()
        self.stages_layout.setObjectName(u"stages_layout")
        self.stage_w_checkBox = QCheckBox(self.exclusion_settings)
        self.stage_w_checkBox.setObjectName(u"stage_w_checkBox")

        self.stages_layout.addWidget(self.stage_w_checkBox)

        self.stage_n1_checkBox = QCheckBox(self.exclusion_settings)
        self.stage_n1_checkBox.setObjectName(u"stage_n1_checkBox")

        self.stages_layout.addWidget(self.stage_n1_checkBox)

        self.stage_n2_checkBox = QCheckBox(self.exclusion_settings)
        self.stage_n2_checkBox.setObjectName(u"stage_n2_checkBox")
        self.stage_n2_checkBox.setChecked(True)

        self.stages_layout.addWidget(self.stage_n2_checkBox)

        self.stage_n3_checkBox = QCheckBox(self.exclusion_settings)
        self.stage_n3_checkBox.setObjectName(u"stage_n3_checkBox")

        self.stages_layout.addWidget(self.stage_n3_checkBox)

        self.stage_n2n3_checkBox = QCheckBox(self.exclusion_settings)
        self.stage_n2n3_checkBox.setObjectName(u"stage_n2n3_checkBox")

        self.stages_layout.addWidget(self.stage_n2n3_checkBox)

        self.stage_nrem_checkBox = QCheckBox(self.exclusion_settings)
        self.stage_nrem_checkBox.setObjectName(u"stage_nrem_checkBox")

        self.stages_layout.addWidget(self.stage_nrem_checkBox)

        self.stage_r_checkBox = QCheckBox(self.exclusion_settings)
        self.stage_r_checkBox.setObjectName(u"stage_r_checkBox")

        self.stages_layout.addWidget(self.stage_r_checkBox)

        self.stage_unscored_checkBox = QCheckBox(self.exclusion_settings)
        self.stage_unscored_checkBox.setObjectName(u"stage_unscored_checkBox")

        self.stages_layout.addWidget(self.stage_unscored_checkBox)

        self.stages_spacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.stages_layout.addItem(self.stages_spacer)


        self.exclusion_settings_layout.addLayout(self.stages_layout)

        self.cycles_label = QLabel(self.exclusion_settings)
        self.cycles_label.setObjectName(u"cycles_label")
        self.cycles_label.setFont(font)

        self.exclusion_settings_layout.addWidget(self.cycles_label)

        self.cycles_lineEdit = QLineEdit(self.exclusion_settings)
        self.cycles_lineEdit.setObjectName(u"cycles_lineEdit")
        self.cycles_lineEdit.setMaximumSize(QSize(240, 16777215))

        self.exclusion_settings_layout.addWidget(self.cycles_lineEdit)

        self.cycles_help_label = QLabel(self.exclusion_settings)
        self.cycles_help_label.setObjectName(u"cycles_help_label")
        font1 = QFont()
        font1.setPointSize(10)
        self.cycles_help_label.setFont(font1)
        self.cycles_help_label.setWordWrap(True)
        self.cycles_help_label.setProperty(u"variant", u"help")

        self.exclusion_settings_layout.addWidget(self.cycles_help_label)


        self.exclusion_layout.addWidget(self.exclusion_settings)


        self.exclusion_container.addWidget(self.exclusion_card)

#if QT_CONFIG(shortcut)
        self.threshold_label.setBuddy(self.threshold_spinBox)
        self.cycles_label.setBuddy(self.cycles_lineEdit)
#endif // QT_CONFIG(shortcut)

        self.retranslateUi(ChannelExclusion)
        self.exclude_channels_checkBox.toggled.connect(self.exclusion_settings.setEnabled)

        QMetaObject.connectSlotsByName(ChannelExclusion)
    # setupUi

    def retranslateUi(self, ChannelExclusion):
        self.exclude_channels_checkBox.setText(QCoreApplication.translate("ChannelExclusion", u"Automatically exclude highly corrupted channels", None))
        self.exclusion_preview_label.setText(QCoreApplication.translate("ChannelExclusion", u"Preview only: these settings are not saved and channels are not excluded yet.", None))
        self.exclusion_rule_label.setText(QCoreApplication.translate("ChannelExclusion", u"For each selected stage, a channel meets the exclusion criterion when its artifact percentage reaches the threshold over the entire analyzed recording or in any selected cycle.", None))
        self.threshold_label.setText(QCoreApplication.translate("ChannelExclusion", u"Artifact threshold", None))
        self.threshold_unit_label.setText(QCoreApplication.translate("ChannelExclusion", u"%", None))
        self.stages_label.setText(QCoreApplication.translate("ChannelExclusion", u"Sleep stages", None))
        self.stage_w_checkBox.setText(QCoreApplication.translate("ChannelExclusion", u"Awake", None))
        self.stage_n1_checkBox.setText(QCoreApplication.translate("ChannelExclusion", u"N1", None))
        self.stage_n2_checkBox.setText(QCoreApplication.translate("ChannelExclusion", u"N2", None))
        self.stage_n3_checkBox.setText(QCoreApplication.translate("ChannelExclusion", u"N3", None))
#if QT_CONFIG(tooltip)
        self.stage_n2n3_checkBox.setToolTip(QCoreApplication.translate("ChannelExclusion", u"Evaluate N2 and N3 together.", None))
#endif // QT_CONFIG(tooltip)
        self.stage_n2n3_checkBox.setText(QCoreApplication.translate("ChannelExclusion", u"N2N3", None))
#if QT_CONFIG(tooltip)
        self.stage_nrem_checkBox.setToolTip(QCoreApplication.translate("ChannelExclusion", u"Evaluate N1, N2 and N3 together.", None))
#endif // QT_CONFIG(tooltip)
        self.stage_nrem_checkBox.setText(QCoreApplication.translate("ChannelExclusion", u"NREM", None))
        self.stage_r_checkBox.setText(QCoreApplication.translate("ChannelExclusion", u"R", None))
        self.stage_unscored_checkBox.setText(QCoreApplication.translate("ChannelExclusion", u"Unscored", None))
        self.cycles_label.setText(QCoreApplication.translate("ChannelExclusion", u"Sleep cycles", None))
        self.cycles_lineEdit.setText(QCoreApplication.translate("ChannelExclusion", u"1, 2", None))
        self.cycles_help_label.setText(QCoreApplication.translate("ChannelExclusion", u"Enter cycle numbers separated by commas, for example: 1, 2, 4.", None))
        pass
    # retranslateUi

