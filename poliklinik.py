from PySide6.QtWidgets import QDialog, QVBoxLayout, QMessageBox, QPushButton
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile
from PySide6.QtSql import QSqlQuery
from PySide6.QtPrintSupport import QPrinter, QPrintDialog
from PySide6.QtGui import QTextDocument
from koneksi import koneksi

class FormPoliklinik(QDialog):
    def __init__(self):
        super().__init__()

        loader = QUiLoader()
        file = QFile("Data_Poliklinik.ui")
        file.open(QFile.ReadOnly)
        self.ui = loader.load(file)
        file.close()

        QVBoxLayout(self).addWidget(self.ui)
        koneksi()
        self.id_poli = None

        for b in self.ui.findChildren(QPushButton):
            t = b.text().lower()
            if "tambah" in t: b.clicked.connect(self.tambah)
            elif "cari" in t: b.clicked.connect(self.cari)
            elif "simpan" in t: b.clicked.connect(self.simpan)
            elif "hapus" in t: b.clicked.connect(self.hapus)
            elif "batal" in t: b.clicked.connect(self.batal)
            elif "cetak" in t: b.clicked.connect(self.cetak)

    def tambah(self):
        self.id_poli = None
        self.batal()

    def cari(self):
        q = QSqlQuery()
        q.prepare("SELECT id_poli FROM poliklinik WHERE nama_poli=?")
        q.addBindValue(self.ui.lineEdit.text())
        q.exec()
        if q.next():
            self.id_poli = q.value(0)

    def simpan(self):
        q = QSqlQuery()
        if self.id_poli is None:
            q.prepare("INSERT INTO poliklinik VALUES (NULL, ?)")
            q.addBindValue(self.ui.lineEdit.text())
        else:
            q.prepare("UPDATE poliklinik SET nama_poli=? WHERE id_poli=?")
            q.addBindValue(self.ui.lineEdit.text())
            q.addBindValue(self.id_poli)
        if q.exec():
            QMessageBox.information(self, "Sukses", "Data tersimpan")
            self.batal()

    def hapus(self):
        q = QSqlQuery()
        q.prepare("DELETE FROM poliklinik WHERE id_poli=?")
        q.addBindValue(self.id_poli)
        if q.exec():
            QMessageBox.information(self, "Sukses", "Data dihapus")
            self.batal()

    def batal(self):
        self.ui.lineEdit.clear()
        self.id_poli = None

    def cetak(self):
        q = QSqlQuery("SELECT nama_poli FROM poliklinik")
        html = "<h3>Data Poliklinik</h3><table border=1>"
        while q.next():
            html += f"<tr><td>{q.value(0)}</td></tr>"
        html += "</table>"
        doc = QTextDocument(html)
        printer = QPrinter()
        if QPrintDialog(printer, self).exec():
            doc.print(printer)
