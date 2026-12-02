"""
MODUL 8: Komponen GUI buatan sendiri (Canvas / Frame).
"""

import tkinter as tk
from tkinter import ttk

from .helper import gambar_rect_bulat, gelapkan
from .tema import TEMA


class TombolBulat(tk.Canvas):
    """Tombol bersudut membulat dengan efek hover & ditekan."""

    def __init__(self, parent: tk.Widget, teks: str, perintah, warna: str, fg: str = "white", font=None,
                 tinggi: int = 38, lebar: int = 120, radius: int = 10, latar: str = "white") -> None:
        super().__init__(parent, width=lebar, height=tinggi, bg=latar, highlightthickness=0, bd=0, cursor="hand2")
        self._teks, self._perintah, self._fg, self._font = teks, perintah, fg, font
        self._warna, self._hover, self._tekan = warna, gelapkan(warna, 0.92), gelapkan(warna, 0.82)
        self._radius = min(radius, tinggi // 2)
        self.bind("<Configure>", lambda e: self._gambar(self._warna))
        self.bind("<Enter>", lambda e: self._gambar(self._hover))
        self.bind("<Leave>", lambda e: self._gambar(self._warna))
        self.bind("<ButtonPress-1>", lambda e: self._gambar(self._tekan))
        self.bind("<ButtonRelease-1>", self._lepas)

    def _gambar(self, warna: str) -> None:
        w, h = self.winfo_width(), self.winfo_height()
        if w <= 1: return
        self.delete("all")
        gambar_rect_bulat(self, 1, 1, w - 1, h - 1, self._radius, fill=warna, outline=warna)
        self.create_text(w / 2, h / 2, text=self._teks, fill=self._fg, font=self._font)

    def _lepas(self, e: tk.Event) -> None:
        self._gambar(self._hover)
        if 0 <= e.x <= self.winfo_width() and 0 <= e.y <= self.winfo_height():
            self._perintah()


class KontrolSegmen(tk.Frame):
    """Pilihan dua sisi (mirip tab kecil) yang terhubung ke sebuah StringVar."""

    def __init__(self, parent: tk.Widget, variabel: tk.StringVar, pilihan: list[tuple[str, str]], perintah, font) -> None:
        super().__init__(parent, bg=TEMA["utama_muda"], padx=3, pady=3)
        self.var, self.perintah, self.tombol = variabel, perintah, {}
        for nilai, teks in pilihan:
            lb = tk.Label(self, text=teks, font=font, cursor="hand2", padx=14, pady=6)
            lb.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=1)
            lb.bind("<Button-1>", lambda e, n=nilai: self._pilih(n))
            self.tombol[nilai] = lb
        self.var.trace_add("write", lambda *_: self._warnai())
        self._warnai()

    def _pilih(self, nilai: str) -> None:
        self.var.set(nilai)
        self.perintah()

    def _warnai(self) -> None:
        for nilai, lb in self.tombol.items():
            aktif = self.var.get() == nilai
            lb.config(bg=TEMA["utama"] if aktif else TEMA["utama_muda"], fg="white" if aktif else TEMA["utama_gelap"])


class AreaGulir(tk.Frame):
    """Frame yang bisa di-scroll (Canvas + Frame di dalamnya) untuk daftar kartu antrean."""

    def __init__(self, parent: tk.Widget, bg: str = "white", tinggi: int = 170) -> None:
        super().__init__(parent, bg=bg)
        self.kanvas = tk.Canvas(self, bg=bg, height=tinggi, highlightthickness=0, bd=0)
        self.bar = ttk.Scrollbar(self, orient="vertical", command=self.kanvas.yview)
        self.isi = tk.Frame(self.kanvas, bg=bg)
        self._jendela = self.kanvas.create_window((0, 0), window=self.isi, anchor="nw")
        self.kanvas.configure(yscrollcommand=self.bar.set)
        self.bar.pack(side=tk.RIGHT, fill=tk.Y)
        self.kanvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        self.isi.bind("<Configure>", lambda e: self.kanvas.configure(scrollregion=self.kanvas.bbox("all")))
        self.kanvas.bind("<Configure>", lambda e: self.kanvas.itemconfigure(self._jendela, width=e.width))
        for peristiwa in ("<MouseWheel>", "<Button-4>", "<Button-5>"):
            self.bind_all(peristiwa, self._roda, add="+")

    def _roda(self, e: tk.Event) -> None:
        try:
            w = self.winfo_containing(e.x_root, e.y_root)
        except (KeyError, tk.TclError):
            return
        while w is not None and w is not self:
            w = w.master
        if w is None or self.isi.winfo_reqheight() <= self.kanvas.winfo_height(): return
        arah = -1 if (getattr(e, "delta", 0) > 0 or e.num == 4) else 1
        self.kanvas.yview_scroll(arah * 2, "units")

    def ke_atas(self) -> None:
        self.kanvas.after_idle(lambda: self.kanvas.yview_moveto(0))
