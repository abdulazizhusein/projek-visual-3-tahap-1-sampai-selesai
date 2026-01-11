from PySide6.QtWidgets import QDialog, QMessageBox
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile
from koneksi import koneksi

class FormForm_pasien(QDialog):
    def __init__(self):
        super().__init__()

        loader = QUiLoader()
        file = QFile("Data_Pasien.ui")
        file.open(QFile.ReadOnly)
        self.ui = loader.load(file)
        file.close()

        self.ui.pushButton.clicked.connect(self.tambah)

    def tambah(self):
        db = koneksi()
        cur = db.cursor()

        cur.execute("""
            INSERT INTO pasien
            VALUES (%s,%s,%s,%s)
        """, (
            self.ui.lineEdit.text(),
            self.ui.lineEdit_2.text(),
            self.ui.dateEdit.date().toString("yyyy-MM-dd"),
            self.ui.textEdit.toPlainText()
        ))

        db.commit()
        db.close()
        QMessageBox.information(self, "Info", "Data pasien tersimpan")
