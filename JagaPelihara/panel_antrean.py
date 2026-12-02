"""
MODUL 8: Panel antrean perawatan (Queue / FIFO) dan kartu tiket.
"""

import tkinter as tk
from tkinter import messagebox, ttk

from logika.konfigurasi import AKTIVITAS_DEWASA, AKTIVITAS_MUDA, PILIHAN_HEWAN
from logika.model import PerawatanHewan

from .komponen import AreaGulir, TombolBulat
from .tema import PALET_HEWAN, TEMA


class AntreanMixin:
    """Daftar antrean + aksi Dequeue."""

    def _bangun_antrean(self, kanan: tk.Frame) -> None:
        f_q = self._buat_panel(kanan); f_q.grid(row=0, column=0, sticky="ew", pady=(0, 12))
        kepala = self._judul_kartu(f_q, "Antrean perawatan", "Queue (FIFO): yang masuk duluan dikerjakan duluan")
        TombolBulat(kepala, "Selesaikan terdepan (Dequeue)", self.aksi_proses_terdepan, TEMA["hijau"], font=self._f(10, True),
                    tinggi=34, lebar=220).pack(side=tk.RIGHT)
        alat = tk.Frame(f_q, bg="white"); alat.pack(fill=tk.X, pady=(6, 0))
        TombolBulat(alat, "Pengaturan antrean", self._pengaturan_antrean, TEMA["utama_muda"], fg=TEMA["utama_gelap"],
                    font=self._f(9, True), tinggi=30, lebar=142).pack(side=tk.RIGHT)
        self.area_antrean = AreaGulir(f_q, "white", tinggi=self.tinggi_antrean)
        self.area_antrean.pack(fill=tk.X, pady=(10, 0))

    def _buat_tiket(self, parent: tk.Frame, no: int, p: PerawatanHewan) -> None:
        mendesak, terdepan = p.is_prioritas(), no == 1
        aksen = TEMA["koral"] if mendesak else TEMA["biru"]
        latar = TEMA["utama_tipis"] if terdepan else "white"
        t = tk.Frame(parent, bg=latar, highlightthickness=1, highlightbackground=TEMA["utama"] if terdepan else TEMA["garis"])
        t.pack(fill=tk.X, pady=(0, 6))
        tk.Frame(t, bg=aksen, width=5).pack(side=tk.LEFT, fill=tk.Y)
        tk.Label(t, text=str(no), bg=latar, fg=aksen, font=self._f(14, True), width=3).pack(side=tk.LEFT)

        utama, garis = PALET_HEWAN.get(p.jenis_hewan, PALET_HEWAN["Kucing"])
        av = tk.Canvas(t, width=36, height=36, bg=latar, highlightthickness=0)
        av.create_oval(2, 2, 34, 34, fill=utama, outline=garis, width=2)
        av.create_text(18, 18, text=p.jenis_hewan[:1], fill="#3b2f2f", font=self._f(11, True))
        av.pack(side=tk.LEFT, padx=(0, 10), pady=8)

        kanan = tk.Frame(t, bg=latar); kanan.pack(side=tk.RIGHT, padx=10)
        tk.Label(kanan, text=p.kode, bg=latar, fg=TEMA["redup"], font=self._f(9)).pack(anchor="e")
        pil = tk.Frame(kanan, bg=latar); pil.pack(anchor="e", pady=(2, 0))
        if terdepan:
            tk.Label(pil, text="Giliran berikutnya", bg=TEMA["utama_muda"], fg=TEMA["utama_gelap"], font=self._f(8, True), padx=8).pack(side=tk.LEFT)
        if mendesak:
            tk.Label(pil, text="Mendesak", bg=TEMA["koral_muda"], fg=TEMA["koral"], font=self._f(8, True), padx=8).pack(side=tk.LEFT, padx=(4, 0))
        TombolBulat(kanan, "Edit", lambda item=p: self._edit_jadwal(item), TEMA["utama_muda"], fg=TEMA["utama_gelap"],
                    font=self._f(8, True), tinggi=25, lebar=54).pack(anchor="e", pady=(4, 0))

        info = tk.Frame(t, bg=latar); info.pack(side=tk.LEFT, fill=tk.X, expand=True, pady=6)
        baris = tk.Frame(info, bg=latar); baris.pack(anchor="w")
        tk.Label(baris, text=p.nama_hewan, bg=latar, fg=TEMA["teks"], font=self._f(11, True)).pack(side=tk.LEFT)
        tk.Label(baris, text=f"  {p.jenis_hewan}", bg=latar, fg=TEMA["redup"], font=self._f(9)).pack(side=tk.LEFT)
        tk.Label(info, text=p.aktivitas, bg=latar, fg=TEMA["redup"], font=self._f(9)).pack(anchor="w")
        if self.tampilkan_waktu_antrean.get():
            tk.Label(info, text=f"Masuk: {self._format_waktu(p.masuk_pada)}   •   Keluar: {self._format_waktu(p.keluar_pada)}",
                     bg=latar, fg=TEMA["redup"], font=self._f(8)).pack(anchor="w", pady=(2, 0))

    def _pengaturan_antrean(self) -> None:
        dialog = tk.Toplevel(self.root)
        dialog.title("Pengaturan antrean")
        dialog.transient(self.root)
        dialog.resizable(False, False)
        isi = tk.Frame(dialog, bg="white", padx=20, pady=18); isi.pack(fill=tk.BOTH, expand=True)
        tk.Label(isi, text="Pengaturan antrean", bg="white", fg=TEMA["teks"], font=self._f(13, True)).pack(anchor="w")
        tk.Label(isi, text="Sesuaikan informasi dan konfirmasi antrean.", bg="white", fg=TEMA["redup"], font=self._f(9)).pack(anchor="w", pady=(2, 14))

        waktu = tk.BooleanVar(dialog, value=self.tampilkan_waktu_antrean.get())
        konfirmasi = tk.BooleanVar(dialog, value=self.konfirmasi_selesai.get())
        tinggi = tk.StringVar(dialog, value=str(self.tinggi_antrean))
        tk.Checkbutton(isi, text="Tampilkan waktu masuk dan keluar pada tiket", variable=waktu, bg="white", fg=TEMA["teks"],
                       activebackground="white", font=self._f(10), anchor="w").pack(fill=tk.X, pady=4)
        tk.Checkbutton(isi, text="Konfirmasi sebelum menyelesaikan perawatan", variable=konfirmasi, bg="white", fg=TEMA["teks"],
                       activebackground="white", font=self._f(10), anchor="w").pack(fill=tk.X, pady=4)
        baris_tinggi = tk.Frame(isi, bg="white"); baris_tinggi.pack(fill=tk.X, pady=(12, 4))
        tk.Label(baris_tinggi, text="Tinggi daftar antrean (120–400 px)", bg="white", fg=TEMA["teks"], font=self._f(9)).pack(side=tk.LEFT)
        tk.Spinbox(baris_tinggi, from_=120, to=400, increment=20, textvariable=tinggi, width=6, font=self._f(9),
                   relief=tk.FLAT, bg=TEMA["isian"], fg=TEMA["teks"]).pack(side=tk.RIGHT)

        def simpan() -> None:
            try:
                tinggi_baru = int(tinggi.get())
                if not 120 <= tinggi_baru <= 400: raise ValueError
            except ValueError:
                messagebox.showwarning("Tinggi tidak valid", "Masukkan tinggi antara 120 sampai 400 piksel.", parent=dialog)
                return
            self.tampilkan_waktu_antrean.set(waktu.get())
            self.konfirmasi_selesai.set(konfirmasi.get())
            self.tinggi_antrean = tinggi_baru
            self.area_antrean.kanvas.configure(height=tinggi_baru)
            dialog.destroy()
            self.perbarui_tampilan()

        tombol = tk.Frame(isi, bg="white"); tombol.pack(fill=tk.X, pady=(16, 0))
        TombolBulat(tombol, "Batal", dialog.destroy, TEMA["isian"], fg=TEMA["teks"], font=self._f(9, True), tinggi=34, lebar=90).pack(side=tk.RIGHT)
        TombolBulat(tombol, "Simpan", simpan, TEMA["utama"], font=self._f(9, True), tinggi=34, lebar=100).pack(side=tk.RIGHT, padx=(0, 8))
        dialog.bind("<Escape>", lambda _: dialog.destroy())
        dialog.grab_set()
        dialog.update_idletasks()
        x = self.root.winfo_rootx() + (self.root.winfo_width() - dialog.winfo_width()) // 2
        y = self.root.winfo_rooty() + (self.root.winfo_height() - dialog.winfo_height()) // 2
        dialog.geometry(f"+{x}+{y}")

    def _edit_jadwal(self, item: PerawatanHewan) -> None:
        dialog = tk.Toplevel(self.root)
        dialog.title(f"Edit jadwal {item.kode}")
        dialog.transient(self.root)
        dialog.resizable(False, False)
        isi = tk.Frame(dialog, bg="white", padx=20, pady=18); isi.pack(fill=tk.BOTH, expand=True)
        tk.Label(isi, text=f"Edit jadwal {item.kode}", bg="white", fg=TEMA["teks"], font=self._f(13, True)).pack(anchor="w")
        tk.Label(isi, text=f"Waktu masuk: {self._format_waktu(item.masuk_pada)}", bg="white", fg=TEMA["redup"], font=self._f(9)).pack(anchor="w", pady=(2, 12))

        usia = tk.StringVar(dialog, value="Muda" if item.kategori_usia() == "Hewan Muda" else "Dewasa")
        jenis = tk.StringVar(dialog, value=item.jenis_hewan)
        nama = tk.StringVar(dialog, value=item.nama_hewan)
        aktivitas = tk.StringVar(dialog, value=item.aktivitas)
        berat = tk.StringVar(dialog, value=f"{item.get_berat_kg():g}")
        prioritas = tk.BooleanVar(dialog, value=item.is_prioritas())

        def field(label: str, variable: tk.StringVar, values: list[str] | None = None):
            tk.Label(isi, text=label, bg="white", fg=TEMA["redup"], font=self._f(9)).pack(anchor="w", pady=(4, 3))
            if values is not None:
                widget = ttk.Combobox(isi, textvariable=variable, values=values, state="readonly", font=self._f(10))
            else:
                widget = tk.Entry(isi, textvariable=variable, relief=tk.FLAT, bg=TEMA["isian"], fg=TEMA["teks"], font=self._f(10))
            widget.pack(fill=tk.X, ipady=5)
            return widget

        combo_usia = field("Kategori usia", usia, ["Muda", "Dewasa"])
        field("Jenis hewan", jenis, PILIHAN_HEWAN)
        field("Nama peliharaan", nama)
        combo_aktivitas = field("Aktivitas", aktivitas, AKTIVITAS_MUDA if usia.get() == "Muda" else AKTIVITAS_DEWASA)
        field("Berat badan (kg)", berat)
        tk.Checkbutton(isi, text="Mendesak", variable=prioritas, bg="white", fg=TEMA["koral"], activebackground="white",
                       font=self._f(10, True), anchor="w").pack(fill=tk.X, pady=(8, 2))

        def perbarui_aktivitas(*_) -> None:
            pilihan = AKTIVITAS_MUDA if usia.get() == "Muda" else AKTIVITAS_DEWASA
            combo_aktivitas.configure(values=pilihan)
            if aktivitas.get() not in pilihan: aktivitas.set(pilihan[0])
        combo_usia.bind("<<ComboboxSelected>>", perbarui_aktivitas)

        def simpan() -> None:
            try:
                terbaru = self.pengelola.ubah_jadwal(item.kode, usia.get(), jenis.get(), nama.get(), aktivitas.get(), berat.get(), prioritas.get())
            except ValueError as err:
                messagebox.showwarning("Jadwal tidak valid", str(err), parent=dialog)
                return
            dialog.destroy()
            self.perbarui_tampilan()
            self._toast(f"Jadwal {terbaru.nama_hewan} diperbarui.")

        tombol = tk.Frame(isi, bg="white"); tombol.pack(fill=tk.X, pady=(14, 0))
        TombolBulat(tombol, "Batal", dialog.destroy, TEMA["isian"], fg=TEMA["teks"], font=self._f(9, True), tinggi=34, lebar=90).pack(side=tk.RIGHT)
        TombolBulat(tombol, "Simpan perubahan", simpan, TEMA["utama"], font=self._f(9, True), tinggi=34, lebar=150).pack(side=tk.RIGHT, padx=(0, 8))
        dialog.bind("<Escape>", lambda _: dialog.destroy())
        dialog.grab_set()
        dialog.update_idletasks()
        x = self.root.winfo_rootx() + (self.root.winfo_width() - dialog.winfo_width()) // 2
        y = self.root.winfo_rooty() + (self.root.winfo_height() - dialog.winfo_height()) // 2
        dialog.geometry(f"+{x}+{y}")

    def aksi_proses_terdepan(self) -> None:
        antre = self.pengelola.daftar_antrean()
        if antre and self.konfirmasi_selesai.get():
            if not messagebox.askyesno("Selesaikan perawatan?", f"Selesaikan perawatan {antre[0].nama_hewan} sekarang?", parent=self.root):
                return
        item = self.pengelola.selesaikan_terdepan()
        if not item:
            messagebox.showinfo("Antrean Kosong", "Semua perawatan hewan hari ini sudah selesai!")
            return
        self.perbarui_tampilan()
        self._toast(f"Selesai: {item.aktivitas} untuk {item.nama_hewan}.")
