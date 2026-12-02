"""
MODUL 4: Function & Method - fungsi bantu murni (tanpa GUI).
"""

from datetime import datetime

from .konfigurasi import BULAN, HARI


def format_rupiah(nominal: float) -> str:
    return f"Rp {int(round(nominal)):,}".replace(",", ".")


def validasi_berat(teks: str) -> float:
    try:
        nilai = float(teks.strip().replace(",", "."))
    except ValueError:
        raise ValueError("Berat badan harus berupa angka, contoh: 1.6") from None
    if nilai < 0.05 or nilai > 100:
        raise ValueError("Berat badan hewan harus antara 0.05 hingga 100 kg!")
    return nilai


def format_tanggal(sekarang: datetime) -> str:
    return f"{HARI[sekarang.weekday()]}, {sekarang.day:02d} {BULAN[sekarang.month - 1]} {sekarang.year}"
