from PySide6.QtWidgets import QDialog, QMessageBox
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile
from koneksi import koneksi

class FormFrom_Poliklinik(QDialog):
    def __init__(self):
        super().__init__()

        loader = QUiLoader()
        file = QFile("Data_Poliklinik.ui")
        file.open(QFile.ReadOnly)
        self.ui = loader.load(file)
        file.close()

        self.ui.pushButton.clicked.connect(self.simpan)

    def simpan(self):
        db = koneksi()
        cur = db.cursor()

        cur.execute(
            "INSERT INTO poliklinik VALUES (%s,%s)",
            (
                self.ui.lineEdit.text(),
                self.ui.lineEdit_2.text()
            )
        )

        db.commit()
        db.close()
        QMessageBox.information(self, "Info", "Data poliklinik disimpan")
