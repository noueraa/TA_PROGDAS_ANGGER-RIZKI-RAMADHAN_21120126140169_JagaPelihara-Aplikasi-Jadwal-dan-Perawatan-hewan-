"""
MODUL 8: Panel header (logo, jam, tanggal, tombol Undo).
"""

import tkinter as tk

from .helper import gambar_paw
from .komponen import TombolBulat
from .tema import TEMA


class HeaderMixin:
    """Header bagian atas jendela."""

    def _bangun_header(self) -> None:
        h = self.header = tk.Canvas(self.root, height=68, bg=TEMA["utama_gelap"], highlightthickness=0)
        h.pack(fill=tk.X)
        for px, py, uk in [(540, 44, 26), (600, 24, 18), (660, 46, 22)]:
            gambar_paw(h, px, py, uk, "#146a63")
        h.create_oval(16, 12, 60, 56, fill=TEMA["madu"], outline="")
        gambar_paw(h, 38, 36, 28, TEMA["utama_gelap"])
        h.create_text(74, 26, text="JagaPelihara", anchor="w", fill="white", font=self._f(17, True))
        h.create_text(74, 49, text="Jadwal makan, kebersihan & antrean perawatan hewan peliharaan", anchor="w", fill=TEMA["header_redup"], font=self._f(9))
        self._id_jam = h.create_text(0, 26, anchor="e", fill="white", font=self._f(15, True), text="")
        self._id_tanggal = h.create_text(0, 49, anchor="e", fill=TEMA["header_redup"], font=self._f(9), text="")
        btn_undo = TombolBulat(h, "Undo (Stack)", self.aksi_undo, TEMA["madu"], fg=TEMA["utama_gelap"], font=self._f(10, True),
                               tinggi=36, lebar=150, latar=TEMA["utama_gelap"])
        self._id_undo = h.create_window(0, 34, window=btn_undo, anchor="e", width=150, height=36)

        def tata(e: tk.Event) -> None:
            h.coords(self._id_undo, e.width - 20, 34)
            h.coords(self._id_jam, e.width - 196, 26)
            h.coords(self._id_tanggal, e.width - 196, 49)
        h.bind("<Configure>", tata)
