import sqlite3

class KaryawanModel:
    def __init__(self, db_name="hrd.db"):
        self.conn = sqlite3.connect(db_name)
        self.cursor = self.conn.cursor()

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS karyawan (
            id_karyawan TEXT PRIMARY KEY,
            nama_lengkap TEXT NOT NULL,
            posisi TEXT NOT NULL,
            status TEXT NOT NULL,
            gaji_pokok INTEGER,
            tunjangan INTEGER,
            gaji_kontrak INTEGER
        )
        """)
        self.conn.commit()

    def tambah(self, data):
        query = """
        INSERT INTO karyawan VALUES (?, ?, ?, ?, ?, ?, ?)
        """
        self.cursor.execute(query, data)
        self.conn.commit()

    def lihat_semua(self):
        self.cursor.execute("SELECT * FROM karyawan")
        return self.cursor.fetchall()

    def cari(self, id_karyawan):
        self.cursor.execute("SELECT * FROM karyawan WHERE id_karyawan=?", (id_karyawan,))
        return self.cursor.fetchone()

    def update(self, data):
        query = """
        UPDATE karyawan SET 
            nama_lengkap=?, posisi=?, status=?, 
            gaji_pokok=?, tunjangan=?, gaji_kontrak=?
        WHERE id_karyawan=?
        """
        self.cursor.execute(query, data)
        self.conn.commit()

    def hapus(self, id_karyawan):
        self.cursor.execute("DELETE FROM karyawan WHERE id_karyawan=?", (id_karyawan,))
        self.conn.commit()
