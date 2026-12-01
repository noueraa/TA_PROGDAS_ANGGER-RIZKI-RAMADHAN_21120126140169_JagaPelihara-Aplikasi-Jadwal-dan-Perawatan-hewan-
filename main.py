"""
JagaPelihara - Jadwal Makan, Kebersihan & Antrean Perawatan Hewan Peliharaan (Modul 1-8)

Titik masuk program. Struktur modul:
  logika/   -> logika aplikasi (tanpa tkinter)
      konfigurasi.py   MODUL 1    variabel, list, dict
      utilitas.py      MODUL 4    fungsi bantu (format_rupiah, validasi_berat, format_tanggal)
      model.py         MODUL 5-6  OOP: PerawatanHewan, HewanMuda, HewanDewasa
      struktur_data.py MODUL 7    Queue (FIFO) & Stack (LIFO)
      pengelola.py     MODUL 2-3  pengkondisian & perulangan, pengelola jadwal/undo/riwayat
  gui/      -> tampilan (tkinter)
      tema.py, helper.py, komponen.py, gambar_hewan.py        MODUL 8: bahan tampilan
      gaya.py, pembantu.py, animasi.py                        MODUL 8: gaya, widget bantu, animasi
      panel_header.py, panel_form.py,
      panel_antrean.py, panel_riwayat.py                      MODUL 8: tiap panel layar
      aplikasi.py                                             MODUL 8: perakit utama (JagaPeliharaGUI)

Jalankan dari folder ini:  python main.py
"""

import tkinter as tk

from gui.aplikasi import JagaPeliharaGUI
from logika.konfigurasi import MODE_AKTIF

if __name__ == "__main__":
    if MODE_AKTIF:
        akar = tk.Tk(); JagaPeliharaGUI(akar); akar.mainloop()
