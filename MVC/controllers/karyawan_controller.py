from rich.prompt import Prompt
from rich.console import Console

console = Console()

class KaryawanController:
    def __init__(self, model, view):
        self.model = model
        self.view = view

    def menu(self):
        while True:
            self.view.header()
            console.print("1. Lihat Semua Karyawan")
            console.print("2. Tambah Karyawan")
            console.print("3. Update Karyawan")
            console.print("4. Hapus Karyawan")
            console.print("5. Keluar")

            pilih = Prompt.ask("Pilih menu", choices=["1", "2", "3", "4", "5"])

            if pilih == "1":
                data = self.model.lihat_semua()
                self.view.tampilkan_daftar(data)

            elif pilih == "2":
                data = self.view.form_input()
                self.model.tambah(data)
                self.view.pesan("Karyawan berhasil ditambahkan!")

            elif pilih == "3":
                idk = input("Masukkan ID karyawan: ")
                data_lama = self.model.cari(idk)

                if not data_lama:
                    self.view.pesan("Karyawan tidak ditemukan!", "red")
                    continue

                nama = input(f"Nama ({data_lama[1]}): ") or data_lama[1]
                posisi = input(f"Posisi ({data_lama[2]}): ") or data_lama[2]
                status = input(f"Status ({data_lama[3]}): ") or data_lama[3]

                if status == "Tetap":
                    gp = int(input(f"Gaji Pokok ({data_lama[4]}): ") or data_lama[4])
                    tj = int(input(f"Tunjangan ({data_lama[5]}): ") or data_lama[5])
                    gk = None
                else:
                    gp = None
                    tj = None
                    gk = int(input(f"Gaji Kontrak ({data_lama[6]}): ") or data_lama[6])

                data_update = (nama, posisi, status, gp, tj, gk, idk)
                self.model.update(data_update)
                self.view.pesan("Data berhasil diperbarui!")

            elif pilih == "4":
                idk = input("Masukkan ID untuk dihapus: ")
                if not self.model.cari(idk):
                    self.view.pesan("ID tidak ditemukan!", "red")
                    continue

                self.model.hapus(idk)
                self.view.pesan("Data berhasil dihapus!", "red")

            elif pilih == "5":
                self.view.pesan("Keluar dari sistem...", "yellow")
                break
