from PySide6.QtSql import QSqlDatabase
from PySide6.QtWidgets import QMessageBox

def koneksi():
    if QSqlDatabase.contains("qt_sql_default_connection"):
        db = QSqlDatabase.database()
    else:
        db = QSqlDatabase.addDatabase("QSQLITE")
        db.setDatabaseName("rekam_medis.db")

    if not db.open():
        QMessageBox.critical(None, "Error", "Gagal membuka database")
        return False

    return True
