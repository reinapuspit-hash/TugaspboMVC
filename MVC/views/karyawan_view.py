from rich.table import Table
from rich.console import Console
from rich.panel import Panel

console = Console()

class KaryawanView:

    def header(self):
        console.print(Panel("[bold cyan]SISTEM HRD (MVC Version)[/bold cyan]"))

    def tampilkan_daftar(self, data):
        table = Table(title="Data Karyawan", show_lines=True)

        table.add_column("ID")
        table.add_column("Nama")
        table.add_column("Posisi")
        table.add_column("Status")
        table.add_column("Gaji Pokok")
        table.add_column("Tunjangan")
        table.add_column("Gaji Kontrak")
        table.add_column("Total Gaji")

        for d in data:
            idk, nama, posisi, status, gp, tj, gk = d

            if status == "Tetap":
                total = (gp or 0) + (tj or 0)
            else:
                total = gk or 0

            table.add_row(
                idk,
                nama,
                posisi,
                status,
                f"Rp {gp:,}" if gp else "-",
                f"Rp {tj:,}" if tj else "-",
                f"Rp {gk:,}" if gk else "-",
                f"Rp {total:,}"
            )

        console.print(table)

    def pesan(self, message, color="green"):
        console.print(f"[bold {color}]{message}[/bold {color}]")

    def form_input(self):
        console.print(Panel("[bold green]Tambah Karyawan Baru[/bold green]"))
        idk = input("ID Karyawan: ")
        nama = input("Nama Lengkap: ")
        posisi = input("Posisi: ")
        status = input("Status (Tetap/Kontrak): ")

        if status == "Tetap":
            gp = int(input("Gaji Pokok: "))
            tj = int(input("Tunjangan: "))
            gk = None
        else:
            gp = None
            tj = None
            gk = int(input("Gaji Kontrak: "))

        return (idk, nama, posisi, status, gp, tj, gk)
