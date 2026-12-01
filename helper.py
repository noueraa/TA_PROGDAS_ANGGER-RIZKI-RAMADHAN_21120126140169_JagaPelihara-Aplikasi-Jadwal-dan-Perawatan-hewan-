"""
MODUL 4 (bagian tampilan): fungsi bantu menggambar di Canvas.
"""

import tkinter as tk


def gelapkan(warna_hex: str, faktor: float) -> str:
    """Menggelapkan warna #rrggbb (faktor < 1) untuk efek hover / ditekan pada tombol."""
    r, g, b = (int(warna_hex[i:i + 2], 16) for i in (1, 3, 5))
    return f"#{int(r * faktor):02x}{int(g * faktor):02x}{int(b * faktor):02x}"


def gambar_rect_bulat(kanvas: tk.Canvas, x1: float, y1: float, x2: float, y2: float, r: float, **opsi) -> int:
    """Persegi panjang bersudut membulat di Canvas (polygon smooth)."""
    titik = [x1 + r, y1, x2 - r, y1, x2, y1, x2, y1 + r, x2, y2 - r, x2, y2,
             x2 - r, y2, x1 + r, y2, x1, y2, x1, y2 - r, x1, y1 + r, x1, y1]
    return kanvas.create_polygon(titik, smooth=True, **opsi)


def gambar_paw(kanvas: tk.Canvas, cx: float, cy: float, ukuran: float, warna: str) -> None:
    """Ikon jejak kaki: satu bantalan besar + empat jari."""
    u = ukuran
    kanvas.create_oval(cx - u * .30, cy - u * .02, cx + u * .30, cy + u * .38, fill=warna, outline="")
    for dx, dy, r in [(-.40, -.12, .11), (-.15, -.34, .12), (.15, -.34, .12), (.40, -.12, .11)]:
        kanvas.create_oval(cx + (dx - r) * u, cy + (dy - r) * u, cx + (dx + r) * u, cy + (dy + r) * u, fill=warna, outline="")
