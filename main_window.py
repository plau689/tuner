# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'main_window.ui'
##
## Created by: Qt User Interface Compiler version 6.8.1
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
from PySide6.QtWidgets import (QApplication, QComboBox, QFormLayout, QFrame,
    QHBoxLayout, QLabel, QLineEdit, QMainWindow,
    QProgressBar, QPushButton, QSizePolicy, QStackedWidget,
    QVBoxLayout, QWidget)
import res_rc_rc

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(1003, 670)
        MainWindow.setStyleSheet(u"background-color:rgb(30, 30, 30)")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.centralwidget.setStyleSheet(u"background-color: rgb(65, 65, 65);")
        self.verticalLayout = QVBoxLayout(self.centralwidget)
        self.verticalLayout.setSpacing(0)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.main_header = QFrame(self.centralwidget)
        self.main_header.setObjectName(u"main_header")
        self.main_header.setMaximumSize(QSize(16777215, 50))
        self.main_header.setStyleSheet(u"QFrame{\n"
"	border-bottom: 1px sold #000;\n"
"	background-color:rgb(71, 88, 51);\n"
"}")
        self.main_header.setFrameShape(QFrame.Shape.WinPanel)
        self.main_header.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_2 = QHBoxLayout(self.main_header)
        self.horizontalLayout_2.setSpacing(0)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.tittle_bar_container = QFrame(self.main_header)
        self.tittle_bar_container.setObjectName(u"tittle_bar_container")
        self.tittle_bar_container.setStyleSheet(u"")
        self.tittle_bar_container.setFrameShape(QFrame.Shape.StyledPanel)
        self.tittle_bar_container.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_5 = QHBoxLayout(self.tittle_bar_container)
        self.horizontalLayout_5.setSpacing(0)
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.horizontalLayout_5.setContentsMargins(0, 0, 0, 0)
        self.left_menu_toggle = QFrame(self.tittle_bar_container)
        self.left_menu_toggle.setObjectName(u"left_menu_toggle")
        self.left_menu_toggle.setMinimumSize(QSize(100, 0))
        self.left_menu_toggle.setMaximumSize(QSize(100, 16777215))
        self.left_menu_toggle.setStyleSheet(u"QPushButton{\n"
"	border-radius: 5px;\n"
"	background-color:rgb(71, 88, 51);\n"
"}\n"
"QPushButton:hover{\n"
"	background-color: rgb(61, 171, 59);\n"
"}")
        self.left_menu_toggle.setFrameShape(QFrame.Shape.StyledPanel)
        self.left_menu_toggle.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_4 = QHBoxLayout(self.left_menu_toggle)
        self.horizontalLayout_4.setSpacing(0)
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.horizontalLayout_4.setContentsMargins(0, 0, 0, 0)
        self.pushButton = QPushButton(self.left_menu_toggle)
        self.pushButton.setObjectName(u"pushButton")
        self.pushButton.setMinimumSize(QSize(0, 50))
        icon = QIcon()
        icon.addFile(u":/icons/icon/menu_24dp_E8EAED_FILL0_wght400_GRAD0_opsz24.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pushButton.setIcon(icon)
        self.pushButton.setIconSize(QSize(24, 24))

        self.horizontalLayout_4.addWidget(self.pushButton)


        self.horizontalLayout_5.addWidget(self.left_menu_toggle)

        self.tittle_bar = QFrame(self.tittle_bar_container)
        self.tittle_bar.setObjectName(u"tittle_bar")
        self.tittle_bar.setStyleSheet(u"")
        self.tittle_bar.setFrameShape(QFrame.Shape.StyledPanel)
        self.tittle_bar.setFrameShadow(QFrame.Shadow.Raised)

        self.horizontalLayout_5.addWidget(self.tittle_bar)


        self.horizontalLayout_2.addWidget(self.tittle_bar_container)

        self.top_right_btns = QFrame(self.main_header)
        self.top_right_btns.setObjectName(u"top_right_btns")
        self.top_right_btns.setMaximumSize(QSize(100, 16777215))
        self.top_right_btns.setStyleSheet(u"QPushButton{\n"
"	border-radius: 5px;\n"
"}\n"
"QPushButton:hover{\n"
"	background-color: rgb(61, 171, 59);\n"
"}")
        self.top_right_btns.setFrameShape(QFrame.Shape.StyledPanel)
        self.top_right_btns.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_3 = QHBoxLayout(self.top_right_btns)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.restoreButton = QPushButton(self.top_right_btns)
        self.restoreButton.setObjectName(u"restoreButton")
        self.restoreButton.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.restoreButton.setStyleSheet(u"")
        icon1 = QIcon()
        icon1.addFile(u":/icons/icon/check_box_outline_blank_24dp_E8EAED_FILL0_wght400_GRAD0_opsz24.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.restoreButton.setIcon(icon1)
        self.restoreButton.setIconSize(QSize(24, 24))

        self.horizontalLayout_3.addWidget(self.restoreButton)

        self.minimizeButton = QPushButton(self.top_right_btns)
        self.minimizeButton.setObjectName(u"minimizeButton")
        self.minimizeButton.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.minimizeButton.setStyleSheet(u"")
        icon2 = QIcon()
        icon2.addFile(u":/icons/icon/remove_24dp_E8EAED_FILL0_wght400_GRAD0_opsz24.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.minimizeButton.setIcon(icon2)
        self.minimizeButton.setIconSize(QSize(24, 24))

        self.horizontalLayout_3.addWidget(self.minimizeButton)

        self.closeButton = QPushButton(self.top_right_btns)
        self.closeButton.setObjectName(u"closeButton")
        self.closeButton.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.closeButton.setStyleSheet(u"")
        icon3 = QIcon()
        icon3.addFile(u":/icons/icon/close_24dp_E8EAED_FILL0_wght400_GRAD0_opsz24.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.closeButton.setIcon(icon3)
        self.closeButton.setIconSize(QSize(24, 24))

        self.horizontalLayout_3.addWidget(self.closeButton)


        self.horizontalLayout_2.addWidget(self.top_right_btns)


        self.verticalLayout.addWidget(self.main_header)

        self.main_body = QFrame(self.centralwidget)
        self.main_body.setObjectName(u"main_body")
        self.main_body.setStyleSheet(u"")
        self.main_body.setFrameShape(QFrame.Shape.StyledPanel)
        self.main_body.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout = QHBoxLayout(self.main_body)
        self.horizontalLayout.setSpacing(0)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(0, 0, 0, 0)
        self.left_side_menu = QFrame(self.main_body)
        self.left_side_menu.setObjectName(u"left_side_menu")
        self.left_side_menu.setMaximumSize(QSize(50, 16777215))
        self.left_side_menu.setStyleSheet(u"QFrame{\n"
" 	background-color:rgb(71, 88, 51);\n"
"}\n"
"QPushButton{\n"
" 	padding: 25px 15px;\n"
"	border: none;\n"
"	border-radius: 5px;\n"
"	background-color:rgb(71, 88, 51);\n"
"	color: rgb(255, 255, 255);\n"
"}\n"
"QPushButton:hover{\n"
"	background-color: rgb(61, 171, 59);\n"
"}")
        self.left_side_menu.setFrameShape(QFrame.Shape.NoFrame)
        self.left_side_menu.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_2 = QVBoxLayout(self.left_side_menu)
        self.verticalLayout_2.setSpacing(0)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.left_menu_top_buttons = QFrame(self.left_side_menu)
        self.left_menu_top_buttons.setObjectName(u"left_menu_top_buttons")
        self.left_menu_top_buttons.setFrameShape(QFrame.Shape.StyledPanel)
        self.left_menu_top_buttons.setFrameShadow(QFrame.Shadow.Raised)
        self.formLayout = QFormLayout(self.left_menu_top_buttons)
        self.formLayout.setObjectName(u"formLayout")
        self.formLayout.setHorizontalSpacing(0)
        self.formLayout.setVerticalSpacing(0)
        self.formLayout.setContentsMargins(0, 0, 0, 0)
        self.tuner_button = QPushButton(self.left_menu_top_buttons)
        self.tuner_button.setObjectName(u"tuner_button")
        self.tuner_button.setStyleSheet(u"")
        icon4 = QIcon()
        icon4.addFile(u":/icons/icon/guitar.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.tuner_button.setIcon(icon4)
        self.tuner_button.setIconSize(QSize(24, 24))

        self.formLayout.setWidget(0, QFormLayout.SpanningRole, self.tuner_button)

        self.metronom_button = QPushButton(self.left_menu_top_buttons)
        self.metronom_button.setObjectName(u"metronom_button")
        self.metronom_button.setStyleSheet(u"")
        icon5 = QIcon()
        icon5.addFile(u":/icons/icon/metronome.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.metronom_button.setIcon(icon5)
        self.metronom_button.setIconSize(QSize(24, 24))

        self.formLayout.setWidget(1, QFormLayout.SpanningRole, self.metronom_button)

        self.material_button = QPushButton(self.left_menu_top_buttons)
        self.material_button.setObjectName(u"material_button")
        self.material_button.setStyleSheet(u"")
        icon6 = QIcon()
        icon6.addFile(u":/icons/icon/school.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.material_button.setIcon(icon6)
        self.material_button.setIconSize(QSize(24, 24))

        self.formLayout.setWidget(2, QFormLayout.SpanningRole, self.material_button)


        self.verticalLayout_2.addWidget(self.left_menu_top_buttons)

        self.pushButton_5 = QPushButton(self.left_side_menu)
        self.pushButton_5.setObjectName(u"pushButton_5")

        self.verticalLayout_2.addWidget(self.pushButton_5)


        self.horizontalLayout.addWidget(self.left_side_menu)

        self.center_main_items = QFrame(self.main_body)
        self.center_main_items.setObjectName(u"center_main_items")
        self.center_main_items.setStyleSheet(u"")
        self.center_main_items.setFrameShape(QFrame.Shape.StyledPanel)
        self.center_main_items.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_3 = QVBoxLayout(self.center_main_items)
        self.verticalLayout_3.setSpacing(0)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.verticalLayout_3.setContentsMargins(0, 0, 0, 0)
        self.stackedWidget = QStackedWidget(self.center_main_items)
        self.stackedWidget.setObjectName(u"stackedWidget")
        self.stackedWidget.setStyleSheet(u"")
        self.tuner_page = QWidget()
        self.tuner_page.setObjectName(u"tuner_page")
        self.tuner_page.setStyleSheet(u"QWidget{\n"
"	\n"
"	background-color:rgba(71, 88, 51,50);\n"
"}\n"
"QFrame{\n"
"border: none;\n"
"background-color: rgb(65, 65, 65);\n"
"}\n"
"QPushButton{\n"
"border: none;\n"
"background-color: rgb(65, 65, 65);\n"
"}\n"
"")
        self.verticalLayout_7 = QVBoxLayout(self.tuner_page)
        self.verticalLayout_7.setObjectName(u"verticalLayout_7")
        self.frame = QFrame(self.tuner_page)
        self.frame.setObjectName(u"frame")
        self.frame.setMaximumSize(QSize(16777215, 200))
        self.frame.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_10 = QVBoxLayout(self.frame)
        self.verticalLayout_10.setSpacing(0)
        self.verticalLayout_10.setObjectName(u"verticalLayout_10")
        self.verticalLayout_10.setContentsMargins(0, 0, 0, 0)
        self.progressBar = QProgressBar(self.frame)
        self.progressBar.setObjectName(u"progressBar")
        self.progressBar.setMinimum(-20)
        self.progressBar.setMaximum(20)
        self.progressBar.setValue(0)
        self.progressBar.setTextVisible(False)

        self.verticalLayout_10.addWidget(self.progressBar)

        self.circule_label = QLabel(self.frame)
        self.circule_label.setObjectName(u"circule_label")
        self.circule_label.setMinimumSize(QSize(90, 90))
        font = QFont()
        font.setFamilies([u"Yu Gothic UI"])
        font.setBold(True)
        self.circule_label.setFont(font)
        self.circule_label.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.circule_label.setStyleSheet(u"QLabel {\n"
"                background-image: url(:/icons/icon/circle_70dp_FFFFFF_FILL0_wght400_GRAD0_opsz48.svg);\n"
"                background-repeat: no-repeat;\n"
"                background-position: center;\n"
"                height: 100px;  /* \u0412\u044b\u0441\u043e\u0442\u0430 QLabel (\u043c\u043e\u0436\u043d\u043e \u0438\u0437\u043c\u0435\u043d\u0438\u0442\u044c) */\n"
"                width: 100px;   /* \u0428\u0438\u0440\u0438\u043d\u0430 QLabel (\u043c\u043e\u0436\u043d\u043e \u0438\u0437\u043c\u0435\u043d\u0438\u0442\u044c) */\n"
"                font-size: 25px;  /* \u0420\u0430\u0437\u043c\u0435\u0440 \u0448\u0440\u0438\u0444\u0442\u0430 */\n"
"                alignment: AlignCenter; /* \u0426\u0435\u043d\u0442\u0440\u0438\u0440\u043e\u0432\u0430\u043d\u0438\u0435 \u0442\u0435\u043a\u0441\u0442\u0430 */\n"
"                qproperty-alignment: AlignCenter; /* \u0414\u043b\u044f PyQt5 */\n"
"            }")

        self.verticalLayout_10.addWidget(self.circule_label)

        self.label_2 = QLabel(self.frame)
        self.label_2.setObjectName(u"label_2")
        font1 = QFont()
        font1.setFamilies([u"Segoe Fluent Icons"])
        font1.setPointSize(21)
        self.label_2.setFont(font1)
        self.label_2.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_10.addWidget(self.label_2)


        self.verticalLayout_7.addWidget(self.frame)

        self.frame_2 = QFrame(self.tuner_page)
        self.frame_2.setObjectName(u"frame_2")
        self.frame_2.setMaximumSize(QSize(16777215, 16777215))
        self.frame_2.setStyleSheet(u"")
        self.frame_2.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_2.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_6 = QHBoxLayout(self.frame_2)
        self.horizontalLayout_6.setSpacing(0)
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.horizontalLayout_6.setContentsMargins(0, 0, 0, 0)
        self.frame_3 = QFrame(self.frame_2)
        self.frame_3.setObjectName(u"frame_3")
        self.frame_3.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_3.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_8 = QHBoxLayout(self.frame_3)
        self.horizontalLayout_8.setSpacing(0)
        self.horizontalLayout_8.setObjectName(u"horizontalLayout_8")
        self.horizontalLayout_8.setContentsMargins(0, 0, 0, 0)
        self.frame_5 = QFrame(self.frame_3)
        self.frame_5.setObjectName(u"frame_5")
        self.frame_5.setMinimumSize(QSize(50, 0))
        self.frame_5.setStyleSheet(u"QPushButton{\n"
"	border-radius: 5px;\n"
"\n"
"                background-image: url(:/icons/icon/circle_70dp_FFFFFF_FILL0_wght400_GRAD0_opsz48.svg);\n"
"                background-repeat: no-repeat;\n"
"                background-position: center;\n"
"                alignment: AlignCenter; /* \u0426\u0435\u043d\u0442\u0440\u0438\u0440\u043e\u0432\u0430\u043d\u0438\u0435 \u0442\u0435\u043a\u0441\u0442\u0430 */\n"
"                qproperty-alignment: AlignCenter; /* \u0414\u043b\u044f PyQt5 */\n"
"\n"
"}\n"
"QPushButton:hover{\n"
"	background-color: rgb(234, 234, 234) ;\n"
"}\n"
"")
        self.frame_5.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_5.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_8 = QVBoxLayout(self.frame_5)
        self.verticalLayout_8.setSpacing(0)
        self.verticalLayout_8.setObjectName(u"verticalLayout_8")
        self.verticalLayout_8.setContentsMargins(0, 0, 0, 0)
        self.D3Button = QPushButton(self.frame_5)
        self.D3Button.setObjectName(u"D3Button")
        self.D3Button.setMinimumSize(QSize(20, 55))
        font2 = QFont()
        font2.setFamilies([u"Verdana"])
        font2.setPointSize(19)
        self.D3Button.setFont(font2)
        self.D3Button.setIconSize(QSize(60, 60))

        self.verticalLayout_8.addWidget(self.D3Button)

        self.A2Button = QPushButton(self.frame_5)
        self.A2Button.setObjectName(u"A2Button")
        self.A2Button.setMinimumSize(QSize(20, 55))
        self.A2Button.setFont(font2)
        self.A2Button.setIconSize(QSize(60, 60))

        self.verticalLayout_8.addWidget(self.A2Button)

        self.E2Button = QPushButton(self.frame_5)
        self.E2Button.setObjectName(u"E2Button")
        self.E2Button.setMinimumSize(QSize(20, 55))
        self.E2Button.setFont(font2)
        self.E2Button.setIconSize(QSize(60, 60))

        self.verticalLayout_8.addWidget(self.E2Button)


        self.horizontalLayout_8.addWidget(self.frame_5, 0, Qt.AlignmentFlag.AlignRight)


        self.horizontalLayout_6.addWidget(self.frame_3)

        self.pushButton_2 = QPushButton(self.frame_2)
        self.pushButton_2.setObjectName(u"pushButton_2")
        self.pushButton_2.setMaximumSize(QSize(220, 16777215))
        icon7 = QIcon()
        icon7.addFile(u":/icons/icon/guitar_tuner.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pushButton_2.setIcon(icon7)
        self.pushButton_2.setIconSize(QSize(350, 350))

        self.horizontalLayout_6.addWidget(self.pushButton_2)

        self.frame_4 = QFrame(self.frame_2)
        self.frame_4.setObjectName(u"frame_4")
        self.frame_4.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_4.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_7 = QHBoxLayout(self.frame_4)
        self.horizontalLayout_7.setSpacing(0)
        self.horizontalLayout_7.setObjectName(u"horizontalLayout_7")
        self.horizontalLayout_7.setContentsMargins(0, 0, 0, 0)
        self.frame_6 = QFrame(self.frame_4)
        self.frame_6.setObjectName(u"frame_6")
        self.frame_6.setMinimumSize(QSize(50, 0))
        self.frame_6.setStyleSheet(u"QPushButton{\n"
"	border-radius: 5px;\n"
"\n"
"                background-image: url(:/icons/icon/circle_70dp_FFFFFF_FILL0_wght400_GRAD0_opsz48.svg);\n"
"                background-repeat: no-repeat;\n"
"                background-position: center;\n"
"                alignment: AlignCenter; /* \u0426\u0435\u043d\u0442\u0440\u0438\u0440\u043e\u0432\u0430\u043d\u0438\u0435 \u0442\u0435\u043a\u0441\u0442\u0430 */\n"
"                qproperty-alignment: AlignCenter; /* \u0414\u043b\u044f PyQt5 */\n"
"\n"
"}\n"
"QPushButton:hover{\n"
"	background-color: rgb(234, 234, 234) ;\n"
"}\n"
"")
        self.frame_6.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_6.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_9 = QVBoxLayout(self.frame_6)
        self.verticalLayout_9.setSpacing(0)
        self.verticalLayout_9.setObjectName(u"verticalLayout_9")
        self.verticalLayout_9.setContentsMargins(0, 0, 0, 0)
        self.G3Button = QPushButton(self.frame_6)
        self.G3Button.setObjectName(u"G3Button")
        self.G3Button.setMinimumSize(QSize(20, 55))
        self.G3Button.setFont(font2)
        self.G3Button.setStyleSheet(u"QPushButton {\n"
"                background-image: url(:/icons/icon/circle_70dp_FFFFFF_FILL0_wght400_GRAD0_opsz48.svg);\n"
"                background-repeat: no-repeat;\n"
"                background-position: center;\n"
"                alignment: AlignCenter; /* \u0426\u0435\u043d\u0442\u0440\u0438\u0440\u043e\u0432\u0430\u043d\u0438\u0435 \u0442\u0435\u043a\u0441\u0442\u0430 */\n"
"                qproperty-alignment: AlignCenter; /* \u0414\u043b\u044f PyQt5 */\n"
"            }")
        self.G3Button.setIconSize(QSize(60, 60))

        self.verticalLayout_9.addWidget(self.G3Button)

        self.B3Button = QPushButton(self.frame_6)
        self.B3Button.setObjectName(u"B3Button")
        self.B3Button.setMinimumSize(QSize(20, 55))
        self.B3Button.setFont(font2)
        self.B3Button.setIconSize(QSize(60, 60))

        self.verticalLayout_9.addWidget(self.B3Button)

        self.E4Button = QPushButton(self.frame_6)
        self.E4Button.setObjectName(u"E4Button")
        self.E4Button.setMinimumSize(QSize(20, 55))
        self.E4Button.setFont(font2)
        self.E4Button.setIconSize(QSize(60, 60))

        self.verticalLayout_9.addWidget(self.E4Button)


        self.horizontalLayout_7.addWidget(self.frame_6, 0, Qt.AlignmentFlag.AlignLeft)


        self.horizontalLayout_6.addWidget(self.frame_4)


        self.verticalLayout_7.addWidget(self.frame_2)

        self.stackedWidget.addWidget(self.tuner_page)
        self.metronom_page = QWidget()
        self.metronom_page.setObjectName(u"metronom_page")
        self.metronom_page.setStyleSheet(u"QFrame{\n"
"border: none;\n"
"\n"
"}")
        self.horizontalLayout_9 = QHBoxLayout(self.metronom_page)
        self.horizontalLayout_9.setSpacing(0)
        self.horizontalLayout_9.setObjectName(u"horizontalLayout_9")
        self.horizontalLayout_9.setContentsMargins(0, 0, 0, 0)
        self.wall_metronom_left = QFrame(self.metronom_page)
        self.wall_metronom_left.setObjectName(u"wall_metronom_left")
        self.wall_metronom_left.setMinimumSize(QSize(250, 0))
        self.wall_metronom_left.setFrameShape(QFrame.Shape.StyledPanel)
        self.wall_metronom_left.setFrameShadow(QFrame.Shadow.Raised)

        self.horizontalLayout_9.addWidget(self.wall_metronom_left, 0, Qt.AlignmentFlag.AlignLeft)

        self.metronom_box = QFrame(self.metronom_page)
        self.metronom_box.setObjectName(u"metronom_box")
        self.metronom_box.setMaximumSize(QSize(400, 16777215))
        self.metronom_box.setStyleSheet(u"QFrame{\n"
"border: none;\n"
"\n"
"}")
        self.metronom_box.setFrameShape(QFrame.Shape.StyledPanel)
        self.metronom_box.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_6 = QVBoxLayout(self.metronom_box)
        self.verticalLayout_6.setSpacing(0)
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.verticalLayout_6.setContentsMargins(0, 0, 0, 0)
        self.BPM_line = QLineEdit(self.metronom_box)
        self.BPM_line.setObjectName(u"BPM_line")
        self.BPM_line.setMinimumSize(QSize(0, 48))
        font3 = QFont()
        font3.setPointSize(22)
        self.BPM_line.setFont(font3)
        self.BPM_line.setStyleSheet(u"border: 1px solid gray; /* \u0423\u0441\u0442\u0430\u043d\u043e\u0432\u043a\u0430 \u0441\u0442\u0430\u043d\u0434\u0430\u0440\u0442\u043d\u043e\u0439 \u0433\u0440\u0430\u043d\u0438\u0446\u044b */\n"
"                border-radius:5px; /* \u0421\u043a\u0440\u0443\u0433\u043b\u0435\u043d\u0438\u0435 \u0443\u0433\u043b\u043e\u0432 (\u043f\u043e \u0436\u0435\u043b\u0430\u043d\u0438\u044e) */")
        self.BPM_line.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_6.addWidget(self.BPM_line)

        self.pushButton_4 = QPushButton(self.metronom_box)
        self.pushButton_4.setObjectName(u"pushButton_4")
        self.pushButton_4.setMinimumSize(QSize(0, 88))
        self.pushButton_4.setStyleSheet(u"QPushButton{\n"
"	border-radius: 5px;\n"
"  text-align: center; /* \u0426\u0435\u043d\u0442\u0440\u0438\u0440\u043e\u0432\u0430\u043d\u0438\u0435 \u0442\u0435\u043a\u0441\u0442\u0430 \u0432 \u0432\u044b\u043f\u0430\u0434\u0430\u044e\u0449\u0435\u043c \u0441\u043f\u0438\u0441\u043a\u0435 */\n"
"				border: 1px solid gray; /* \u0423\u0441\u0442\u0430\u043d\u043e\u0432\u043a\u0430 \u0441\u0442\u0430\u043d\u0434\u0430\u0440\u0442\u043d\u043e\u0439 \u0433\u0440\u0430\u043d\u0438\u0446\u044b */\n"
"                border-radius: 4px; /* \u0421\u043a\u0440\u0443\u0433\u043b\u0435\u043d\u0438\u0435 \u0443\u0433\u043b\u043e\u0432 (\u043f\u043e \u0436\u0435\u043b\u0430\u043d\u0438\u044e) */\n"
"				String-Alignment: Far;\n"
"border-radius:20px\n"
"}\n"
"QPushButton:hover{\n"
"	background-color: rgba (61, 171, 59,0);\n"
"}\n"
"")
        icon8 = QIcon()
        icon8.addFile(u":/icons/icon/metronome_big.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pushButton_4.setIcon(icon8)
        self.pushButton_4.setIconSize(QSize(350, 350))

        self.verticalLayout_6.addWidget(self.pushButton_4)

        self.comboBox = QComboBox(self.metronom_box)
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.setObjectName(u"comboBox")
        self.comboBox.setMinimumSize(QSize(0, 57))
        self.comboBox.setFont(font3)
        self.comboBox.setStyleSheet(u"QComboBox {\n"
"                text-align: center; /* \u0426\u0435\u043d\u0442\u0440\u0438\u0440\u043e\u0432\u0430\u043d\u0438\u0435 \u0442\u0435\u043a\u0441\u0442\u0430 \u0432 \u0432\u044b\u043f\u0430\u0434\u0430\u044e\u0449\u0435\u043c \u0441\u043f\u0438\u0441\u043a\u0435 */\n"
"				border: 1px solid gray; /* \u0423\u0441\u0442\u0430\u043d\u043e\u0432\u043a\u0430 \u0441\u0442\u0430\u043d\u0434\u0430\u0440\u0442\u043d\u043e\u0439 \u0433\u0440\u0430\u043d\u0438\u0446\u044b */\n"
"                border-radius: 4px; /* \u0421\u043a\u0440\u0443\u0433\u043b\u0435\u043d\u0438\u0435 \u0443\u0433\u043b\u043e\u0432 (\u043f\u043e \u0436\u0435\u043b\u0430\u043d\u0438\u044e) */\n"
"				String-Alignment: Far;\n"
" }\n"
" ")

        self.verticalLayout_6.addWidget(self.comboBox)

        self.pushButton_3 = QPushButton(self.metronom_box)
        self.pushButton_3.setObjectName(u"pushButton_3")
        self.pushButton_3.setMinimumSize(QSize(0, 0))
        self.pushButton_3.setMaximumSize(QSize(16777215, 16777215))
        icon9 = QIcon()
        icon9.addFile(u":/icons/icon/play_circle_24dp_E8EAED_FILL0_wght400_GRAD0_opsz24.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pushButton_3.setIcon(icon9)
        self.pushButton_3.setIconSize(QSize(69, 69))

        self.verticalLayout_6.addWidget(self.pushButton_3, 0, Qt.AlignmentFlag.AlignHCenter)


        self.horizontalLayout_9.addWidget(self.metronom_box)

        self.wall_metronom_right = QFrame(self.metronom_page)
        self.wall_metronom_right.setObjectName(u"wall_metronom_right")
        self.wall_metronom_right.setMinimumSize(QSize(250, 0))
        self.wall_metronom_right.setFrameShape(QFrame.Shape.StyledPanel)
        self.wall_metronom_right.setFrameShadow(QFrame.Shadow.Raised)

        self.horizontalLayout_9.addWidget(self.wall_metronom_right, 0, Qt.AlignmentFlag.AlignRight)

        self.stackedWidget.addWidget(self.metronom_page)
        self.material_page = QWidget()
        self.material_page.setObjectName(u"material_page")
        self.material_page.setStyleSheet(u"")
        self.verticalLayout_5 = QVBoxLayout(self.material_page)
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.label_4 = QLabel(self.material_page)
        self.label_4.setObjectName(u"label_4")
        font4 = QFont()
        font4.setFamilies([u"Candara"])
        font4.setPointSize(60)
        font4.setBold(True)
        self.label_4.setFont(font4)
        self.label_4.setStyleSheet(u"background-color:rgb(20, 60, 71);")
        self.label_4.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_5.addWidget(self.label_4, 0, Qt.AlignmentFlag.AlignHCenter|Qt.AlignmentFlag.AlignVCenter)

        self.stackedWidget.addWidget(self.material_page)

        self.verticalLayout_3.addWidget(self.stackedWidget)


        self.horizontalLayout.addWidget(self.center_main_items)

        self.right_side_menu = QFrame(self.main_body)
        self.right_side_menu.setObjectName(u"right_side_menu")
        self.right_side_menu.setMaximumSize(QSize(100, 16777215))
        self.right_side_menu.setStyleSheet(u"")
        self.right_side_menu.setFrameShape(QFrame.Shape.NoFrame)
        self.right_side_menu.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_4 = QVBoxLayout(self.right_side_menu)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.label = QLabel(self.right_side_menu)
        self.label.setObjectName(u"label")

        self.verticalLayout_4.addWidget(self.label)


        self.horizontalLayout.addWidget(self.right_side_menu)


        self.verticalLayout.addWidget(self.main_body)

        self.main_footer = QFrame(self.centralwidget)
        self.main_footer.setObjectName(u"main_footer")
        self.main_footer.setMaximumSize(QSize(16777215, 30))
        self.main_footer.setStyleSheet(u"QFrame{\n"
"	background-color:rgb(71, 88, 51);\n"
"	border-top-color: sold  1px rgb(71, 88, 51);\n"
"\n"
"}")
        self.main_footer.setFrameShape(QFrame.Shape.WinPanel)
        self.main_footer.setFrameShadow(QFrame.Shadow.Raised)

        self.verticalLayout.addWidget(self.main_footer)

        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)

        self.stackedWidget.setCurrentIndex(1)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"tuner", None))
        self.pushButton.setText("")
        self.restoreButton.setText("")
        self.minimizeButton.setText("")
        self.closeButton.setText("")
        self.tuner_button.setText("")
        self.metronom_button.setText("")
        self.material_button.setText("")
        self.pushButton_5.setText(QCoreApplication.translate("MainWindow", u"4", None))
        self.circule_label.setText(QCoreApplication.translate("MainWindow", u"3", None))
        self.label_2.setText(QCoreApplication.translate("MainWindow", u"TEXT", None))
        self.D3Button.setText(QCoreApplication.translate("MainWindow", u"D", None))
        self.A2Button.setText(QCoreApplication.translate("MainWindow", u"A", None))
        self.E2Button.setText(QCoreApplication.translate("MainWindow", u"E", None))
        self.pushButton_2.setText("")
        self.G3Button.setText(QCoreApplication.translate("MainWindow", u"G", None))
        self.B3Button.setText(QCoreApplication.translate("MainWindow", u"B", None))
        self.E4Button.setText(QCoreApplication.translate("MainWindow", u"E", None))
        self.pushButton_4.setText("")
        self.comboBox.setItemText(0, QCoreApplication.translate("MainWindow", u"1/4", None))
        self.comboBox.setItemText(1, QCoreApplication.translate("MainWindow", u"2/4", None))
        self.comboBox.setItemText(2, QCoreApplication.translate("MainWindow", u"3/4", None))
        self.comboBox.setItemText(3, QCoreApplication.translate("MainWindow", u"4/4", None))
        self.comboBox.setItemText(4, QCoreApplication.translate("MainWindow", u"5/4", None))
        self.comboBox.setItemText(5, QCoreApplication.translate("MainWindow", u"7/4", None))
        self.comboBox.setItemText(6, QCoreApplication.translate("MainWindow", u"5/8", None))
        self.comboBox.setItemText(7, QCoreApplication.translate("MainWindow", u"6/8", None))
        self.comboBox.setItemText(8, QCoreApplication.translate("MainWindow", u"7/8", None))
        self.comboBox.setItemText(9, QCoreApplication.translate("MainWindow", u"9/8", None))
        self.comboBox.setItemText(10, QCoreApplication.translate("MainWindow", u"12/8", None))

        self.pushButton_3.setText("")
        self.label_4.setText(QCoreApplication.translate("MainWindow", u"material_page", None))
        self.label.setText(QCoreApplication.translate("MainWindow", u"TextLabel", None))
    # retranslateUi

