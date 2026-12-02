"""
MODUL 1 (bagian tampilan): warna tema & palet hewan untuk GUI.
"""

# Warna tema: hijau teal (utama), kuning madu (aksen), koral (mendesak / hapus)
TEMA: dict[str, str] = {
    "latar": "#eef3f1", "garis": "#d9e2de", "isian": "#f5f8f7",
    "teks": "#1d2b28", "redup": "#66776f",
    "utama": "#0f766e", "utama_gelap": "#0b4f4a", "utama_muda": "#d6ede9", "utama_tipis": "#edf7f5",
    "madu": "#f2b544", "koral": "#c8433a", "koral_muda": "#fde9e7",
    "biru": "#2b7a9b", "hijau": "#228b5b", "ungu": "#7c5cd6", "amber": "#c47a14", "header_redup": "#a9d6cf",
}
# (warna badan, warna garis tepi) tiap jenis hewan
PALET_HEWAN: dict[str, tuple[str, str]] = {
    "Kucing": ("#c99e7a", "#a87e5c"), "Anjing": ("#d4a373", "#9c6644"), "Kelinci": ("#f5ebe0", "#b8a99a"),
    "Hamster": ("#e6b88a", "#b07d4f"), "Burung": ("#93c5fd", "#4b7bec"),
}
# (warna latar pratinjau, warna bulatan hiasan) tiap jenis hewan
LATAR_HEWAN: dict[str, tuple[str, str]] = {
    "Kucing": ("#fff3e3", "#ffe6c7"), "Anjing": ("#f7ede2", "#eddcc8"), "Kelinci": ("#fdeff4", "#f9dbe6"),
    "Hamster": ("#fff6df", "#fbe8b8"), "Burung": ("#e9f2ff", "#d3e5ff"),
}
SKALA_HEWAN: float = 1.2
