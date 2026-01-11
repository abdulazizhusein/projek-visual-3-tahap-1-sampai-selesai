from PySide6.QtWidgets import QDialog, QVBoxLayout, QMessageBox, QPushButton
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile
from PySide6.QtSql import QSqlQuery
from PySide6.QtPrintSupport import QPrinter, QPrintDialog
from PySide6.QtGui import QTextDocument
from koneksi import koneksi

class FormDokter(QDialog):
    def __init__(self):
        super().__init__()

        loader = QUiLoader()
        file = QFile("Data_Dokter.ui")
        file.open(QFile.ReadOnly)
        self.ui = loader.load(file)
        file.close()

        QVBoxLayout(self).addWidget(self.ui)
        if not koneksi():
            return

        self.id_dokter = None

        for b in self.ui.findChildren(QPushButton):
            t = b.text().lower()
            if "tambah" in t: b.clicked.connect(self.tambah)
            elif "cari" in t: b.clicked.connect(self.cari)
            elif "simpan" in t: b.clicked.connect(self.simpan)
            elif "edit" in t: b.clicked.connect(self.edit)
            elif "hapus" in t: b.clicked.connect(self.hapus)
            elif "batal" in t: b.clicked.connect(self.batal)
            elif "cetak" in t: b.clicked.connect(self.cetak)

    def tambah(self):
        self.id_dokter = None
        self.batal()

    def cari(self):
        nama = self.ui.lineEdit.text()
        q = QSqlQuery()
        q.prepare("SELECT id_dokter, spesialis FROM dokter WHERE nama_dokter=?")
        q.addBindValue(nama)
        q.exec()
        if q.next():
            self.id_dokter = q.value(0)
            self.ui.lineEdit_2.setText(q.value(1))
        else:
            QMessageBox.information(self, "Info", "Data tidak ditemukan")

    def simpan(self):
        nama = self.ui.lineEdit.text()
        sp = self.ui.lineEdit_2.text()
        q = QSqlQuery()
        if self.id_dokter is None:
            q.prepare("INSERT INTO dokter VALUES (NULL, ?, ?)")
            q.addBindValue(nama)
            q.addBindValue(sp)
        else:
            q.prepare("UPDATE dokter SET nama_dokter=?, spesialis=? WHERE id_dokter=?")
            q.addBindValue(nama)
            q.addBindValue(sp)
            q.addBindValue(self.id_dokter)
        if q.exec():
            QMessageBox.information(self, "Sukses", "Data tersimpan")
            self.batal()

    def edit(self):
        QMessageBox.information(self, "Info", "Ubah data lalu klik Simpan")

    def hapus(self):
        q = QSqlQuery()
        q.prepare("DELETE FROM dokter WHERE id_dokter=?")
        q.addBindValue(self.id_dokter)
        if q.exec():
            QMessageBox.information(self, "Sukses", "Data dihapus")
            self.batal()

    def batal(self):
        self.ui.lineEdit.clear()
        self.ui.lineEdit_2.clear()
        self.id_dokter = None

    def cetak(self):
        q = QSqlQuery("SELECT nama_dokter, spesialis FROM dokter")
        html = "<h3>Data Dokter</h3><table border=1><tr><th>Nama</th><th>Spesialis</th></tr>"
        while q.next():
            html += f"<tr><td>{q.value(0)}</td><td>{q.value(1)}</td></tr>"
        html += "</table>"
        doc = QTextDocument(html)
        printer = QPrinter()
        if QPrintDialog(printer, self).exec():
            doc.print(printer)
