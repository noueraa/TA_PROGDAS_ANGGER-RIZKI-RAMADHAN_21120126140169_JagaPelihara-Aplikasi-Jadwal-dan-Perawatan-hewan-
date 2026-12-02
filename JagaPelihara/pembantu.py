"""
MODUL 8: Pembantu tampilan (panel, kartu ringkasan, kolom input, toast).
"""

import tkinter as tk
from datetime import datetime

from .tema import TEMA


class PembantuMixin:
    """Pembuat widget kecil yang dipakai berulang oleh semua panel."""

    def _buat_panel(self, parent: tk.Widget) -> tk.Frame:
        return tk.Frame(parent, bg="white", highlightthickness=1, highlightbackground=TEMA["garis"], padx=16, pady=14)

    @staticmethod
    def _format_waktu(nilai: datetime | None) -> str:
        return nilai.strftime("%d/%m/%Y %H:%M") if nilai else "Belum keluar"

    def _judul_kartu(self, parent: tk.Widget, judul: str, catatan: str = "") -> tk.Frame:
        """Kepala panel: judul + catatan kecil di kiri. Tombol bisa ditaruh di kanan (side=RIGHT)."""
        kepala = tk.Frame(parent, bg="white"); kepala.pack(fill=tk.X)
        kiri = tk.Frame(kepala, bg="white"); kiri.pack(side=tk.LEFT)
        tk.Label(kiri, text=judul, bg="white", fg=TEMA["teks"], font=self._f(12, True)).pack(anchor="w")
        if catatan: tk.Label(kiri, text=catatan, bg="white", fg=TEMA["redup"], font=self._f(9)).pack(anchor="w")
        return kepala

    def _buat_kartu(self, parent: tk.Frame, col: int, judul: str, warna: str) -> tk.Label:
        k = tk.Frame(parent, bg="white", highlightthickness=1, highlightbackground=TEMA["garis"])
        k.grid(row=0, column=col, sticky="nsew", padx=5)
        tk.Frame(k, bg=warna, width=5).pack(side=tk.LEFT, fill=tk.Y)
        isi = tk.Frame(k, bg="white"); isi.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=12, pady=8)
        tk.Label(isi, text=judul, bg="white", fg=TEMA["redup"], font=self._f(9)).pack(anchor="w")
        lbl = tk.Label(isi, text="0", bg="white", fg=warna, font=self._f(20, True))
        lbl.pack(anchor="w")
        return lbl

    def _buat_label_field(self, parent: tk.Widget, teks: str) -> None:
        tk.Label(parent, text=teks, bg="white", fg=TEMA["redup"], font=self._f(9)).pack(anchor="w", pady=(0, 3))

    def _buat_input(self, parent: tk.Widget, label: str, default: str = "") -> tk.Entry:
        self._buat_label_field(parent, label)
        ent = tk.Entry(parent, relief=tk.FLAT, bd=0, bg=TEMA["isian"], fg=TEMA["teks"], insertbackground=TEMA["teks"], font=self._f(10),
                       highlightthickness=1, highlightbackground=TEMA["garis"], highlightcolor=TEMA["utama"])
        if default: ent.insert(0, default)
        ent.pack(fill=tk.X, ipady=6)
        return ent

    def _toast(self, teks: str, warna: str | None = None) -> None:
        """Notifikasi kecil di pojok kanan bawah, hilang sendiri setelah beberapa detik."""
        if self._toast_aktif is not None and self._toast_aktif.winfo_exists(): self._toast_aktif.destroy()
        t = tk.Label(self.root, text=teks, bg=warna or TEMA["hijau"], fg="white", font=self._f(10, True), padx=18, pady=10)
        t.place(relx=1.0, rely=1.0, x=-24, y=-24, anchor="se")
        self._toast_aktif = t
        self.root.after(2600, lambda: self._tutup_toast(t))

    def _tutup_toast(self, t: tk.Label) -> None:
        if t.winfo_exists(): t.destroy()
        if self._toast_aktif is t: self._toast_aktif = None
