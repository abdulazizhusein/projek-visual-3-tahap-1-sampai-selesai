from PySide6.QtWidgets import QDialog, QVBoxLayout, QMessageBox, QPushButton
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile
from PySide6.QtSql import QSqlQuery
from PySide6.QtPrintSupport import QPrinter, QPrintDialog
from PySide6.QtGui import QTextDocument
from koneksi import koneksi

class FormKunjungan(QDialog):
    def __init__(self):
        super().__init__()

        loader = QUiLoader()
        file = QFile("Pendaftaran_KunjunganPasien.ui")
        file.open(QFile.ReadOnly)
        self.ui = loader.load(file)
        file.close()

        QVBoxLayout(self).addWidget(self.ui)
        koneksi()
        self.id_kunjungan = None

        for b in self.ui.findChildren(QPushButton):
            t = b.text().lower()
            if "tambah" in t: b.clicked.connect(self.tambah)
            elif "cari" in t: b.clicked.connect(self.cari)
            elif "simpan" in t: b.clicked.connect(self.simpan)
            elif "hapus" in t: b.clicked.connect(self.hapus)
            elif "batal" in t: b.clicked.connect(self.batal)
            elif "cetak" in t: b.clicked.connect(self.cetak)

    def tambah(self):
        self.id_kunjungan = None
        self.batal()

    def cari(self):
        q = QSqlQuery()
        q.prepare("SELECT id_kunjungan, keluhan FROM kunjungan WHERE nama_pasien=?")
        q.addBindValue(self.ui.lineEdit.text())
        q.exec()
        if q.next():
            self.id_kunjungan = q.value(0)
            self.ui.lineEdit_2.setText(q.value(1))

    def simpan(self):
        q = QSqlQuery()
        if self.id_kunjungan is None:
            q.prepare("INSERT INTO kunjungan VALUES (NULL, ?, ?)")
            q.addBindValue(self.ui.lineEdit.text())
            q.addBindValue(self.ui.lineEdit_2.text())
        else:
            q.prepare("UPDATE kunjungan SET nama_pasien=?, keluhan=? WHERE id_kunjungan=?")
            q.addBindValue(self.ui.lineEdit.text())
            q.addBindValue(self.ui.lineEdit_2.text())
            q.addBindValue(self.id_kunjungan)
        if q.exec():
            QMessageBox.information(self, "Sukses", "Data tersimpan")
            self.batal()

    def hapus(self):
        q = QSqlQuery()
        q.prepare("DELETE FROM kunjungan WHERE id_kunjungan=?")
        q.addBindValue(self.id_kunjungan)
        if q.exec():
            QMessageBox.information(self, "Sukses", "Data dihapus")
            self.batal()

    def batal(self):
        self.ui.lineEdit.clear()
        self.ui.lineEdit_2.clear()
        self.id_kunjungan = None

    def cetak(self):
        q = QSqlQuery("SELECT nama_pasien, keluhan FROM kunjungan")
        html = "<h3>Data Kunjungan</h3><table border=1>"
        while q.next():
            html += f"<tr><td>{q.value(0)}</td><td>{q.value(1)}</td></tr>"
        html += "</table>"
        doc = QTextDocument(html)
        printer = QPrinter()
        if QPrintDialog(printer, self).exec():
            doc.print(printer)
