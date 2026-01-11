import sys, os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from PySide6.QtWidgets import QApplication, QMainWindow
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile

from pasien import FormPasien
from dokter import FormDokter
from poliklinik import FormPoliklinik
from kunjungan import FormKunjungan

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        loader = QUiLoader()
        file = QFile("form.ui")
        file.open(QFile.ReadOnly)
        self.ui = loader.load(file)
        file.close()

        self.setCentralWidget(self.ui.centralwidget)
        self.setMenuBar(self.ui.menubar)

        self.ui.actionData_Pasien.triggered.connect(self.buka_pasien)
        self.ui.actionData_Dokter.triggered.connect(self.buka_dokter)
        self.ui.actionData_Poliklinik.triggered.connect(self.buka_poliklinik)
        self.ui.actionData_Pendaftaran_Kunjungan_Pasien.triggered.connect(self.buka_kunjungan)

    def buka_pasien(self):
        self.f = FormPasien()
        self.f.exec()

    def buka_dokter(self):
        self.f = FormDokter()
        self.f.exec()

    def buka_poliklinik(self):
        self.f = FormPoliklinik()
        self.f.exec()

    def buka_kunjungan(self):
        self.f = FormKunjungan()
        self.f.exec()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    w = MainWindow()
    w.show()
    sys.exit(app.exec())
