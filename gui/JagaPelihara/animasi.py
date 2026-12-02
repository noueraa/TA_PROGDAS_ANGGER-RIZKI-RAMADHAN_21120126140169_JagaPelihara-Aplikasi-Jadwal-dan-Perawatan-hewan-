"""
MODUL 8: Animasi (jam, kedip, lompat, progress bar) dan penggambaran hewan.
"""

import random
from datetime import datetime

from logika.utilitas import format_tanggal

from .gambar_hewan import gambar_bentuk_hewan


class AnimasiMixin:
    """Semua yang bergerak/berubah terhadap waktu di tampilan."""

    def _perbarui_jam(self) -> None:
        n = datetime.now()
        self.header.itemconfigure(self._id_jam, text=n.strftime("%H:%M:%S"))
        self.header.itemconfigure(self._id_tanggal, text=format_tanggal(n))
        self.root.after(1000, self._perbarui_jam)

    def _kedip(self) -> None:
        self._mata_tutup = True
        self._gambar_bentuk_hewan()
        self.root.after(140, self._buka_mata)

    def _buka_mata(self) -> None:
        self._mata_tutup = False
        self._gambar_bentuk_hewan()
        self.root.after(random.randint(2500, 5000), self._kedip)

    def _lompat(self) -> None:
        """Hewan melompat kecil setiap kali jadwal baru berhasil dimasukkan."""
        self._id_lompat += 1
        token, deret = self._id_lompat, (-7, -12, -15, -12, -7, 0, 3, 0)

        def langkah(i: int) -> None:
            if token != self._id_lompat: return
            self._offset_lompat = deret[i]
            self._gambar_bentuk_hewan()
            if i < len(deret) - 1: self.root.after(28, lambda: langkah(i + 1))
        langkah(0)

    def _animasi_progres(self, target: float, warna: str) -> None:
        for kunci in ("background", "lightcolor", "darkcolor"):
            self.gaya.configure("Prog.Horizontal.TProgressbar", **{kunci: warna})
        if self._id_progres is not None: self.root.after_cancel(self._id_progres)
        self._langkah_progres(target)

    def _langkah_progres(self, target: float) -> None:
        sekarang = float(self.pb_progres["value"])
        if abs(target - sekarang) < 0.8:
            self.pb_progres["value"], self._id_progres = target, None
            return
        self.pb_progres["value"] = sekarang + (target - sekarang) * 0.22
        self._id_progres = self.root.after(16, lambda: self._langkah_progres(target))

    def _gambar_bentuk_hewan(self, *_) -> None:
        """Menggambar hewan chibi di Canvas (detail gambar ada di gui/gambar_hewan.py)."""
        gambar_bentuk_hewan(self.canvas_hewan, self.combo_hewan.get(), self.entry_nama.get(), self.font_dasar,
                            self._mata_tutup, self._offset_lompat)
