"""
MODUL 8: Menggambar bentuk fisik hewan peliharaan bergaya chibi di Canvas.
"""

import tkinter as tk

from .helper import gambar_rect_bulat, gelapkan
from .tema import LATAR_HEWAN, PALET_HEWAN, SKALA_HEWAN, TEMA


def gambar_bentuk_hewan(c: tk.Canvas, jenis: str, nama: str, font_dasar: str, mata_tutup: bool = False, offset_lompat: float = 0) -> None:
    """Menggambar bentuk fisik hewan peliharaan bergaya chibi pastel di Canvas."""
    nama = nama.strip() or "(Tanpa Nama)"
    lebar, tinggi = max(c.winfo_width(), 240), int(float(c.cget("height")))
    utama, garis = PALET_HEWAN.get(jenis, PALET_HEWAN["Kucing"])
    latar, blob = LATAR_HEWAN.get(jenis, LATAR_HEWAN["Kucing"])
    c.delete("all")
    c.configure(bg=latar)

    # Latar: dua bulatan lembut sebagai hiasan
    c.create_oval(-70, -90, 110, 60, fill=blob, outline="")
    c.create_oval(lebar - 120, tinggi - 60, lebar + 60, tinggi + 80, fill=blob, outline="")
    id_latar = set(c.find_all())

    # Bayangan lantai & bintang kilau
    c.create_oval(35, 84, 135, 96, fill=gelapkan(latar, 0.94), outline="")
    for sx, sy in [(24, 30), (146, 26), (20, 74), (150, 72)]:
        c.create_polygon(sx, sy-4, sx+3, sy, sx, sy+4, sx-3, sy, fill="#dfbe6f", outline="")

    # Telinga / Sayap sesuai jenis hewan
    if jenis == "Kucing":
        c.create_polygon(52, 42, 48, 12, 74, 26, fill=utama, outline=garis, width=2)
        c.create_polygon(118, 42, 122, 12, 96, 26, fill=utama, outline=garis, width=2)
    elif jenis == "Anjing":
        c.create_oval(38, 30, 58, 76, fill=garis, outline="#6f4e37", width=2)
        c.create_oval(112, 30, 132, 76, fill=garis, outline="#6f4e37", width=2)
    elif jenis == "Kelinci":
        c.create_oval(60, 4, 76, 42, fill=utama, outline=garis, width=2); c.create_oval(64, 10, 72, 36, fill="#f4c2c2", outline="")
        c.create_oval(94, 4, 110, 42, fill=utama, outline=garis, width=2); c.create_oval(98, 10, 106, 36, fill="#f4c2c2", outline="")
    elif jenis == "Hamster":
        c.create_oval(52, 18, 68, 34, fill=utama, outline=garis, width=2); c.create_oval(102, 18, 118, 34, fill=utama, outline=garis, width=2)
    else:  # Burung
        c.create_oval(40, 44, 62, 72, fill=garis, outline="#3b5bdb", width=2); c.create_oval(108, 44, 130, 72, fill=garis, outline="#3b5bdb", width=2)

    # Kepala bulat chubby, wajah krem, mata (bisa berkedip), pipi merona & senyum
    c.create_oval(51, 20, 119, 88, fill=utama, outline=garis, width=2)
    c.create_oval(61, 38, 109, 80, fill="#faefe3", outline="")
    if mata_tutup:
        c.create_line(69, 53, 79, 53, fill="#3b2f2f", width=2, capstyle=tk.ROUND)
        c.create_line(91, 53, 101, 53, fill="#3b2f2f", width=2, capstyle=tk.ROUND)
    else:
        c.create_oval(71, 49, 77, 56, fill="#3b2f2f"); c.create_oval(93, 49, 99, 56, fill="#3b2f2f")
        c.create_oval(72, 50, 74, 52, fill="white", outline=""); c.create_oval(94, 50, 96, 52, fill="white", outline="")
    c.create_oval(64, 58, 74, 64, fill="#eb9b9b", outline=""); c.create_oval(96, 58, 106, 64, fill="#eb9b9b", outline="")
    if jenis == "Burung": c.create_polygon(81, 56, 89, 56, 85, 63, fill="#f59e0b", outline="#b45309")
    else: c.create_oval(82, 57, 88, 62, fill="#6b4c3b", outline="")
    c.create_arc(77, 60, 93, 71, start=200, extent=140, style=tk.ARC, outline="#5c4738", width=2)

    # Perbesar gambar hewan lalu pusatkan di Canvas
    for item in c.find_all():
        if item not in id_latar: c.addtag_withtag("hewan", item)
    c.scale("hewan", 0, 0, SKALA_HEWAN, SKALA_HEWAN)
    c.move("hewan", lebar / 2 - 85 * SKALA_HEWAN, 4 + offset_lompat)

    # Label nama dalam "pil" putih
    teks = f"{jenis}: {nama}" if len(nama) <= 18 else f"{jenis}: {nama[:17]}..."
    id_teks = c.create_text(lebar / 2, tinggi - 15, text=teks, fill=TEMA["utama_gelap"], font=(font_dasar, 9, "bold"))
    x1, y1, x2, y2 = c.bbox(id_teks)
    c.tag_lower(gambar_rect_bulat(c, x1 - 10, y1 - 3, x2 + 10, y2 + 3, 9, fill="white", outline=""), id_teks)
