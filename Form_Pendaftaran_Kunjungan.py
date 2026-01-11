from PySide6.QtWidgets import (
    QWidget, QMessageBox,
    QPushButton, QLineEdit, QLabel,
    QComboBox, QTableView, QDateEdit
)
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile, QDate
from PySide6.QtGui import QStandardItemModel, QStandardItem


class Form_Pendaftaran_Kunjungan(QWidget):
    def __init__(self):
        super().__init__()

        # ===== LOAD UI =====
        loader = QUiLoader()
        file = QFile("Data_Pendaftaran_KunjunganPasien.ui")
        file.open(QFile.ReadOnly)
        self.ui = loader.load(file, self)
        file.close()

        # ===== AMBIL KOMPONEN (NAMA DEFAULT QT CREATOR) =====
        self.txtCari = self.ui.findChild(QLineEdit, "lineEdit")
        self.btnCari = self.ui.findChild(QPushButton, "pushButton")

        self.lblNama = self.ui.findChild(QLabel, "label_3")
        self.lblTglLahir = self.ui.findChild(QLabel, "label_4")

        self.dateDaftar = self.ui.findChild(QDateEdit, "dateEdit")
        self.cmbPoli = self.ui.findChild(QComboBox, "comboBox")
        self.cmbDokter = self.ui.findChild(QComboBox, "comboBox_2")

        self.btnDaftar = self.ui.findChild(QPushButton, "pushButton_2")

        self.tableView = self.ui.findChild(QTableView, "tableView")

        self.dateFrom = self.ui.findChild(QDateEdit, "dateEdit_2")
        self.dateTo = self.ui.findChild(QDateEdit, "dateEdit_3")
        self.btnCetak = self.ui.findChild(QPushButton, "pushButton_3")

        # ===== DEFAULT VALUE =====
        self.dateDaftar.setDate(QDate.currentDate())

        # ===== ISI COMBO (DUMMY) =====
        if self.cmbPoli.count() == 0:
            self.cmbPoli.addItems([
                "Poli Umum",
                "Poli Gigi",
                "Poli Anak"
            ])

        if self.cmbDokter.count() == 0:
            self.cmbDokter.addItems([
                "Dr. Andi",
                "Dr. Budi",
                "Dr. Sari"
            ])

        # ===== MODEL TABLE =====
        self.model = QStandardItemModel(0, 5)
        self.model.setHorizontalHeaderLabels([
            "No Kunjungan",
            "Tanggal",
            "No RM",
            "Nama Pasien",
            "Poliklinik"
        ])
        self.tableView.setModel(self.model)

        # ===== CONNECT SIGNAL =====
        self.btnCari.clicked.connect(self.cari_pasien)
        self.btnDaftar.clicked.connect(self.daftar_kunjungan)
        self.btnCetak.clicked.connect(self.cetak_laporan)

    # ===== METHOD =====
    def cari_pasien(self):
        if not self.txtCari.text():
            QMessageBox.warning(self, "Error", "Masukkan No RM atau Nama Pasien")
            return

        # ===== DATA DUMMY =====
        self.lblNama.setText("Ahmad Fauzi")
        self.lblTglLahir.setText("12/03/2000")

    def daftar_kunjungan(self):
        if self.lblNama.text() == "-":
            QMessageBox.warning(self, "Error", "Pasien belum dipilih")
            return

        row = [
            QStandardItem(str(self.model.rowCount() + 1)),
            QStandardItem(self.dateDaftar.text()),
            QStandardItem(self.txtCari.text()),
            QStandardItem(self.lblNama.text()),
            QStandardItem(self.cmbPoli.currentText())
        ]
        self.model.appendRow(row)

        QMessageBox.information(self, "Sukses", "Kunjungan berhasil didaftarkan")

    def cetak_laporan(self):
        QMessageBox.information(
            self,
            "Laporan",
            "Laporan pendaftaran berhasil dicetak"
        )
