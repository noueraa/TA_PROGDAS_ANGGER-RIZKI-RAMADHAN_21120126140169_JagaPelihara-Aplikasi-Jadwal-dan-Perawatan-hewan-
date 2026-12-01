"""
MODUL 8: Panel antrean perawatan (Queue / FIFO) dan kartu tiket.
"""

import tkinter as tk
from tkinter import messagebox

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
        self.area_antrean = AreaGulir(f_q, "white", tinggi=152)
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

        info = tk.Frame(t, bg=latar); info.pack(side=tk.LEFT, fill=tk.X, expand=True, pady=6)
        baris = tk.Frame(info, bg=latar); baris.pack(anchor="w")
        tk.Label(baris, text=p.nama_hewan, bg=latar, fg=TEMA["teks"], font=self._f(11, True)).pack(side=tk.LEFT)
        tk.Label(baris, text=f"  {p.jenis_hewan}", bg=latar, fg=TEMA["redup"], font=self._f(9)).pack(side=tk.LEFT)
        tk.Label(info, text=p.aktivitas, bg=latar, fg=TEMA["redup"], font=self._f(9)).pack(anchor="w")

    def aksi_proses_terdepan(self) -> None:
        item = self.pengelola.selesaikan_terdepan()
        if not item:
            messagebox.showinfo("Antrean Kosong", "Semua perawatan hewan hari ini sudah selesai!")
            return
        self.perbarui_tampilan()
        self._toast(f"Selesai: {item.aktivitas} untuk {item.nama_hewan}.")
