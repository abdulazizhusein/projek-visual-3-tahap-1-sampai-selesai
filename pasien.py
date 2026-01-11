from PySide6.QtWidgets import (
    QDialog, QVBoxLayout, QMessageBox, QPushButton
)
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile
from PySide6.QtSql import QSqlQuery, QSqlDatabase
from PySide6.QtPrintSupport import QPrinter, QPrintDialog
from PySide6.QtGui import QTextDocument

# Asumsi file koneksi.py memiliki fungsi koneksi() yang mengembalikan objek QSqlDatabase
# atau membuat koneksi global
from koneksi import koneksi


class FormPasien(QDialog):
    def __init__(self):
        super().__init__()

        # 1. Muat UI dari file Data_Pasien.ui
        loader = QUiLoader()
        file = QFile("Data_Pasien.ui")
        # Pastikan file terbuka sebelum load
        if not file.open(QFile.ReadOnly):
            QMessageBox.critical(self, "Error", "Gagal memuat file UI: Data_Pasien.ui")
            return

        self.ui = loader.load(file)
        file.close()

        # Atur layout utama dialog
        self.setLayout(QVBoxLayout())
        self.layout().addWidget(self.ui)

        # Cek koneksi
        if not koneksi():
            QMessageBox.critical(self, "Koneksi Gagal", "Koneksi database tidak berhasil!")
            return

        self.id_pasien = None

        # 2. HUBUNGKAN TOMBOL SESUAI UI
        for btn in self.ui.findChildren(QPushButton):
            t = btn.text().lower()

            # Menggunakan 'in t' agar lebih fleksibel terhadap penamaan tombol
            if "tambah" in t or "baru" in t:
                btn.clicked.connect(self.tambah)
            elif "cari" in t or "search" in t:
                btn.clicked.connect(self.cari)
            elif "simpan" in t or "save" in t:
                btn.clicked.connect(self.simpan)
            elif "edit" in t or "ubah" in t:
                btn.clicked.connect(self.edit)
            elif "hapus" in t or "delete" in t:
                btn.clicked.connect(self.hapus)
            elif "batal" in t or "clear" in t:
                btn.clicked.connect(self.batal)
            elif "cetak" in t or "print" in t:
                btn.clicked.connect(self.cetak)

    # ===== LOGIKA UNTUK FUNGSI TOMBOL =====

    def get_data_from_ui(self):
        """Mengambil data dari line edit UI dengan nama yang diasumsikan:
           Nama -> lineEdit
           Alamat -> lineEdit_2
           Telp -> lineEdit_3
        """
        nama = self.ui.lineEdit.text().strip()
        alamat = self.ui.lineEdit_2.text().strip()
        telp = self.ui.lineEdit_3.text().strip()
        return nama, alamat, telp



    def tampil_data_di_tabel(self):
        """Membaca semua data dari DB dan mengisi QTableWidget."""

        # 1. Mendapatkan objek QTableWidget (Asumsi nama objectName di UI adalah 'tableWidget')
        self.table_widget = self.ui.findChild(QTableWidget, 'tableWidget')

        # Jika tableWidget tidak ditemukan, hentikan
        if not self.table_widget:
            QMessageBox.critical(self, "Error UI", "QTableWidget dengan nama 'tableWidget' tidak ditemukan di UI.")
            return

            q = QSqlQuery("SELECT id_pasien, nama_pasien, alamat, no_telp FROM pasien ORDER BY nama_pasien ASC")

        # Cek jumlah kolom yang diharapkan di tabel UI Anda
        if self.table_widget.columnCount() < 4:
            # Atur kolom jika belum diatur di Qt Designer
            self.table_widget.setColumnCount(4)
            self.table_widget.setHorizontalHeaderLabels(["ID Pasien", "Nama Pasien", "Alamat", "No. Telepon"])

        # Reset baris
        self.table_widget.setRowCount(0)
        row_num = 0

        while q.next():
            self.table_widget.insertRow(row_num)

            # Isi kolom dengan data
            self.table_widget.setItem(row_num, 0, QTableWidgetItem(str(q.value(0)))) # ID
            self.table_widget.setItem(row_num, 1, QTableWidgetItem(q.value(1)))     # Nama
            self.table_widget.setItem(row_num, 2, QTableWidgetItem(q.value(2)))     # Alamat
            self.table_widget.setItem(row_num, 3, QTableWidgetItem(q.value(3)))     # Telp

            row_num += 1

        self.table_widget.resizeColumnsToContents()

        # Opsional: Sambungkan klik tabel ke fungsi edit agar data tampil di form
        self.table_widget.cellClicked.connect(self.muat_data_ke_form_dari_tabel)
    def tambah(self):
        """Merupakan reset form untuk input data baru."""
        self.id_pasien = None
        self.batal()
        QMessageBox.information(self, "Info", "Form siap untuk data Pasien BARU.")


    def cari(self):
        """Mencari data berdasarkan Nama Pasien dan mengisi form."""
        nama_cari = self.ui.lineEdit.text().strip()

        if not nama_cari:
            QMessageBox.warning(self.ui, "Peringatan", "Masukkan Nama Pasien yang ingin dicari!")
            return

        q = QSqlQuery()
        # Mengambil semua field, termasuk nama dan ID, untuk keperluan edit/hapus
        q.prepare("""
            SELECT id_pasien, nama_pasien, alamat, no_telp
            FROM pasien
            WHERE nama_pasien LIKE ?
        """)
        # Menggunakan LIKE %...% agar pencarian lebih fleksibel
        q.addBindValue(f"%{nama_cari}%")
        q.exec()

        if q.next():
            # Mengisi form dengan data yang ditemukan
            self.id_pasien = q.value(0)
            self.ui.lineEdit.setText(q.value(1))  # Nama Pasien
            self.ui.lineEdit_2.setText(q.value(2)) # Alamat
            self.ui.lineEdit_3.setText(q.value(3)) # No Telp
            QMessageBox.information(self.ui, "Sukses", f"Data '{q.value(1)}' ditemukan.")
        else:
            self.batal()
            self.ui.lineEdit.setText(nama_cari) # Biarkan nama yang dicari tetap di field
            QMessageBox.information(self.ui, "Info", "Data tidak ditemukan. Silakan input data baru.")

    def simpan(self):
        """Menyimpan (INSERT) data baru atau memperbarui (UPDATE) data lama."""
        nama, alamat, telp = self.get_data_from_ui()

        # Validasi wajib isi
        if not nama or not alamat or not telp:
            QMessageBox.warning(self.ui, "Peringatan", "Semua kolom (Nama, Alamat, Telp) wajib diisi!")
            return

        q = QSqlQuery()
        if self.id_pasien is None:
            # Operasi INSERT (Data Baru)
            q.prepare("""
                INSERT INTO pasien (nama_pasien, alamat, no_telp)
                VALUES (?, ?, ?)
            """)
            q.addBindValue(nama)
            q.addBindValue(alamat)
            q.addBindValue(telp)
        else:
            # Operasi UPDATE (Edit Data Lama)
            q.prepare("""
                UPDATE pasien
                SET nama_pasien=?, alamat=?, no_telp=?
                WHERE id_pasien=?
            """)
            q.addBindValue(nama)
            q.addBindValue(alamat)
            q.addBindValue(telp)
            q.addBindValue(self.id_pasien)

        if q.exec():
            QMessageBox.information(self.ui, "Sukses", "Data Pasien berhasil tersimpan/diperbarui.")
            self.batal()
        else:
            QMessageBox.critical(self.ui, "Error", f"Gagal menyimpan data: {q.lastError().text()}")


    def edit(self):
        """Memberi informasi kepada pengguna tentang alur pengeditan."""
        if not self.id_pasien:
            QMessageBox.warning(self.ui, "Info", "Silakan cari data pasien terlebih dahulu sebelum melakukan pengeditan.")
            return

        QMessageBox.information(
            self.ui,
            "Mode Edit",
            "Data siap untuk diubah. Setelah selesai, klik tombol **SIMPAN** untuk memperbarui database."
        )

    def hapus(self):
        """Menghapus data pasien yang sedang aktif/dicari."""
        if not self.id_pasien:
            QMessageBox.warning(self.ui, "Peringatan", "Cari data pasien yang akan dihapus terlebih dahulu.")
            return

        konfirmasi = QMessageBox.question(
            self.ui,
            "Konfirmasi Hapus",
            f"Anda yakin ingin menghapus data pasien ID: {self.id_pasien}?",
            QMessageBox.Yes | QMessageBox.No
        )

        if konfirmasi == QMessageBox.Yes:
            q = QSqlQuery()
            q.prepare("DELETE FROM pasien WHERE id_pasien=?")
            q.addBindValue(self.id_pasien)

            if q.exec():
                QMessageBox.information(self.ui, "Sukses", "Data berhasil dihapus.")
                self.batal()
            else:
                QMessageBox.critical(self.ui, "Error", f"Gagal menghapus data: {q.lastError().text()}")

    def batal(self):
        """Membersihkan semua field input dan mereset ID pasien."""
        self.ui.lineEdit.clear()
        self.ui.lineEdit_2.clear()
        self.ui.lineEdit_3.clear()
        self.id_pasien = None

    def cetak(self):
        """Membuat laporan sederhana dalam format HTML dan mencetaknya."""
        q = QSqlQuery("SELECT nama_pasien, alamat, no_telp FROM pasien ORDER BY nama_pasien ASC")

        # 1. Bangun Konten HTML
        html = "<h2>Laporan Data Pasien</h2>"
        html += "<table border='1' width='100%' cellpadding='5'>"
        html += "<tr style='background-color:#f2f2f2;'><th>Nama Pasien</th><th>Alamat</th><th>No. Telepon</th></tr>"

        while q.next():
            # Pastikan data diambil dengan aman
            nama = q.value(0) if q.value(0) is not None else ""
            alamat = q.value(1) if q.value(1) is not None else ""
            telp = q.value(2) if q.value(2) is not None else ""
            html += f"<tr><td>{nama}</td><td>{alamat}</td><td>{telp}</td></tr>"

        html += "</table>"

        # 2. Siapkan Dokumen dan Printer
        doc = QTextDocument()
        doc.setHtml(html)

        printer = QPrinter()

        # Tampilkan Dialog Cetak
        # Jika pengguna mengklik OK (True) pada dialog cetak, lanjutkan proses print
        dialog = QPrintDialog(printer, self)
        if dialog.exec() == QPrintDialog.Accepted:
            doc.print(printer)
        else:
            QMessageBox.warning(self.ui, "Cetak Dibatalkan", "Proses pencetakan dibatalkan oleh pengguna.")
