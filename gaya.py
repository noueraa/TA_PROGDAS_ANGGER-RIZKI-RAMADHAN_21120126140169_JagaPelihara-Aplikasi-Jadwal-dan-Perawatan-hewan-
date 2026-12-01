"""
MODUL 8: Pengaturan jendela, pemilihan font, dan gaya ttk.
"""

from tkinter import font as tkfont
from tkinter import ttk

from .tema import TEMA


class GayaMixin:
    """Font dasar, ukuran jendela, dan gaya widget ttk."""

    def _pilih_font(self) -> str:
        tersedia = set(tkfont.families(self.root))
        for nama in ("Segoe UI", "SF Pro Text", "Helvetica Neue", "Ubuntu", "Noto Sans", "DejaVu Sans"):
            if nama in tersedia: return nama
        return "Helvetica"

    def _f(self, ukuran: int, tebal: bool = False) -> tuple:
        return (self.font_dasar, ukuran, "bold") if tebal else (self.font_dasar, ukuran)

    def _atur_jendela(self) -> None:
        sw, sh = self.root.winfo_screenwidth(), self.root.winfo_screenheight()
        w, h = min(1220, sw - 60), min(780, sh - 90)
        self.root.geometry(f"{w}x{h}+{(sw - w) // 2}+{max(0, (sh - h) // 2 - 20)}")
        self.root.minsize(1000, 640)
        self.root.configure(bg=TEMA["latar"])

    def _atur_gaya(self) -> None:
        s = self.gaya = ttk.Style(self.root)
        s.theme_use("clam")
        F = self.font_dasar
        s.configure("Treeview", background="white", fieldbackground="white", foreground=TEMA["teks"], rowheight=34, borderwidth=0, font=(F, 10))
        s.configure("Treeview.Heading", background=TEMA["utama_muda"], foreground=TEMA["utama_gelap"], font=(F, 10, "bold"), relief="flat", padding=(8, 8), borderwidth=0)
        s.map("Treeview", background=[("selected", TEMA["utama"])], foreground=[("selected", "white")])
        s.map("Treeview.Heading", background=[("active", TEMA["utama_muda"])])
        s.layout("Treeview", [("Treeview.treearea", {"sticky": "nswe"})])
        s.configure("TCombobox", fieldbackground=TEMA["isian"], background=TEMA["isian"], foreground=TEMA["teks"], bordercolor=TEMA["garis"],
                    lightcolor=TEMA["isian"], darkcolor=TEMA["isian"], arrowcolor=TEMA["utama"], padding=6)
        s.map("TCombobox", fieldbackground=[("readonly", TEMA["isian"])], selectbackground=[("readonly", TEMA["isian"])],
              selectforeground=[("readonly", TEMA["teks"])], bordercolor=[("focus", TEMA["utama"])], background=[("active", TEMA["utama_muda"])])
        s.configure("Vertical.TScrollbar", background=TEMA["garis"], troughcolor="white", bordercolor="white", lightcolor=TEMA["garis"],
                    darkcolor=TEMA["garis"], arrowsize=12, relief="flat")
        s.map("Vertical.TScrollbar", background=[("active", TEMA["redup"])])
        s.layout("Vertical.TScrollbar", [("Vertical.Scrollbar.trough", {"sticky": "ns", "children": [("Vertical.Scrollbar.thumb", {"expand": "1", "sticky": "nswe"})]})])
        s.configure("Prog.Horizontal.TProgressbar", troughcolor="#e3eae7", bordercolor="#e3eae7", background=TEMA["biru"],
                    lightcolor=TEMA["biru"], darkcolor=TEMA["biru"], thickness=8)
        self.root.option_add("*TCombobox*Listbox.font", (F, 10))
        self.root.option_add("*TCombobox*Listbox.selectBackground", TEMA["utama"])
