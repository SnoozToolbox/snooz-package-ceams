# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'Ui_ChannelNamesStep.ui'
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
from PySide6.QtWidgets import (QAbstractItemView, QApplication, QComboBox, QFrame,
    QHBoxLayout, QHeaderView, QLabel, QPushButton,
    QSizePolicy, QSpacerItem, QTableWidget, QTableWidgetItem,
    QVBoxLayout, QWidget)

class Ui_ChannelNamesStep(object):
    def setupUi(self, ChannelNamesStep):
        if not ChannelNamesStep.objectName():
            ChannelNamesStep.setObjectName(u"ChannelNamesStep")
        ChannelNamesStep.resize(900, 700)
        self.verticalLayout = QVBoxLayout(ChannelNamesStep)
        self.verticalLayout.setSpacing(16)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(19, 12, 19, 12)
        self.header_layout = QVBoxLayout()
        self.header_layout.setSpacing(6)
        self.header_layout.setObjectName(u"header_layout")
        self.title_label = QLabel(ChannelNamesStep)
        self.title_label.setObjectName(u"title_label")
        font = QFont()
        font.setPointSize(18)
        font.setBold(True)
        self.title_label.setFont(font)

        self.header_layout.addWidget(self.title_label)

        self.subtitle_label = QLabel(ChannelNamesStep)
        self.subtitle_label.setObjectName(u"subtitle_label")
        self.subtitle_label.setWordWrap(True)
        self.subtitle_label.setProperty(u"variant", u"help")

        self.header_layout.addWidget(self.subtitle_label)


        self.verticalLayout.addLayout(self.header_layout)

        self.summary_frame = QFrame(ChannelNamesStep)
        self.summary_frame.setObjectName(u"summary_frame")
        self.summary_frame.setVisible(False)
        self.summary_frame.setFrameShape(QFrame.Shape.NoFrame)
        self.summary_frame.setProperty(u"variant", u"info")
        self.summary_layout = QHBoxLayout(self.summary_frame)
        self.summary_layout.setObjectName(u"summary_layout")
        self.summary_layout.setContentsMargins(14, 10, 14, 10)
        self.summary_label = QLabel(self.summary_frame)
        self.summary_label.setObjectName(u"summary_label")
        self.summary_label.setTextFormat(Qt.TextFormat.RichText)
        self.summary_label.setWordWrap(True)

        self.summary_layout.addWidget(self.summary_label)


        self.verticalLayout.addWidget(self.summary_frame)

        self.lists_layout = QHBoxLayout()
        self.lists_layout.setSpacing(16)
        self.lists_layout.setObjectName(u"lists_layout")
        self.names_card = QFrame(ChannelNamesStep)
        self.names_card.setObjectName(u"names_card")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Ignored, QSizePolicy.Policy.Preferred)
        sizePolicy.setHorizontalStretch(2)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.names_card.sizePolicy().hasHeightForWidth())
        self.names_card.setSizePolicy(sizePolicy)
        self.names_card.setMinimumSize(QSize(400, 0))
        self.names_card.setFrameShape(QFrame.Shape.StyledPanel)
        self.names_card.setFrameShadow(QFrame.Shadow.Raised)
        self.names_card_layout = QVBoxLayout(self.names_card)
        self.names_card_layout.setSpacing(10)
        self.names_card_layout.setObjectName(u"names_card_layout")
        self.names_card_layout.setContentsMargins(10, 10, 10, 10)
        self.names_title_label_layout = QHBoxLayout()
        self.names_title_label_layout.setSpacing(0)
        self.names_title_label_layout.setObjectName(u"names_title_label_layout")
        self.names_title_label = QLabel(self.names_card)
        self.names_title_label.setObjectName(u"names_title_label")
        font1 = QFont()
        font1.setBold(True)
        self.names_title_label.setFont(font1)

        self.names_title_label_layout.addWidget(self.names_title_label)

        self.names_title_label_spacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.names_title_label_layout.addItem(self.names_title_label_spacer)


        self.names_card_layout.addLayout(self.names_title_label_layout)

        self.names_count_label = QLabel(self.names_card)
        self.names_count_label.setObjectName(u"names_count_label")
        self.names_count_label.setWordWrap(True)
        self.names_count_label.setProperty(u"variant", u"help")

        self.names_card_layout.addWidget(self.names_count_label)

        self.names_help_label = QLabel(self.names_card)
        self.names_help_label.setObjectName(u"names_help_label")
        self.names_help_label.setWordWrap(True)
        self.names_help_label.setProperty(u"variant", u"help")

        self.names_card_layout.addWidget(self.names_help_label)

        self.names_controls_layout = QHBoxLayout()
        self.names_controls_layout.setSpacing(8)
        self.names_controls_layout.setObjectName(u"names_controls_layout")
        self.filter_widget = QWidget(self.names_card)
        self.filter_widget.setObjectName(u"filter_widget")
        self.filter_layout = QHBoxLayout(self.filter_widget)
        self.filter_layout.setSpacing(6)
        self.filter_layout.setObjectName(u"filter_layout")
        self.filter_layout.setContentsMargins(0, 0, 0, 0)
        self.filter_label = QLabel(self.filter_widget)
        self.filter_label.setObjectName(u"filter_label")
        self.filter_label.setProperty(u"variant", u"help")

        self.filter_layout.addWidget(self.filter_label)

        self.filter_combobox = QComboBox(self.filter_widget)
        self.filter_combobox.setObjectName(u"filter_combobox")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.filter_combobox.sizePolicy().hasHeightForWidth())
        self.filter_combobox.setSizePolicy(sizePolicy1)
        self.filter_combobox.setSizeAdjustPolicy(QComboBox.SizeAdjustPolicy.AdjustToContents)

        self.filter_layout.addWidget(self.filter_combobox)


        self.names_controls_layout.addWidget(self.filter_widget)

        self.names_controls_spacer = QSpacerItem(0, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.names_controls_layout.addItem(self.names_controls_spacer)

        self.suggestions_pushbutton = QPushButton(self.names_card)
        self.suggestions_pushbutton.setObjectName(u"suggestions_pushbutton")

        self.names_controls_layout.addWidget(self.suggestions_pushbutton)


        self.names_card_layout.addLayout(self.names_controls_layout)

        self.names_tablewidget = QTableWidget(self.names_card)
        self.names_tablewidget.setObjectName(u"names_tablewidget")
        self.names_tablewidget.setMinimumSize(QSize(0, 240))
        self.names_tablewidget.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.names_tablewidget.setSelectionMode(QAbstractItemView.SelectionMode.NoSelection)
        self.names_tablewidget.setHorizontalScrollMode(QAbstractItemView.ScrollMode.ScrollPerPixel)
        self.names_tablewidget.setVerticalScrollMode(QAbstractItemView.ScrollMode.ScrollPerPixel)
        self.names_tablewidget.horizontalHeader().setStretchLastSection(True)
        self.names_tablewidget.verticalHeader().setVisible(False)

        self.names_card_layout.addWidget(self.names_tablewidget)


        self.lists_layout.addWidget(self.names_card)

        self.missing_card = QFrame(ChannelNamesStep)
        self.missing_card.setObjectName(u"missing_card")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Ignored, QSizePolicy.Policy.Preferred)
        sizePolicy2.setHorizontalStretch(1)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.missing_card.sizePolicy().hasHeightForWidth())
        self.missing_card.setSizePolicy(sizePolicy2)
        self.missing_card.setMinimumSize(QSize(340, 0))
        self.missing_card.setFrameShape(QFrame.Shape.StyledPanel)
        self.missing_card.setFrameShadow(QFrame.Shadow.Raised)
        self.missing_card_layout = QVBoxLayout(self.missing_card)
        self.missing_card_layout.setSpacing(10)
        self.missing_card_layout.setObjectName(u"missing_card_layout")
        self.missing_card_layout.setContentsMargins(10, 10, 10, 10)
        self.missing_title_label_layout = QHBoxLayout()
        self.missing_title_label_layout.setSpacing(0)
        self.missing_title_label_layout.setObjectName(u"missing_title_label_layout")
        self.missing_title_label = QLabel(self.missing_card)
        self.missing_title_label.setObjectName(u"missing_title_label")
        self.missing_title_label.setFont(font1)

        self.missing_title_label_layout.addWidget(self.missing_title_label)

        self.missing_title_label_spacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.missing_title_label_layout.addItem(self.missing_title_label_spacer)


        self.missing_card_layout.addLayout(self.missing_title_label_layout)

        self.missing_help_frame = QFrame(self.missing_card)
        self.missing_help_frame.setObjectName(u"missing_help_frame")
        self.missing_help_frame.setFrameShape(QFrame.Shape.NoFrame)
        self.missing_help_frame_layout = QHBoxLayout(self.missing_help_frame)
        self.missing_help_frame_layout.setObjectName(u"missing_help_frame_layout")
        self.missing_help_frame_layout.setContentsMargins(0, 0, 0, 0)
        self.missing_help_label = QLabel(self.missing_help_frame)
        self.missing_help_label.setObjectName(u"missing_help_label")
        self.missing_help_label.setWordWrap(True)
        self.missing_help_label.setProperty(u"variant", u"help")

        self.missing_help_frame_layout.addWidget(self.missing_help_label)


        self.missing_card_layout.addWidget(self.missing_help_frame)

        self.missing_choices_layout = QVBoxLayout()
        self.missing_choices_layout.setSpacing(4)
        self.missing_choices_layout.setObjectName(u"missing_choices_layout")

        self.missing_card_layout.addLayout(self.missing_choices_layout)

        self.missing_tablewidget = QTableWidget(self.missing_card)
        self.missing_tablewidget.setObjectName(u"missing_tablewidget")
        self.missing_tablewidget.setMinimumSize(QSize(0, 240))
        self.missing_tablewidget.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.missing_tablewidget.setSelectionMode(QAbstractItemView.SelectionMode.NoSelection)
        self.missing_tablewidget.setHorizontalScrollMode(QAbstractItemView.ScrollMode.ScrollPerPixel)
        self.missing_tablewidget.setVerticalScrollMode(QAbstractItemView.ScrollMode.ScrollPerPixel)
        self.missing_tablewidget.horizontalHeader().setStretchLastSection(True)
        self.missing_tablewidget.verticalHeader().setVisible(False)

        self.missing_card_layout.addWidget(self.missing_tablewidget)


        self.lists_layout.addWidget(self.missing_card)

        self.lists_layout.setStretch(0, 2)
        self.lists_layout.setStretch(1, 1)

        self.verticalLayout.addLayout(self.lists_layout)

        self.about_names_layout = QVBoxLayout()
        self.about_names_layout.setSpacing(2)
        self.about_names_layout.setObjectName(u"about_names_layout")
        self.about_names_buttons_layout = QHBoxLayout()
        self.about_names_buttons_layout.setSpacing(0)
        self.about_names_buttons_layout.setObjectName(u"about_names_buttons_layout")
        self.about_names_show_button = QPushButton(ChannelNamesStep)
        self.about_names_show_button.setObjectName(u"about_names_show_button")
        self.about_names_show_button.setFocusPolicy(Qt.FocusPolicy.TabFocus)
        self.about_names_show_button.setFlat(True)
        self.about_names_show_button.setProperty(u"variant", u"link")

        self.about_names_buttons_layout.addWidget(self.about_names_show_button)

        self.about_names_hide_button = QPushButton(ChannelNamesStep)
        self.about_names_hide_button.setObjectName(u"about_names_hide_button")
        self.about_names_hide_button.setFocusPolicy(Qt.FocusPolicy.TabFocus)
        self.about_names_hide_button.setVisible(False)
        self.about_names_hide_button.setFlat(True)
        self.about_names_hide_button.setProperty(u"variant", u"link")

        self.about_names_buttons_layout.addWidget(self.about_names_hide_button)

        self.about_names_buttons_spacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.about_names_buttons_layout.addItem(self.about_names_buttons_spacer)


        self.about_names_layout.addLayout(self.about_names_buttons_layout)

        self.about_names_widget = QWidget(ChannelNamesStep)
        self.about_names_widget.setObjectName(u"about_names_widget")
        self.about_names_widget.setVisible(False)
        self.about_names_widget_layout = QVBoxLayout(self.about_names_widget)
        self.about_names_widget_layout.setSpacing(6)
        self.about_names_widget_layout.setObjectName(u"about_names_widget_layout")
        self.about_names_widget_layout.setContentsMargins(0, 6, 0, 0)
        self.about_names_label = QLabel(self.about_names_widget)
        self.about_names_label.setObjectName(u"about_names_label")
        self.about_names_label.setTextFormat(Qt.TextFormat.RichText)
        self.about_names_label.setWordWrap(True)
        self.about_names_label.setProperty(u"variant", u"help")

        self.about_names_widget_layout.addWidget(self.about_names_label)


        self.about_names_layout.addWidget(self.about_names_widget)


        self.verticalLayout.addLayout(self.about_names_layout)

        self.verticalLayout.setStretch(2, 1)

        self.retranslateUi(ChannelNamesStep)
        self.about_names_show_button.clicked.connect(self.about_names_widget.show)
        self.about_names_show_button.clicked.connect(self.about_names_hide_button.show)
        self.about_names_show_button.clicked.connect(self.about_names_show_button.hide)
        self.about_names_hide_button.clicked.connect(self.about_names_widget.hide)
        self.about_names_hide_button.clicked.connect(self.about_names_hide_button.hide)
        self.about_names_hide_button.clicked.connect(self.about_names_show_button.show)

        QMetaObject.connectSlotsByName(ChannelNamesStep)
    # setupUi

    def retranslateUi(self, ChannelNamesStep):
        ChannelNamesStep.setWindowTitle("")
        self.title_label.setText(QCoreApplication.translate("ChannelNamesStep", u"Channel Names", None))
        self.subtitle_label.setText(QCoreApplication.translate("ChannelNamesStep", u"Check the modality suggested for each channel name that is not in the channel dictionary. The names are added as they are written in the recordings.", None))
        self.summary_label.setText("")
#if QT_CONFIG(tooltip)
        self.names_title_label.setToolTip(QCoreApplication.translate("ChannelNamesStep", u"<p><b>\"Show\"</b> lists the names of one modality, or the names \"Not used\".</p><p><b>\"Use the suggestions\"</b> sets every name back to its suggested modality, and replaces the choices you made.</p><p><b>Point at a name</b> to see the recordings that have it.</p>", None))
#endif // QT_CONFIG(tooltip)
        self.names_title_label.setText(QCoreApplication.translate("ChannelNamesStep", u"Names not in the dictionary", None))
        self.names_count_label.setText("")
        self.names_help_label.setText(QCoreApplication.translate("ChannelNamesStep", u"Choose \"Not used\" for a channel the model must not read.", None))
        self.filter_label.setText(QCoreApplication.translate("ChannelNamesStep", u"Show", None))
        self.suggestions_pushbutton.setText(QCoreApplication.translate("ChannelNamesStep", u"Use the suggestions", None))
#if QT_CONFIG(tooltip)
        self.missing_title_label.setToolTip(QCoreApplication.translate("ChannelNamesStep", u"<p><b>To use these recordings</b>, open \"Choose a channel\" under the missing modality, and choose one of their channels \"Not used\". The name you choose gets the modality in all the recordings. When it shows \"No channel to choose\", these recordings have no channel left and will not be exported.</p><p><b>Point at a recording</b> to see its file and its channels \"Not used\".</p>", None))
#endif // QT_CONFIG(tooltip)
        self.missing_title_label.setText(QCoreApplication.translate("ChannelNamesStep", u"Recordings without a modality", None))
        self.missing_help_label.setText(QCoreApplication.translate("ChannelNamesStep", u"SleepFM uses a recording only when each modality has at least one channel, so these recordings would not be exported.", None))
        self.about_names_show_button.setText(QCoreApplication.translate("ChannelNamesStep", u"\u203a About the channel names", None))
        self.about_names_hide_button.setText(QCoreApplication.translate("ChannelNamesStep", u"\u2304 About the channel names", None))
        self.about_names_label.setText(QCoreApplication.translate("ChannelNamesStep", u"A channel is found in the dictionary by its exact name. Another spelling is another name, added with the modality chosen here. The names of the recordings are never changed.<br/><b>The suggestions</b><br/>They come from the names of the dictionary.<br/>\u2022 The same name written another way, or without its reference (\"C3-LE\" is like \"C3\").<br/>\u2022 An EEG electrode of the 10-10 system (\"P7\").<br/>\u2022 A close name, or most of the names starting with the same letters.<br/>\u2022 The position, the light, the battery and the other channels that are not body signals are not used.<br/><b>Recordings without a modality</b><br/>The list of a missing modality gives the channels \"Not used\" of the recordings without it, with their sample rate and the number of these recordings that have them. A channel chosen there gets this modality in the list of the names, so all the recordings with this name get it. When no channel is left to choose, these recordings will not be exported.<br/><b>The modalities of SleepF"
                        "M</b><br/>They group the channels by kind of recording. The EOG (LOC, ROC) is in BAS with the EEG, the heart rate and the oxygen saturation are in RESP, and the plethysmography (Pleth) is in EMG.", None))
    # retranslateUi

