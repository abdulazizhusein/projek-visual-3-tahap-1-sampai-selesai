from PySide6.QtWidgets import QDialog, QMessageBox
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile
from koneksi import koneksi

class FormKunjungan(QDialog):
    def __init__(self):
        super().__init__()

        loader = QUiLoader()
        file = QFile("Pendaftaran_KunjunganPasien.ui")
        file.open(QFile.ReadOnly)
        self.ui = loader.load(file)
        file.close()

        self.ui.pushButton_2.clicked.connect(self.daftar)

    def daftar(self):
        db = koneksi()
        cur = db.cursor()

        cur.execute("""
            INSERT INTO kunjungan
            (tanggal, poliklinik, dokter)
            VALUES (%s,%s,%s)
        """, (
            self.ui.dateEdit.date().toString("yyyy-MM-dd"),
            self.ui.comboBox.currentText(),
            self.ui.comboBox_2.currentText()
        ))

        db.commit()
        db.close()
        QMessageBox.information(self, "Info", "Kunjungan berhasil")
