from PySide6.QtWidgets import QDialog, QMessageBox
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile
from koneksi import koneksi

class FormDokter(QDialog):
    def __init__(self):
        super().__init__()

        loader = QUiLoader()
        file = QFile("Data_Dokter.ui")
        file.open(QFile.ReadOnly)
        self.ui = loader.load(file)
        file.close()

        self.ui.pushButton.clicked.connect(self.simpan)

    def simpan(self):
        db = koneksi()
        cur = db.cursor()

        cur.execute(
            "INSERT INTO dokter VALUES (%s,%s,%s)",
            (
                self.ui.lineEdit.text(),
                self.ui.lineEdit_2.text(),
                self.ui.comboBox.currentText()
            )
        )

        db.commit()
        db.close()
        QMessageBox.information(self, "Info", "Data dokter disimpan")
