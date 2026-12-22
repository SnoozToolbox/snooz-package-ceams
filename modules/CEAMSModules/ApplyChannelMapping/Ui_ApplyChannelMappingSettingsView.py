# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'Ui_ApplyChannelMappingSettingsView.ui'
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
    QHBoxLayout, QHeaderView, QLabel, QLineEdit,
    QPushButton, QSizePolicy, QSpacerItem, QTableView,
    QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget)

class Ui_ApplyChannelMappingSettingsView(object):
    def setupUi(self, ApplyChannelMappingSettingsView):
        if not ApplyChannelMappingSettingsView.objectName():
            ApplyChannelMappingSettingsView.setObjectName(u"ApplyChannelMappingSettingsView")
        ApplyChannelMappingSettingsView.resize(900, 700)
        self.verticalLayout = QVBoxLayout(ApplyChannelMappingSettingsView)
        self.verticalLayout.setSpacing(16)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(19, 12, 19, 12)
        self.files_card = QFrame(ApplyChannelMappingSettingsView)
        self.files_card.setObjectName(u"files_card")
        self.files_card.setFrameShape(QFrame.Shape.StyledPanel)
        self.files_card.setFrameShadow(QFrame.Shadow.Raised)
        self.files_card_layout = QVBoxLayout(self.files_card)
        self.files_card_layout.setSpacing(10)
        self.files_card_layout.setObjectName(u"files_card_layout")
        self.files_card_layout.setContentsMargins(10, 10, 10, 10)
        self.files_title_label = QLabel(self.files_card)
        self.files_title_label.setObjectName(u"files_title_label")
        font = QFont()
        font.setBold(True)
        self.files_title_label.setFont(font)

        self.files_card_layout.addWidget(self.files_title_label)

        self.files_help_label = QLabel(self.files_card)
        self.files_help_label.setObjectName(u"files_help_label")
        self.files_help_label.setWordWrap(True)
        self.files_help_label.setProperty(u"variant", u"help")

        self.files_card_layout.addWidget(self.files_help_label)

        self.dictionary_file_layout = QHBoxLayout()
        self.dictionary_file_layout.setSpacing(12)
        self.dictionary_file_layout.setObjectName(u"dictionary_file_layout")
        self.dictionary_file_lineedit = QLineEdit(self.files_card)
        self.dictionary_file_lineedit.setObjectName(u"dictionary_file_lineedit")

        self.dictionary_file_layout.addWidget(self.dictionary_file_lineedit)

        self.dictionary_file_button = QPushButton(self.files_card)
        self.dictionary_file_button.setObjectName(u"dictionary_file_button")

        self.dictionary_file_layout.addWidget(self.dictionary_file_button)


        self.files_card_layout.addLayout(self.dictionary_file_layout)


        self.verticalLayout.addWidget(self.files_card)

        self.summary_frame = QFrame(ApplyChannelMappingSettingsView)
        self.summary_frame.setObjectName(u"summary_frame")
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

        self.lists_widget = QWidget(ApplyChannelMappingSettingsView)
        self.lists_widget.setObjectName(u"lists_widget")
        self.lists_layout = QVBoxLayout(self.lists_widget)
        self.lists_layout.setSpacing(16)
        self.lists_layout.setObjectName(u"lists_layout")
        self.lists_layout.setContentsMargins(0, 0, 0, 0)
        self.info_row = QHBoxLayout()
        self.info_row.setSpacing(16)
        self.info_row.setObjectName(u"info_row")
        self.unknown_card = QFrame(self.lists_widget)
        self.unknown_card.setObjectName(u"unknown_card")
        self.unknown_card.setFrameShape(QFrame.Shape.StyledPanel)
        self.unknown_card.setFrameShadow(QFrame.Shadow.Raised)
        self.unknown_card_layout = QVBoxLayout(self.unknown_card)
        self.unknown_card_layout.setSpacing(10)
        self.unknown_card_layout.setObjectName(u"unknown_card_layout")
        self.unknown_card_layout.setContentsMargins(10, 10, 10, 10)
        self.unknown_title_label_layout = QHBoxLayout()
        self.unknown_title_label_layout.setSpacing(0)
        self.unknown_title_label_layout.setObjectName(u"unknown_title_label_layout")
        self.unknown_title_label = QLabel(self.unknown_card)
        self.unknown_title_label.setObjectName(u"unknown_title_label")
        self.unknown_title_label.setFont(font)

        self.unknown_title_label_layout.addWidget(self.unknown_title_label)

        self.unknown_title_label_spacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.unknown_title_label_layout.addItem(self.unknown_title_label_spacer)


        self.unknown_card_layout.addLayout(self.unknown_title_label_layout)

        self.unknown_help_label = QLabel(self.unknown_card)
        self.unknown_help_label.setObjectName(u"unknown_help_label")
        self.unknown_help_label.setWordWrap(True)
        self.unknown_help_label.setProperty(u"variant", u"help")

        self.unknown_card_layout.addWidget(self.unknown_help_label)

        self.unknown_tablewidget = QTableWidget(self.unknown_card)
        self.unknown_tablewidget.setObjectName(u"unknown_tablewidget")
        self.unknown_tablewidget.setMinimumSize(QSize(0, 180))
        self.unknown_tablewidget.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.unknown_tablewidget.setSelectionMode(QAbstractItemView.SelectionMode.NoSelection)
        self.unknown_tablewidget.setHorizontalScrollMode(QAbstractItemView.ScrollMode.ScrollPerPixel)
        self.unknown_tablewidget.horizontalHeader().setStretchLastSection(False)
        self.unknown_tablewidget.verticalHeader().setVisible(False)

        self.unknown_card_layout.addWidget(self.unknown_tablewidget)


        self.info_row.addWidget(self.unknown_card)

        self.missing_card = QFrame(self.lists_widget)
        self.missing_card.setObjectName(u"missing_card")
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
        self.missing_title_label.setFont(font)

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

        self.missing_tablewidget = QTableWidget(self.missing_card)
        self.missing_tablewidget.setObjectName(u"missing_tablewidget")
        self.missing_tablewidget.setMinimumSize(QSize(0, 180))
        self.missing_tablewidget.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.missing_tablewidget.setSelectionMode(QAbstractItemView.SelectionMode.NoSelection)
        self.missing_tablewidget.setHorizontalScrollMode(QAbstractItemView.ScrollMode.ScrollPerPixel)
        self.missing_tablewidget.horizontalHeader().setStretchLastSection(False)
        self.missing_tablewidget.verticalHeader().setVisible(False)

        self.missing_card_layout.addWidget(self.missing_tablewidget)


        self.info_row.addWidget(self.missing_card)

        self.info_row.setStretch(0, 1)
        self.info_row.setStretch(1, 1)

        self.lists_layout.addLayout(self.info_row)

        self.corrupted_card = QFrame(self.lists_widget)
        self.corrupted_card.setObjectName(u"corrupted_card")
        self.corrupted_card.setFrameShape(QFrame.Shape.StyledPanel)
        self.corrupted_card.setFrameShadow(QFrame.Shadow.Raised)
        self.corrupted_card_layout = QVBoxLayout(self.corrupted_card)
        self.corrupted_card_layout.setSpacing(10)
        self.corrupted_card_layout.setObjectName(u"corrupted_card_layout")
        self.corrupted_card_layout.setContentsMargins(10, 10, 10, 10)
        self.corrupted_title_label_layout = QHBoxLayout()
        self.corrupted_title_label_layout.setSpacing(0)
        self.corrupted_title_label_layout.setObjectName(u"corrupted_title_label_layout")
        self.corrupted_title_label = QLabel(self.corrupted_card)
        self.corrupted_title_label.setObjectName(u"corrupted_title_label")
        self.corrupted_title_label.setFont(font)

        self.corrupted_title_label_layout.addWidget(self.corrupted_title_label)

        self.corrupted_title_label_spacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.corrupted_title_label_layout.addItem(self.corrupted_title_label_spacer)


        self.corrupted_card_layout.addLayout(self.corrupted_title_label_layout)

        self.corrupted_help_label = QLabel(self.corrupted_card)
        self.corrupted_help_label.setObjectName(u"corrupted_help_label")
        self.corrupted_help_label.setWordWrap(True)
        self.corrupted_help_label.setProperty(u"variant", u"help")

        self.corrupted_card_layout.addWidget(self.corrupted_help_label)

        self.corrupted_filter_layout = QHBoxLayout()
        self.corrupted_filter_layout.setSpacing(8)
        self.corrupted_filter_layout.setObjectName(u"corrupted_filter_layout")
        self.corrupted_filter_label = QLabel(self.corrupted_card)
        self.corrupted_filter_label.setObjectName(u"corrupted_filter_label")
        self.corrupted_filter_label.setProperty(u"variant", u"help")

        self.corrupted_filter_layout.addWidget(self.corrupted_filter_label)

        self.corrupted_modality_combobox = QComboBox(self.corrupted_card)
        self.corrupted_modality_combobox.setObjectName(u"corrupted_modality_combobox")
        self.corrupted_modality_combobox.setSizeAdjustPolicy(QComboBox.SizeAdjustPolicy.AdjustToContents)

        self.corrupted_filter_layout.addWidget(self.corrupted_modality_combobox)

        self.corrupted_marks_combobox = QComboBox(self.corrupted_card)
        self.corrupted_marks_combobox.setObjectName(u"corrupted_marks_combobox")
        self.corrupted_marks_combobox.setSizeAdjustPolicy(QComboBox.SizeAdjustPolicy.AdjustToContents)

        self.corrupted_filter_layout.addWidget(self.corrupted_marks_combobox)

        self.corrupted_search_lineedit = QLineEdit(self.corrupted_card)
        self.corrupted_search_lineedit.setObjectName(u"corrupted_search_lineedit")

        self.corrupted_filter_layout.addWidget(self.corrupted_search_lineedit)


        self.corrupted_card_layout.addLayout(self.corrupted_filter_layout)

        self.corrupted_tableview = QTableView(self.corrupted_card)
        self.corrupted_tableview.setObjectName(u"corrupted_tableview")
        self.corrupted_tableview.setMinimumSize(QSize(0, 220))
        self.corrupted_tableview.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.corrupted_tableview.setSelectionMode(QAbstractItemView.SelectionMode.NoSelection)
        self.corrupted_tableview.setHorizontalScrollMode(QAbstractItemView.ScrollMode.ScrollPerPixel)
        self.corrupted_tableview.horizontalHeader().setStretchLastSection(True)
        self.corrupted_tableview.verticalHeader().setVisible(False)

        self.corrupted_card_layout.addWidget(self.corrupted_tableview)

        self.corrupted_buttons_layout = QHBoxLayout()
        self.corrupted_buttons_layout.setObjectName(u"corrupted_buttons_layout")
        self.unselected_marks_label = QLabel(self.corrupted_card)
        self.unselected_marks_label.setObjectName(u"unselected_marks_label")
        font1 = QFont()
        font1.setPointSize(10)
        self.unselected_marks_label.setFont(font1)
        self.unselected_marks_label.setWordWrap(True)
        self.unselected_marks_label.setProperty(u"variant", u"help")

        self.corrupted_buttons_layout.addWidget(self.unselected_marks_label)

        self.corrupted_buttons_spacer = QSpacerItem(0, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.corrupted_buttons_layout.addItem(self.corrupted_buttons_spacer)

        self.unselect_all_pushbutton = QPushButton(self.corrupted_card)
        self.unselect_all_pushbutton.setObjectName(u"unselect_all_pushbutton")

        self.corrupted_buttons_layout.addWidget(self.unselect_all_pushbutton)

        self.select_all_pushbutton = QPushButton(self.corrupted_card)
        self.select_all_pushbutton.setObjectName(u"select_all_pushbutton")

        self.corrupted_buttons_layout.addWidget(self.select_all_pushbutton)

        self.corrupted_buttons_layout.setStretch(0, 1)

        self.corrupted_card_layout.addLayout(self.corrupted_buttons_layout)


        self.lists_layout.addWidget(self.corrupted_card)


        self.verticalLayout.addWidget(self.lists_widget)

        self.about_mapping_layout = QVBoxLayout()
        self.about_mapping_layout.setSpacing(2)
        self.about_mapping_layout.setObjectName(u"about_mapping_layout")
        self.about_mapping_buttons_layout = QHBoxLayout()
        self.about_mapping_buttons_layout.setSpacing(0)
        self.about_mapping_buttons_layout.setObjectName(u"about_mapping_buttons_layout")
        self.about_mapping_show_button = QPushButton(ApplyChannelMappingSettingsView)
        self.about_mapping_show_button.setObjectName(u"about_mapping_show_button")
        self.about_mapping_show_button.setFocusPolicy(Qt.FocusPolicy.TabFocus)
        self.about_mapping_show_button.setFlat(True)
        self.about_mapping_show_button.setProperty(u"variant", u"link")

        self.about_mapping_buttons_layout.addWidget(self.about_mapping_show_button)

        self.about_mapping_hide_button = QPushButton(ApplyChannelMappingSettingsView)
        self.about_mapping_hide_button.setObjectName(u"about_mapping_hide_button")
        self.about_mapping_hide_button.setFocusPolicy(Qt.FocusPolicy.TabFocus)
        self.about_mapping_hide_button.setVisible(False)
        self.about_mapping_hide_button.setFlat(True)
        self.about_mapping_hide_button.setProperty(u"variant", u"link")

        self.about_mapping_buttons_layout.addWidget(self.about_mapping_hide_button)

        self.about_mapping_buttons_spacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.about_mapping_buttons_layout.addItem(self.about_mapping_buttons_spacer)


        self.about_mapping_layout.addLayout(self.about_mapping_buttons_layout)

        self.about_mapping_widget = QWidget(ApplyChannelMappingSettingsView)
        self.about_mapping_widget.setObjectName(u"about_mapping_widget")
        self.about_mapping_widget.setVisible(False)
        self.about_mapping_widget_layout = QVBoxLayout(self.about_mapping_widget)
        self.about_mapping_widget_layout.setSpacing(6)
        self.about_mapping_widget_layout.setObjectName(u"about_mapping_widget_layout")
        self.about_mapping_widget_layout.setContentsMargins(0, 6, 0, 0)
        self.about_mapping_label = QLabel(self.about_mapping_widget)
        self.about_mapping_label.setObjectName(u"about_mapping_label")
        self.about_mapping_label.setTextFormat(Qt.TextFormat.RichText)
        self.about_mapping_label.setWordWrap(True)
        self.about_mapping_label.setProperty(u"variant", u"help")

        self.about_mapping_widget_layout.addWidget(self.about_mapping_label)


        self.about_mapping_layout.addWidget(self.about_mapping_widget)


        self.verticalLayout.addLayout(self.about_mapping_layout)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer)


        self.retranslateUi(ApplyChannelMappingSettingsView)
        self.about_mapping_show_button.clicked.connect(self.about_mapping_widget.show)
        self.about_mapping_show_button.clicked.connect(self.about_mapping_hide_button.show)
        self.about_mapping_show_button.clicked.connect(self.about_mapping_show_button.hide)
        self.about_mapping_hide_button.clicked.connect(self.about_mapping_widget.hide)
        self.about_mapping_hide_button.clicked.connect(self.about_mapping_show_button.show)
        self.about_mapping_hide_button.clicked.connect(self.about_mapping_hide_button.hide)

        QMetaObject.connectSlotsByName(ApplyChannelMappingSettingsView)
    # setupUi

    def retranslateUi(self, ApplyChannelMappingSettingsView):
        ApplyChannelMappingSettingsView.setWindowTitle(QCoreApplication.translate("ApplyChannelMappingSettingsView", u"Form", None))
        self.files_title_label.setText(QCoreApplication.translate("ApplyChannelMappingSettingsView", u"Channel dictionary", None))
        self.files_help_label.setText(QCoreApplication.translate("ApplyChannelMappingSettingsView", u"Leave it empty to use the dictionary of SleepFM. When your recordings have channel names that are not in it, add them with the tool \"Map Channels to Modalities\", then choose the new dictionary here.", None))
        self.dictionary_file_lineedit.setPlaceholderText(QCoreApplication.translate("ApplyChannelMappingSettingsView", u"The dictionary of SleepFM", None))
        self.dictionary_file_button.setText(QCoreApplication.translate("ApplyChannelMappingSettingsView", u"Choose", None))
        self.summary_label.setText("")
#if QT_CONFIG(tooltip)
        self.unknown_title_label.setToolTip(QCoreApplication.translate("ApplyChannelMappingSettingsView", u"<p><b>To export them</b>, add their names with the tool \"Map Channels to Modalities\", then choose its new dictionary in \"Channel dictionary\".</p><p><b>Point at a name</b> to see the recordings that have it.</p>", None))
#endif // QT_CONFIG(tooltip)
        self.unknown_title_label.setText(QCoreApplication.translate("ApplyChannelMappingSettingsView", u"Names not in the dictionary", None))
        self.unknown_help_label.setText(QCoreApplication.translate("ApplyChannelMappingSettingsView", u"These channels are not exported.", None))
#if QT_CONFIG(tooltip)
        self.missing_title_label.setToolTip(QCoreApplication.translate("ApplyChannelMappingSettingsView", u"<p><b>\"Without\"</b> gives the modalities with no channel in the recording.</p><p><b>To export a recording</b>, find the name of its channel of the missing modality in \"Names not in the dictionary\". Give this name the modality with the tool \"Map Channels to Modalities\", then choose its new dictionary in \"Channel dictionary\". A recording without a channel of this modality cannot be exported.</p>", None))
#endif // QT_CONFIG(tooltip)
        self.missing_title_label.setText(QCoreApplication.translate("ApplyChannelMappingSettingsView", u"Recordings without a modality", None))
        self.missing_help_label.setText(QCoreApplication.translate("ApplyChannelMappingSettingsView", u"The model uses a recording only when each of its modalities has at least one channel, so these recordings are not exported.", None))
#if QT_CONFIG(tooltip)
        self.corrupted_title_label.setToolTip(QCoreApplication.translate("ApplyChannelMappingSettingsView", u"<p><b>\"Show\"</b> lists the channels of one modality, marked by one author, or with a text in the name of their recording or channel.</p><p><b>\"Unselect all\" and \"Select all\"</b> apply to the channels shown.</p>", None))
#endif // QT_CONFIG(tooltip)
        self.corrupted_title_label.setText(QCoreApplication.translate("ApplyChannelMappingSettingsView", u"Corrupted channels", None))
        self.corrupted_help_label.setText(QCoreApplication.translate("ApplyChannelMappingSettingsView", u"Marked as corrupted in the annotations. They are exported unless you untick them.", None))
        self.corrupted_filter_label.setText(QCoreApplication.translate("ApplyChannelMappingSettingsView", u"Show", None))
        self.corrupted_search_lineedit.setPlaceholderText(QCoreApplication.translate("ApplyChannelMappingSettingsView", u"Search a recording or a channel", None))
        self.unselected_marks_label.setText("")
        self.unselect_all_pushbutton.setText(QCoreApplication.translate("ApplyChannelMappingSettingsView", u"Unselect all", None))
        self.select_all_pushbutton.setText(QCoreApplication.translate("ApplyChannelMappingSettingsView", u"Select all", None))
        self.about_mapping_show_button.setText(QCoreApplication.translate("ApplyChannelMappingSettingsView", u"\u203a About the channel dictionary", None))
        self.about_mapping_hide_button.setText(QCoreApplication.translate("ApplyChannelMappingSettingsView", u"\u2304 About the channel dictionary", None))
        self.about_mapping_label.setText(QCoreApplication.translate("ApplyChannelMappingSettingsView", u"A selected channel is exported when its exact name is in the channel dictionary, with the modality given there. The names are kept, except a \"/\", written \"-\" in the exported files.<br/>\u2022 The dictionary gives the names of each modality. Another spelling of a name is another name.<br/>\u2022 Give the model the same dictionary, since it finds the modality of a channel by its name.<br/>\u2022 The channels left out in \"Corrupted channels\" are not used, nor the channels that \"Channel Checks\" excludes during the run. The log of the run lists them, with the reason.", None))
    # retranslateUi

