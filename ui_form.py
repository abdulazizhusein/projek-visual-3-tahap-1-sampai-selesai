# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'form.ui'
##
## Created by: Qt User Interface Compiler version 6.10.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient,
    QIcon, QImage, QKeySequence, QLinearGradient,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform)
from PySide6.QtWidgets import (QApplication, QMainWindow, QMenu, QMenuBar,
    QSizePolicy, QStatusBar, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(800, 600)
        self.actionData_Pasien = QAction(MainWindow)
        self.actionData_Pasien.setObjectName(u"actionData_Pasien")
        self.actionData_Dokter = QAction(MainWindow)
        self.actionData_Dokter.setObjectName(u"actionData_Dokter")
        self.actionData_Poliklinik = QAction(MainWindow)
        self.actionData_Poliklinik.setObjectName(u"actionData_Poliklinik")
        self.actionData_Pendaftaran_Kunjungan_Pasien = QAction(MainWindow)
        self.actionData_Pendaftaran_Kunjungan_Pasien.setObjectName(u"actionData_Pendaftaran_Kunjungan_Pasien")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 800, 25))
        self.menuMENU = QMenu(self.menubar)
        self.menuMENU.setObjectName(u"menuMENU")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.menubar.addAction(self.menuMENU.menuAction())
        self.menuMENU.addAction(self.actionData_Pasien)
        self.menuMENU.addAction(self.actionData_Dokter)
        self.menuMENU.addAction(self.actionData_Poliklinik)
        self.menuMENU.addAction(self.actionData_Pendaftaran_Kunjungan_Pasien)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.actionData_Pasien.setText(QCoreApplication.translate("MainWindow", u"Data Pasien", None))
        self.actionData_Dokter.setText(QCoreApplication.translate("MainWindow", u"Data Dokter", None))
        self.actionData_Poliklinik.setText(QCoreApplication.translate("MainWindow", u"Data Poliklinik", None))
        self.actionData_Pendaftaran_Kunjungan_Pasien.setText(QCoreApplication.translate("MainWindow", u"Data Pendaftaran / Kunjungan Pasien", None))
        self.menuMENU.setTitle(QCoreApplication.translate("MainWindow", u"MENU", None))
    # retranslateUi

