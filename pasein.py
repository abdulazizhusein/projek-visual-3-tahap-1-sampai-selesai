from PySide6.QtWidgets import QDialog, QMessageBox
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile
from PySide6.QtSql import QSqlDatabase, QSqlTableModel
from koneksi_db import koneksi

class FormPasien(QDialog):
    def __init__(self):
        super().__init__()

        loader = QUiLoader()
        file = QFile("Data_Pasien.ui")
        file.open(QFile.ReadOnly)
        self.ui = loader.load(file)
        file.close()

        self.koneksi_qt()
        self.load_table()

        # tombol
        self.ui.pushButton.clicked.connect(self.tambah)
        self.ui.pushButton_2.clicked.connect(self.hapus)
        self.ui.pushButton_3.clicked.connect(self.edit)
        self.ui.lineEdit_3.textChanged.connect(self.cari)

    # ================= DATABASE QT =================
    def koneksi_qt(self):
        self.db = QSqlDatabase.addDatabase("QMYSQL")
        self.db.setHostName("localhost")
        self.db.setDatabaseName("rekam_medis")
        self.db.setUserName("root")
        self.db.setPassword("")
        self.db.open()

    # ================= LOAD TABLE =================
    def load_table(self):
        self.model = QSqlTableModel(self, self.db)
        self.model.setTable("pasien")
        self.model.select()
        self.ui.tableView.setModel(self.model)

    # ================= TAMBAH =================
    def tambah(self):
        db = koneksi()
        cur = db.cursor()

        cur.execute("""
            INSERT INTO pasien VALUES (%s,%s,%s,%s)
        """, (
            self.ui.lineEdit.text(),
            self.ui.lineEdit_2.text(),
            self.ui.dateEdit.date().toString("yyyy-MM-dd"),
            self.ui.textEdit.toPlainText()
        ))

        db.commit()
        db.close()
        self.load_table()
        QMessageBox.information(self, "Info", "Data berhasil ditambahkan")

    # ================= HAPUS =================
    def hapus(self):
        no_rm = self.ui.lineEdit.text()
        db = koneksi()
        cur = db.cursor()

        cur.execute("DELETE FROM pasien WHERE no_rm=%s", (no_rm,))
        db.commit()
        db.close()

        self.load_table()
        QMessageBox.information(self, "Info", "Data berhasil dihapus")

    # ================= EDIT =================
    def edit(self):
        db = koneksi()
        cur = db.cursor()

        cur.execute("""
            UPDATE pasien SET
            nama=%s, tgl_lahir=%s, alamat=%s
            WHERE no_rm=%s
        """, (
            self.ui.lineEdit_2.text(),
            self.ui.dateEdit.date().toString("yyyy-MM-dd"),
            self.ui.textEdit.toPlainText(),
            self.ui.lineEdit.text()
        ))

        db.commit()
        db.close()
        self.load_table()
        QMessageBox.information(self, "Info", "Data berhasil diubah")

    # ================= CARI =================
    def cari(self, text):
        self.model.setFilter(
            f"no_rm LIKE '%{text}%' OR nama LIKE '%{text}%'"
        )
        self.model.select()
