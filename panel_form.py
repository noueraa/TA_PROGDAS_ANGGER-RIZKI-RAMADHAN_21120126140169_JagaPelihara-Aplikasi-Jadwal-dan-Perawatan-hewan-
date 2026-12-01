"""
MODUL 8: Panel form 'Tambah jadwal' (kiri).
"""

import tkinter as tk
from tkinter import messagebox, ttk

from logika.konfigurasi import AKTIVITAS_DEWASA, AKTIVITAS_MUDA, PILIHAN_HEWAN

from .komponen import KontrolSegmen, TombolBulat
from .tema import TEMA


class FormMixin:
    """Form input jadwal baru + aksi Enqueue."""

    def _bangun_form(self, kiri: tk.Frame) -> None:
        f_in = self._buat_panel(kiri); f_in.pack(fill=tk.BOTH, expand=True)
        self._judul_kartu(f_in, "Tambah jadwal", "Gambar hewan ikut berubah sesuai pilihan")
        self.canvas_hewan = tk.Canvas(f_in, height=148, highlightthickness=0, bd=0)
        self.canvas_hewan.pack(fill=tk.X, pady=(10, 10))
        self.canvas_hewan.bind("<Configure>", self._gambar_bentuk_hewan)

        self.var_usia = tk.StringVar(value="Muda")
        KontrolSegmen(f_in, self.var_usia, [("Muda", "Hewan muda"), ("Dewasa", "Hewan dewasa")], self._ganti_aktivitas, self._f(10, True)).pack(fill=tk.X, pady=(0, 10))

        baris1 = tk.Frame(f_in, bg="white"); baris1.pack(fill=tk.X, pady=(0, 8))
        for c in (0, 1): baris1.columnconfigure(c, weight=1, uniform="f")
        k1 = tk.Frame(baris1, bg="white"); k1.grid(row=0, column=0, sticky="nsew", padx=(0, 6))
        k2 = tk.Frame(baris1, bg="white"); k2.grid(row=0, column=1, sticky="nsew", padx=(6, 0))
        self._buat_label_field(k1, "Jenis hewan")
        self.combo_hewan = ttk.Combobox(k1, state="readonly", values=PILIHAN_HEWAN, font=self._f(10)); self.combo_hewan.current(0)
        self.combo_hewan.bind("<<ComboboxSelected>>", self._saat_pilih_hewan)
        self.combo_hewan.pack(fill=tk.X)
        self.entry_nama = self._buat_input(k2, "Nama peliharaan", "Mochi")
        self.entry_nama.bind("<KeyRelease>", self._gambar_bentuk_hewan)
        self.entry_nama.bind("<Return>", lambda _: self.aksi_tambah_jadwal())

        baris2 = tk.Frame(f_in, bg="white"); baris2.pack(fill=tk.X, pady=(0, 8))
        self._buat_label_field(baris2, "Jenis aktivitas")
        self.combo_akt = ttk.Combobox(baris2, state="readonly", values=AKTIVITAS_MUDA, font=self._f(10)); self.combo_akt.current(0)
        self.combo_akt.bind("<<ComboboxSelected>>", lambda _: self.combo_akt.selection_clear())
        self.combo_akt.pack(fill=tk.X)

        baris3 = tk.Frame(f_in, bg="white"); baris3.pack(fill=tk.X, pady=(0, 10))
        for c in (0, 1): baris3.columnconfigure(c, weight=1, uniform="g")
        k3 = tk.Frame(baris3, bg="white"); k3.grid(row=0, column=0, sticky="nsew", padx=(0, 6))
        k4 = tk.Frame(baris3, bg="white"); k4.grid(row=0, column=1, sticky="nsew", padx=(6, 0))
        self.entry_berat = self._buat_input(k3, "Berat badan (kg)")
        self.entry_berat.bind("<Return>", lambda _: self.aksi_tambah_jadwal())
        self._buat_label_field(k4, "Prioritas")
        self.var_prioritas = tk.BooleanVar(value=False)
        tk.Checkbutton(k4, text="Mendesak", variable=self.var_prioritas, indicatoron=False, bg=TEMA["isian"], fg=TEMA["koral"],
                       selectcolor=TEMA["koral_muda"], activebackground=TEMA["koral_muda"], activeforeground=TEMA["koral"],
                       relief=tk.FLAT, bd=0, highlightthickness=1, highlightbackground=TEMA["garis"], font=self._f(10, True),
                       cursor="hand2", pady=5).pack(fill=tk.X)

        TombolBulat(f_in, "+ Masukkan ke Antrean (Enqueue)", self.aksi_tambah_jadwal, TEMA["utama"], font=self._f(10, True), tinggi=42).pack(fill=tk.X)

    def _ganti_aktivitas(self) -> None:
        self.combo_akt["values"] = AKTIVITAS_MUDA if self.var_usia.get() == "Muda" else AKTIVITAS_DEWASA
        self.combo_akt.current(0)

    def _saat_pilih_hewan(self, *_) -> None:
        self.combo_hewan.selection_clear()
        self._gambar_bentuk_hewan()

    def aksi_tambah_jadwal(self) -> None:
        try:
            item = self.pengelola.tambah_jadwal(self.var_usia.get(), self.combo_hewan.get(), self.entry_nama.get(),
                                                self.combo_akt.get(), self.entry_berat.get(), self.var_prioritas.get())
            self.entry_berat.delete(0, tk.END); self.var_prioritas.set(False); self.perbarui_tampilan(); self._lompat()
            self._toast(f"{item.nama_hewan} masuk antrean ({item.kode}).")
        except ValueError as err:
            messagebox.showwarning("Input Tidak Valid", str(err))
