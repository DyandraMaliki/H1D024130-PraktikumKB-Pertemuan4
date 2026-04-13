import tkinter as tk
from tkinter import messagebox

BATAS_MIN = 35.0

# =========================
# KNOWLEDGE BASE
# =========================
def init_pengetahuan():
    return {
        "Kerusakan RAM": {
            "gejala": [
                "Beep berulang saat dinyalakan",
                "Sering blue screen",
                "Layar hitam tapi CPU hidup"
            ],
            "solusi": "Bersihkan RAM dan pasang ulang, atau ganti jika rusak."
        },
        "PSU Bermasalah": {
            "gejala": [
                "Komputer mati mendadak",
                "Restart sendiri",
                "Bau terbakar dari CPU"
            ],
            "solusi": "Periksa power supply dan ganti jika perlu."
        },
        "Overheat CPU": {
            "gejala": [
                "Kipas sangat berisik",
                "Perangkat terasa panas",
                "Mati saat menjalankan program berat"
            ],
            "solusi": "Bersihkan kipas dan beri thermal paste."
        },
        "Kerusakan VGA": {
            "gejala": [
                "Layar bergaris",
                "Warna tidak normal",
                "Tidak ada tampilan"
            ],
            "solusi": "Cek VGA atau ganti dengan yang baru."
        },
        "Hardisk Rusak": {
            "gejala": [
                "Loading sangat lama",
                "Ada suara klik",
                "Gagal booting"
            ],
            "solusi": "Backup data dan ganti hardisk."
        }
    }

# =========================
# AMBIL SEMUA GEJALA
# =========================
def list_gejala(db):
    hasil = set()
    for item in db.values():
        hasil.update(item["gejala"])
    return list(hasil)

# =========================
# PROSES DIAGNOSA
# =========================
def proses_diagnosa(db, input_user):
    hasil = []

    for nama, data in db.items():
        jumlah_cocok = len(set(data["gejala"]) & set(input_user))

        if jumlah_cocok > 0:
            skor = (jumlah_cocok / len(data["gejala"])) * 100

            if skor >= 70:
                level = "Tinggi"
            elif skor >= 40:
                level = "Sedang"
            else:
                level = "Rendah"

            hasil.append({
                "nama": nama,
                "skor": skor,
                "level": level,
                "solusi": data["solusi"]
            })

    return sorted(hasil, key=lambda x: x["skor"], reverse=True)

# =========================
# GUI CLASS
# =========================
class AplikasiDiagnosa:
    def __init__(self, window):  
        self.window = window
        self.window.title("Diagnosa Kerusakan Komputer")

        self.database = init_pengetahuan()
        self.daftar_gejala = list_gejala(self.database)
        self.check_vars = {}

        self.buat_tampilan()

    def buat_tampilan(self):
        tk.Label(self.window, text="Pilih Gejala:", font=("Arial", 12, "bold")).pack(pady=10)

        frame = tk.Frame(self.window)
        frame.pack()

        for g in self.daftar_gejala:
            var = tk.BooleanVar()
            cb = tk.Checkbutton(frame, text=g, variable=var, anchor="w", justify="left", wraplength=400)
            cb.pack(fill="x")
            self.check_vars[g] = var

        tk.Button(self.window, text="Proses Diagnosa", command=self.jalankan).pack(pady=10)
        tk.Button(self.window, text="Reset", command=self.reset).pack()

        self.output = tk.Text(self.window, height=10, width=60)
        self.output.pack(pady=10)

    def jalankan(self):
        dipilih = [g for g, v in self.check_vars.items() if v.get()]

        if not dipilih:
            messagebox.showwarning("Peringatan", "Pilih minimal satu gejala!")
            return

        hasil = proses_diagnosa(self.database, dipilih)

        self.output.delete("1.0", tk.END)

        if not hasil:
            self.output.insert(tk.END, "Tidak ditemukan diagnosa yang sesuai.")
            return

        utama = hasil[0]

        if utama["skor"] < BATAS_MIN:
            self.output.insert(tk.END, "Diagnosa belum cukup akurat.\nTambahkan gejala lain.")
            return

        teks = f"""
=== HASIL DIAGNOSA ===

Kerusakan Utama : {utama['nama']}
Tingkat Akurasi : {utama['skor']:.0f}%
Keyakinan       : {utama['level']}

Solusi:
{utama['solusi']}
"""

        if len(hasil) > 1:
            teks += "\nKemungkinan lain:\n"
            for alt in hasil[1:3]:
                teks += f"- {alt['nama']} ({alt['skor']:.0f}%)\n"

        self.output.insert(tk.END, teks)

    def reset(self):
        for var in self.check_vars.values():
            var.set(False)
        self.output.delete("1.0", tk.END)

# =========================
# MAIN PROGRAM
# =========================
if __name__ == "__main__": 
    root = tk.Tk()
    root.geometry("500x550")
    app = AplikasiDiagnosa(root)
    root.mainloop()