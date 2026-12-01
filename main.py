"""
JagaPelihara - Jadwal Makan, Kebersihan & Antrean Perawatan Hewan Peliharaan (Modul 1-8)
Tampilan baru: logika Modul 1-7 tidak diubah, hanya GUI (Modul 8) yang dipercantik.
"""

from abc import ABC, abstractmethod
import csv
from datetime import datetime
import random
import tkinter as tk
from tkinter import font as tkfont
from tkinter import filedialog, messagebox, ttk

# === MODUL 1: VARIABEL, TIPE DATA, DAN ARRAY (LIST & DICT) ===
APP_TITLE: str = "JagaPelihara - Jadwal & Antrean Perawatan Hewan Peliharaan"
MODE_AKTIF: bool = True
PILIHAN_HEWAN: list[str] = ["Kucing", "Anjing", "Kelinci", "Hamster", "Burung"]
FAKTOR_PAKAN: dict[str, float] = {"Kucing": 1.0, "Anjing": 1.1, "Kelinci": 1.2, "Hamster": 0.4, "Burung": 0.5}
AKTIVITAS_MUDA: list[str] = ["Pakan Anak (3x/hari)", "Minum & Vitamin", "Bersih Kotak Pasir", "Cek Vaksin Awal"]
AKTIVITAS_DEWASA: list[str] = ["Pakan Harian", "Grooming / Mandi", "Bersih Kandang & Pasir", "Potong Kuku & Obat"]
HARI: list[str] = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"]
BULAN: list[str] = ["Januari", "Februari", "Maret", "April", "Mei", "Juni", "Juli", "Agustus", "September", "Oktober", "November", "Desember"]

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


# === MODUL 4: FUNCTION & METHOD ===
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


def format_tanggal(sekarang: datetime) -> str:
    return f"{HARI[sekarang.weekday()]}, {sekarang.day:02d} {BULAN[sekarang.month - 1]} {sekarang.year}"


# === MODUL 5 & 6: OOP I & II (CLASS, INHERITANCE, ABSTRACTION, POLYMORPHISM, ENCAPSULATION) ===
class PerawatanHewan(ABC):
    """Abstract Class (Abstraction) dengan modifier public, _protected, dan __private."""

    def __init__(self, kode: str, jenis_hewan: str, nama_hewan: str, aktivitas: str, berat_kg: float, prioritas: bool) -> None:
        self.kode = kode                      # Public
        self.jenis_hewan = jenis_hewan        # Public
        self.nama_hewan = nama_hewan.strip()  # Public
        self.aktivitas = aktivitas            # Public
        self._prioritas = prioritas           # Protected
        self.__berat_kg = 0.0                 # Private
        self.set_berat_kg(berat_kg)           # Encapsulation via Setter

    def is_prioritas(self) -> bool: return self._prioritas
    def get_berat_kg(self) -> float: return self.__berat_kg

    def set_berat_kg(self, nilai: float) -> None:
        if nilai <= 0:
            raise ValueError("Berat badan hewan tidak boleh <= 0.")
        self.__berat_kg = float(nilai)

    @abstractmethod
    def kategori_usia(self) -> str: pass
    @abstractmethod
    def hitung_pakan_gram(self) -> float: pass
    @abstractmethod
    def estimasi_biaya(self) -> float: pass


class HewanMuda(PerawatanHewan):
    """Inheritance & Polymorphism: hewan muda butuh porsi pakan/kg lebih tinggi."""
    def kategori_usia(self) -> str: return "Hewan Muda"

    def hitung_pakan_gram(self) -> float:
        if "Pakan" not in self.aktivitas: return 0.0
        return round(self.get_berat_kg() * 35.0 * FAKTOR_PAKAN.get(self.jenis_hewan, 1.0), 1)

    def estimasi_biaya(self) -> float:
        if "Vaksin" in self.aktivitas: return 85000.0
        return 15000.0 if "Vitamin" in self.aktivitas else 10000.0


class HewanDewasa(PerawatanHewan):
    """Inheritance & Polymorphism: fokus perawatan rutin seperti grooming & kebersihan."""
    def kategori_usia(self) -> str: return "Hewan Dewasa"

    def hitung_pakan_gram(self) -> float:
        if "Pakan" not in self.aktivitas: return 0.0
        return round(self.get_berat_kg() * 25.0 * FAKTOR_PAKAN.get(self.jenis_hewan, 1.0), 1)

    def estimasi_biaya(self) -> float:
        if "Grooming" in self.aktivitas: return 50000.0
        return 25000.0 if "Kuku" in self.aktivitas else 12000.0


# === MODUL 7: STRUKTUR DATA STACK (LIFO) & QUEUE (FIFO) ===
class QueuePerawatan:
    """Queue (FIFO): jadwal perawatan yang masuk duluan dikerjakan lebih dulu."""
    def __init__(self) -> None: self.__antrean: list[PerawatanHewan] = []
    def enqueue(self, item: PerawatanHewan) -> None: self.__antrean.append(item)
    def dequeue(self) -> PerawatanHewan | None: return None if not self.__antrean else self.__antrean.pop(0)
    def semua(self) -> list[PerawatanHewan]: return list(self.__antrean)


class StackRiwayat:
    """Stack (LIFO): menyimpan riwayat aksi terakhir untuk fitur Undo."""
    def __init__(self) -> None: self.__tumpukan: list[dict] = []
    def push(self, aksi: dict) -> None: self.__tumpukan.append(aksi)
    def pop(self) -> dict | None: return None if not self.__tumpukan else self.__tumpukan.pop()


# === MODUL 8: KOMPONEN GUI BUATAN SENDIRI (Canvas / Frame) ===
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


# === MODUL 8: GUI PROGRAMMING (TKINTER) + MODUL 2 & 3 (PENGKONDISIAN & PERULANGAN) ===
class JagaPeliharaGUI:
    """Antarmuka grafis, visual bentuk fisik hewan chibi (Canvas), dan pengelola jadwal."""

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title(APP_TITLE)
        self.font_dasar = self._pilih_font()
        self._atur_jendela()
        self._atur_gaya()
        self.queue_jadwal, self.stack_undo, self.riwayat_selesai, self.nomor_urut = QueuePerawatan(), StackRiwayat(), [], 1
        self._toast_aktif: tk.Label | None = None
        self._mata_tutup, self._offset_lompat, self._id_lompat, self._id_progres = False, 0, 0, None
        self._isi_contoh_awal()
        self._bangun_antarmuka()
        self.perbarui_tampilan()
        self._perbarui_jam()
        self.root.after(3000, self._kedip)
        self.root.bind("<Control-z>", lambda _: self.aksi_undo())

    # ---------- Pengaturan jendela, font & gaya ----------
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

    # ---------- Data awal & logika jadwal ----------
    def _isi_contoh_awal(self) -> None:
        self.queue_jadwal.enqueue(HewanMuda(self._buat_kode_unik(), "Kucing", "Mochi", "Pakan Anak (3x/hari)", 1.6, True))
        self.queue_jadwal.enqueue(HewanDewasa(self._buat_kode_unik(), "Anjing", "Bruno", "Grooming / Mandi", 8.5, False))
        self.riwayat_selesai.append(HewanDewasa(self._buat_kode_unik(), "Kelinci", "Snowy", "Pakan Harian", 2.4, False))

    def _buat_kode_unik(self) -> str:
        """MODUL 3 (Simulasi DO-WHILE): membuat kode jadwal unik, dieksekusi minimal 1x."""
        while True:
            kode = f"JP-{self.nomor_urut:03d}"
            self.nomor_urut += 1
            if not any(p.kode == kode for p in self.queue_jadwal.semua() + self.riwayat_selesai):
                return kode

    def _cari_riwayat_by_kode(self, kode_cari: str) -> int:
        """MODUL 3 (Perulangan WHILE): mencari indeks jadwal di daftar riwayat."""
        i = 0
        while i < len(self.riwayat_selesai):
            if self.riwayat_selesai[i].kode == kode_cari: return i
            i += 1
        return -1

    def _hitung_total_harian(self) -> tuple[float, float]:
        """MODUL 3 (Perulangan FOR): menjumlahkan takaran pakan (gram) & estimasi biaya."""
        total_pakan, total_biaya = 0.0, 0.0
        for item in self.riwayat_selesai:
            total_pakan += item.hitung_pakan_gram()
            total_biaya += item.estimasi_biaya()
        return total_pakan, total_biaya

    def _cek_status_perawatan(self, jml_antre: int, jml_selesai: int) -> tuple[str, float, str]:
        """MODUL 2 (Pengkondisian IF / ELIF / ELSE): mengevaluasi progres perawatan hari ini."""
        persen = (jml_selesai / max(1, jml_antre + jml_selesai)) * 100.0
        if jml_antre == 0 and jml_selesai > 0: return "Semua Terurus! (100%)", 100.0, TEMA["hijau"]
        elif persen >= 50.0: return f"Hampir Selesai ({persen:.0f}%)", persen, TEMA["biru"]
        else: return f"Perlu Diurus ({persen:.0f}%)", persen, TEMA["amber"]

    # ---------- Pembantu tampilan ----------
    def _buat_panel(self, parent: tk.Widget) -> tk.Frame:
        return tk.Frame(parent, bg="white", highlightthickness=1, highlightbackground=TEMA["garis"], padx=16, pady=14)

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

    # ---------- Animasi ----------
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

    # ---------- Gambar hewan chibi ----------
    def _gambar_bentuk_hewan(self, *_) -> None:
        """Menggambar bentuk fisik hewan peliharaan bergaya chibi pastel di Canvas."""
        c, jenis = self.canvas_hewan, self.combo_hewan.get()
        nama = self.entry_nama.get().strip() or "(Tanpa Nama)"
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
        if self._mata_tutup:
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
        c.move("hewan", lebar / 2 - 85 * SKALA_HEWAN, 4 + self._offset_lompat)

        # Label nama dalam "pil" putih
        teks = f"{jenis}: {nama}" if len(nama) <= 18 else f"{jenis}: {nama[:17]}..."
        id_teks = c.create_text(lebar / 2, tinggi - 15, text=teks, fill=TEMA["utama_gelap"], font=self._f(9, True))
        x1, y1, x2, y2 = c.bbox(id_teks)
        c.tag_lower(gambar_rect_bulat(c, x1 - 10, y1 - 3, x2 + 10, y2 + 3, 9, fill="white", outline=""), id_teks)

    # ---------- Bangun antarmuka ----------
    def _bangun_antarmuka(self) -> None:
        self._bangun_header()
        tk.Frame(self.root, bg=TEMA["madu"], height=3).pack(fill=tk.X)

        atas = tk.Frame(self.root, bg=TEMA["latar"]); atas.pack(fill=tk.X, padx=9, pady=(12, 8))
        for c in range(4): atas.columnconfigure(c, weight=1, uniform="k")
        self.lbl_antre = self._buat_kartu(atas, 0, "Antrean perawatan (Queue)", TEMA["biru"])
        self.lbl_pakan = self._buat_kartu(atas, 1, "Pakan diberikan hari ini", TEMA["utama"])
        self.lbl_biaya = self._buat_kartu(atas, 2, "Estimasi biaya perawatan", TEMA["ungu"])
        k_prog = tk.Frame(atas, bg="white", highlightthickness=1, highlightbackground=TEMA["garis"]); k_prog.grid(row=0, column=3, sticky="nsew", padx=5)
        isi_prog = tk.Frame(k_prog, bg="white"); isi_prog.pack(fill=tk.BOTH, expand=True, padx=12, pady=8)
        tk.Label(isi_prog, text="Progres perawatan", bg="white", fg=TEMA["redup"], font=self._f(9)).pack(anchor="w")
        self.lbl_status = tk.Label(isi_prog, text="Perlu Diurus", bg="white", fg=TEMA["amber"], font=self._f(13, True)); self.lbl_status.pack(anchor="w")
        self.pb_progres = ttk.Progressbar(isi_prog, maximum=100, style="Prog.Horizontal.TProgressbar"); self.pb_progres.pack(fill=tk.X, pady=(6, 2))

        utama = tk.Frame(self.root, bg=TEMA["latar"]); utama.pack(fill=tk.BOTH, expand=True, padx=14, pady=(0, 14))
        utama.columnconfigure(0, weight=0, minsize=390); utama.columnconfigure(1, weight=1); utama.rowconfigure(0, weight=1)
        kiri = tk.Frame(utama, bg=TEMA["latar"]); kiri.grid(row=0, column=0, sticky="nsew", padx=(0, 12))
        kanan = tk.Frame(utama, bg=TEMA["latar"]); kanan.grid(row=0, column=1, sticky="nsew")
        kanan.columnconfigure(0, weight=1); kanan.rowconfigure(1, weight=1)

        self._bangun_form(kiri)
        self._bangun_antrean(kanan)
        self._bangun_riwayat(kanan)
        self._gambar_bentuk_hewan()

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

    def _bangun_form(self, kiri: tk.Frame) -> None:
        f_in = self._buat_panel(kiri); f_in.pack(fill=tk.BOTH, expand=True)
        self._judul_kartu(f_in, "Tambah jadwal", "Gambar hewan ikut berubah sesuai pilihan")
        self.canvas_hewan = tk.Canvas(f_in, height=148, highlightthickness=0, bd=0)
        self.canvas_hewan.pack(fill=tk.X, pady=(10, 10))
        self.canvas_hewan.bind("<Configure>", self._gambar_bentuk_hewan)

        self.var_usia = tk.StringVar(value="Muda")
        KontrolSegmen(f_in, self.var_usia, [("Muda", "Hewan muda"), ("Dewasa", "Hewan dewasa")], self._ganti_aktivitas, self._f(10, True)).pack(fill=tk.X, pady=(0, 10))

        baris1 = tk.Frame(f_in, bg="white"); baris1.pack(fill=tk.X, pady=(0, 8))
        for c in (0, 1): baris1.columnconfigure(c, weight=1, uniform="f")
        k1 = tk.Frame(baris1, bg="white"); k1.grid(row=0, column=0, sticky="nsew", padx=(0, 6))
        k2 = tk.Frame(baris1, bg="white"); k2.grid(row=0, column=1, sticky="nsew", padx=(6, 0))
        self._buat_label_field(k1, "Jenis hewan")
        self.combo_hewan = ttk.Combobox(k1, state="readonly", values=PILIHAN_HEWAN, font=self._f(10)); self.combo_hewan.current(0)
        self.combo_hewan.bind("<<ComboboxSelected>>", self._saat_pilih_hewan)
        self.combo_hewan.pack(fill=tk.X)
        self.entry_nama = self._buat_input(k2, "Nama peliharaan", "Mochi")
        self.entry_nama.bind("<KeyRelease>", self._gambar_bentuk_hewan)
        self.entry_nama.bind("<Return>", lambda _: self.aksi_tambah_jadwal())

        baris2 = tk.Frame(f_in, bg="white"); baris2.pack(fill=tk.X, pady=(0, 8))
        self._buat_label_field(baris2, "Jenis aktivitas")
        self.combo_akt = ttk.Combobox(baris2, state="readonly", values=AKTIVITAS_MUDA, font=self._f(10)); self.combo_akt.current(0)
        self.combo_akt.bind("<<ComboboxSelected>>", lambda _: self.combo_akt.selection_clear())
        self.combo_akt.pack(fill=tk.X)

        baris3 = tk.Frame(f_in, bg="white"); baris3.pack(fill=tk.X, pady=(0, 10))
        for c in (0, 1): baris3.columnconfigure(c, weight=1, uniform="g")
        k3 = tk.Frame(baris3, bg="white"); k3.grid(row=0, column=0, sticky="nsew", padx=(0, 6))
        k4 = tk.Frame(baris3, bg="white"); k4.grid(row=0, column=1, sticky="nsew", padx=(6, 0))
        self.entry_berat = self._buat_input(k3, "Berat badan (kg)")
        self.entry_berat.bind("<Return>", lambda _: self.aksi_tambah_jadwal())
        self._buat_label_field(k4, "Prioritas")
        self.var_prioritas = tk.BooleanVar(value=False)
        tk.Checkbutton(k4, text="Mendesak", variable=self.var_prioritas, indicatoron=False, bg=TEMA["isian"], fg=TEMA["koral"],
                       selectcolor=TEMA["koral_muda"], activebackground=TEMA["koral_muda"], activeforeground=TEMA["koral"],
                       relief=tk.FLAT, bd=0, highlightthickness=1, highlightbackground=TEMA["garis"], font=self._f(10, True),
                       cursor="hand2", pady=5).pack(fill=tk.X)

        TombolBulat(f_in, "+ Masukkan ke Antrean (Enqueue)", self.aksi_tambah_jadwal, TEMA["utama"], font=self._f(10, True), tinggi=42).pack(fill=tk.X)

    def _bangun_antrean(self, kanan: tk.Frame) -> None:
        f_q = self._buat_panel(kanan); f_q.grid(row=0, column=0, sticky="ew", pady=(0, 12))
        kepala = self._judul_kartu(f_q, "Antrean perawatan", "Queue (FIFO): yang masuk duluan dikerjakan duluan")
        TombolBulat(kepala, "Selesaikan terdepan (Dequeue)", self.aksi_proses_terdepan, TEMA["hijau"], font=self._f(10, True),
                    tinggi=34, lebar=220).pack(side=tk.RIGHT)
        self.area_antrean = AreaGulir(f_q, "white", tinggi=152)
        self.area_antrean.pack(fill=tk.X, pady=(10, 0))

    def _bangun_riwayat(self, kanan: tk.Frame) -> None:
        f_h = self._buat_panel(kanan); f_h.grid(row=1, column=0, sticky="nsew")
        kepala = self._judul_kartu(f_h, "Riwayat perawatan selesai", "Yang terbaru ada di paling atas")
        TombolBulat(kepala, "Hapus terpilih", self.aksi_hapus_riwayat, TEMA["koral_muda"], fg=TEMA["koral"], font=self._f(10, True),
                    tinggi=34, lebar=130).pack(side=tk.RIGHT)
        TombolBulat(kepala, "Ekspor CSV", self.aksi_ekspor_csv, TEMA["utama_muda"], fg=TEMA["utama_gelap"], font=self._f(10, True),
                    tinggi=34, lebar=110).pack(side=tk.RIGHT, padx=(0, 8))

        # Baris alat: pilih tampilan (tabel / grafik) + kotak pencarian
        alat = tk.Frame(f_h, bg="white"); alat.pack(fill=tk.X, pady=(10, 8))
        self.var_tampilan = tk.StringVar(value="Tabel")
        KontrolSegmen(alat, self.var_tampilan, [("Tabel", "Tabel"), ("Grafik", "Grafik per hewan")], self._ganti_tampilan, self._f(10, True)).pack(side=tk.LEFT)
        self.var_cari = tk.StringVar()
        self.kotak_cari = tk.Frame(alat, bg="white"); self.kotak_cari.pack(side=tk.RIGHT)
        tk.Label(self.kotak_cari, text="Cari", bg="white", fg=TEMA["redup"], font=self._f(9)).pack(side=tk.LEFT, padx=(0, 6))
        ent_cari = tk.Entry(self.kotak_cari, textvariable=self.var_cari, width=26, relief=tk.FLAT, bd=0, bg=TEMA["isian"], fg=TEMA["teks"],
                            insertbackground=TEMA["teks"], font=self._f(10), highlightthickness=1, highlightbackground=TEMA["garis"],
                            highlightcolor=TEMA["utama"])
        ent_cari.pack(side=tk.LEFT, ipady=5)
        ent_cari.bind("<Escape>", lambda _: self.var_cari.set(""))

        # Tampilan 1: tabel riwayat
        self.wadah_tabel = tk.Frame(f_h, bg="white"); self.wadah_tabel.pack(fill=tk.BOTH, expand=True)
        kolom = ("kode", "hewan", "nama", "usia", "aktivitas", "berat", "pakan", "biaya")
        judul = {"kode": "Kode", "hewan": "Hewan", "nama": "Nama", "usia": "Usia", "aktivitas": "Aktivitas", "berat": "Berat", "pakan": "Pakan", "biaya": "Biaya"}
        lebar = {"kode": 66, "hewan": 80, "nama": 90, "usia": 105, "aktivitas": 170, "berat": 70, "pakan": 80, "biaya": 100}
        rata = {"kode": "center", "hewan": "center", "berat": "center", "pakan": "center", "biaya": "e"}
        self.tabel = ttk.Treeview(self.wadah_tabel, columns=kolom, show="headings", selectmode="browse")
        for k in kolom:
            self.tabel.heading(k, text=judul[k], anchor=rata.get(k, "w"))
            self.tabel.column(k, width=lebar[k], anchor=rata.get(k, "w"))
        self.tabel.tag_configure("genap", background=TEMA["utama_tipis"])
        self.tabel.bind("<Delete>", lambda _: self.aksi_hapus_riwayat())
        bar = ttk.Scrollbar(self.wadah_tabel, orient="vertical", command=self.tabel.yview)
        self.tabel.configure(yscrollcommand=bar.set)
        bar.pack(side=tk.RIGHT, fill=tk.Y)
        self.tabel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        self.lbl_kosong = tk.Label(self.tabel, text="", bg="white", fg=TEMA["redup"], font=self._f(10), justify="center")

        # Tampilan 2: grafik batang (disembunyikan dulu, muncul saat tab "Grafik per hewan" dipilih)
        self.canvas_grafik = tk.Canvas(f_h, bg="white", highlightthickness=0, bd=0)
        self.canvas_grafik.bind("<Configure>", self._gambar_grafik)
        self.var_cari.trace_add("write", lambda *_: self._isi_tabel())

    # ---------- Kartu tiket antrean ----------
    def _buat_tiket(self, parent: tk.Frame, no: int, p: PerawatanHewan) -> None:
        mendesak, terdepan = p.is_prioritas(), no == 1
        aksen = TEMA["koral"] if mendesak else TEMA["biru"]
        latar = TEMA["utama_tipis"] if terdepan else "white"
        t = tk.Frame(parent, bg=latar, highlightthickness=1, highlightbackground=TEMA["utama"] if terdepan else TEMA["garis"])
        t.pack(fill=tk.X, pady=(0, 6))
        tk.Frame(t, bg=aksen, width=5).pack(side=tk.LEFT, fill=tk.Y)
        tk.Label(t, text=str(no), bg=latar, fg=aksen, font=self._f(14, True), width=3).pack(side=tk.LEFT)

        utama, garis = PALET_HEWAN.get(p.jenis_hewan, PALET_HEWAN["Kucing"])
        av = tk.Canvas(t, width=36, height=36, bg=latar, highlightthickness=0)
        av.create_oval(2, 2, 34, 34, fill=utama, outline=garis, width=2)
        av.create_text(18, 18, text=p.jenis_hewan[:1], fill="#3b2f2f", font=self._f(11, True))
        av.pack(side=tk.LEFT, padx=(0, 10), pady=8)

        kanan = tk.Frame(t, bg=latar); kanan.pack(side=tk.RIGHT, padx=10)
        tk.Label(kanan, text=p.kode, bg=latar, fg=TEMA["redup"], font=self._f(9)).pack(anchor="e")
        pil = tk.Frame(kanan, bg=latar); pil.pack(anchor="e", pady=(2, 0))
        if terdepan:
            tk.Label(pil, text="Giliran berikutnya", bg=TEMA["utama_muda"], fg=TEMA["utama_gelap"], font=self._f(8, True), padx=8).pack(side=tk.LEFT)
        if mendesak:
            tk.Label(pil, text="Mendesak", bg=TEMA["koral_muda"], fg=TEMA["koral"], font=self._f(8, True), padx=8).pack(side=tk.LEFT, padx=(4, 0))

        info = tk.Frame(t, bg=latar); info.pack(side=tk.LEFT, fill=tk.X, expand=True, pady=6)
        baris = tk.Frame(info, bg=latar); baris.pack(anchor="w")
        tk.Label(baris, text=p.nama_hewan, bg=latar, fg=TEMA["teks"], font=self._f(11, True)).pack(side=tk.LEFT)
        tk.Label(baris, text=f"  {p.jenis_hewan}", bg=latar, fg=TEMA["redup"], font=self._f(9)).pack(side=tk.LEFT)
        tk.Label(info, text=p.aktivitas, bg=latar, fg=TEMA["redup"], font=self._f(9)).pack(anchor="w")

    # ---------- Aksi pengguna ----------
    def _ganti_aktivitas(self) -> None:
        self.combo_akt["values"] = AKTIVITAS_MUDA if self.var_usia.get() == "Muda" else AKTIVITAS_DEWASA
        self.combo_akt.current(0)

    def _saat_pilih_hewan(self, *_) -> None:
        self.combo_hewan.selection_clear()
        self._gambar_bentuk_hewan()

    def aksi_tambah_jadwal(self) -> None:
        try:
            nama = self.entry_nama.get().strip()
            if not nama: raise ValueError("Nama peliharaan tidak boleh kosong!")
            brt = validasi_berat(self.entry_berat.get())
            kode, hwn, akt, prio = self._buat_kode_unik(), self.combo_hewan.get(), self.combo_akt.get(), self.var_prioritas.get()
            item: PerawatanHewan = HewanMuda(kode, hwn, nama, akt, brt, prio) if self.var_usia.get() == "Muda" else HewanDewasa(kode, hwn, nama, akt, brt, prio)
            self.queue_jadwal.enqueue(item)
            self.entry_berat.delete(0, tk.END); self.var_prioritas.set(False); self.perbarui_tampilan(); self._lompat()
            self._toast(f"{nama} masuk antrean ({kode}).")
        except ValueError as err:
            messagebox.showwarning("Input Tidak Valid", str(err))

    def aksi_proses_terdepan(self) -> None:
        item = self.queue_jadwal.dequeue()
        if not item:
            messagebox.showinfo("Antrean Kosong", "Semua perawatan hewan hari ini sudah selesai!")
            return
        self.riwayat_selesai.append(item); self.stack_undo.push({"aksi": "selesai", "item": item}); self.perbarui_tampilan()
        self._toast(f"Selesai: {item.aktivitas} untuk {item.nama_hewan}.")

    def aksi_hapus_riwayat(self) -> None:
        pilih = self.tabel.selection()
        if not pilih:
            self._toast("Pilih satu baris riwayat dulu.", TEMA["amber"])
            return
        idx = self._cari_riwayat_by_kode(str(self.tabel.item(pilih[0], "values")[0]))
        if idx != -1:
            item = self.riwayat_selesai.pop(idx)
            self.stack_undo.push({"aksi": "hapus", "item": item, "indeks": idx}); self.perbarui_tampilan()
            self._toast(f"Riwayat {item.nama_hewan} dihapus. Tekan Undo untuk memulihkan.", TEMA["koral"])

    def aksi_undo(self) -> None:
        aksi = self.stack_undo.pop()
        if not aksi:
            messagebox.showinfo("Undo", "Stack kosong: tidak ada aksi untuk dibatalkan.")
            return
        pesan = "Undo berhasil."
        if aksi["aksi"] == "selesai":
            idx = self._cari_riwayat_by_kode(aksi["item"].kode)
            if idx != -1:
                self.queue_jadwal.enqueue(self.riwayat_selesai.pop(idx))
                pesan = f"Undo: {aksi['item'].nama_hewan} kembali ke antrean."
        elif aksi["aksi"] == "hapus":
            self.riwayat_selesai.insert(aksi["indeks"], aksi["item"])
            pesan = f"Undo: riwayat {aksi['item'].nama_hewan} dipulihkan."
        self.perbarui_tampilan()
        self._toast(pesan, TEMA["amber"])

    def _riwayat_terfilter(self) -> list[PerawatanHewan]:
        """MODUL 3 (Perulangan FOR + IF): menyaring riwayat (terbaru dulu) berdasarkan kata kunci pencarian."""
        kata, hasil = self.var_cari.get().strip().lower(), []
        for p in reversed(self.riwayat_selesai):
            teks = f"{p.kode} {p.jenis_hewan} {p.nama_hewan} {p.aktivitas} {p.kategori_usia()}".lower()
            if kata in teks: hasil.append(p)
        return hasil

    def _hitung_rekap_per_jenis(self) -> dict[str, tuple[int, float, float]]:
        """MODUL 3 (Perulangan FOR) + MODUL 1 (dict): merekap jumlah, biaya, dan pakan per jenis hewan."""
        rekap: dict[str, tuple[int, float, float]] = {}
        for item in self.riwayat_selesai:
            jml, biaya, pakan = rekap.get(item.jenis_hewan, (0, 0.0, 0.0))
            rekap[item.jenis_hewan] = (jml + 1, biaya + item.estimasi_biaya(), pakan + item.hitung_pakan_gram())
        return rekap

    def _isi_tabel(self) -> None:
        self.tabel.delete(*self.tabel.get_children())
        tampil = self._riwayat_terfilter()
        for n, p in enumerate(tampil):
            pakan = f"{p.hitung_pakan_gram()} g" if p.hitung_pakan_gram() > 0 else "-"
            self.tabel.insert("", tk.END, tags=("genap",) if n % 2 else (),
                              values=(p.kode, p.jenis_hewan, p.nama_hewan, p.kategori_usia(), p.aktivitas, f"{p.get_berat_kg():.1f} kg", pakan, format_rupiah(p.estimasi_biaya())))
        if tampil:
            self.lbl_kosong.place_forget()
        else:
            if self.riwayat_selesai: teks = f"Tidak ada riwayat yang cocok dengan '{self.var_cari.get().strip()}'."
            else: teks = "Belum ada perawatan yang selesai.\nSelesaikan antrean terdepan untuk mengisi riwayat."
            self.lbl_kosong.config(text=teks)
            self.lbl_kosong.place(relx=0.5, rely=0.55, anchor="center")

    def _ganti_tampilan(self) -> None:
        if self.var_tampilan.get() == "Tabel":
            self.canvas_grafik.pack_forget()
            self.wadah_tabel.pack(fill=tk.BOTH, expand=True); self.kotak_cari.pack(side=tk.RIGHT)
        else:
            self.wadah_tabel.pack_forget(); self.kotak_cari.pack_forget()
            self.canvas_grafik.pack(fill=tk.BOTH, expand=True)
            self._gambar_grafik()

    def _gambar_grafik(self, *_) -> None:
        """Grafik batang horizontal: total biaya perawatan per jenis hewan (dari riwayat selesai)."""
        c = self.canvas_grafik
        c.delete("all")
        lebar, tinggi = max(c.winfo_width(), 320), max(c.winfo_height(), 120)
        rekap = self._hitung_rekap_per_jenis()
        if not rekap:
            c.create_text(lebar / 2, tinggi / 2, text="Belum ada data untuk digrafikkan.\nSelesaikan antrean terdepan dulu.",
                          fill=TEMA["redup"], font=self._f(10), justify="center")
            return
        c.create_text(4, 10, text="Total biaya per jenis hewan (label: biaya | pakan | jumlah perawatan)", anchor="w", fill=TEMA["redup"], font=self._f(9))
        urut = sorted(rekap.items(), key=lambda kv: kv[1][1], reverse=True)
        maks_biaya = max(v[1] for _, v in urut) or 1.0
        x0, ruang_label = 100, 190
        maks_panjang = max(40, lebar - x0 - ruang_label)
        tinggi_baris = min(42.0, (tinggi - 30) / len(urut))
        tebal = max(8.0, min(22.0, tinggi_baris - 10))
        for i, (jenis, (jml, biaya, pakan)) in enumerate(urut):
            y = 30 + i * tinggi_baris + tinggi_baris / 2
            utama, garis = PALET_HEWAN.get(jenis, PALET_HEWAN["Kucing"])
            c.create_oval(4, y - 9, 22, y + 9, fill=utama, outline=garis, width=2)
            c.create_text(30, y, text=jenis, anchor="w", fill=TEMA["teks"], font=self._f(10, True))
            gambar_rect_bulat(c, x0, y - tebal / 2, x0 + maks_panjang, y + tebal / 2, tebal / 2, fill=TEMA["utama_tipis"], outline="")
            panjang = max(tebal, maks_panjang * biaya / maks_biaya)
            gambar_rect_bulat(c, x0, y - tebal / 2, x0 + panjang, y + tebal / 2, tebal / 2, fill=garis, outline="")
            c.create_text(x0 + maks_panjang + 10, y, text=f"{format_rupiah(biaya)} | {pakan:.1f} g | {jml}x", anchor="w", fill=TEMA["teks"], font=self._f(9))

    def aksi_ekspor_csv(self) -> None:
        """Menyimpan seluruh riwayat selesai ke file CSV (pemisah titik koma, cocok untuk Excel versi Indonesia)."""
        if not self.riwayat_selesai:
            self._toast("Belum ada riwayat untuk diekspor.", TEMA["amber"])
            return
        path = filedialog.asksaveasfilename(title="Ekspor riwayat ke CSV", defaultextension=".csv",
                                            initialfile=f"riwayat_jagapelihara_{datetime.now():%Y%m%d}.csv",
                                            filetypes=[("File CSV", "*.csv"), ("Semua file", "*.*")])
        if not path: return
        try:
            with open(path, "w", newline="", encoding="utf-8-sig") as f:
                tulis = csv.writer(f, delimiter=";")
                tulis.writerow(["Kode", "Hewan", "Nama", "Usia", "Aktivitas", "Berat (kg)", "Pakan (g)", "Biaya (Rp)"])
                for p in self.riwayat_selesai:
                    tulis.writerow([p.kode, p.jenis_hewan, p.nama_hewan, p.kategori_usia(), p.aktivitas, p.get_berat_kg(), p.hitung_pakan_gram(), int(p.estimasi_biaya())])
        except OSError as err:
            messagebox.showerror("Gagal Ekspor", f"File tidak bisa disimpan:\n{err}")
            return
        self._toast(f"Riwayat diekspor ({len(self.riwayat_selesai)} baris).")

    def perbarui_tampilan(self) -> None:
        antre = self.queue_jadwal.semua()
        total_pakan, total_biaya = self._hitung_total_harian()
        self.lbl_antre.config(text=f"{len(antre)} Jadwal"); self.lbl_pakan.config(text=f"{total_pakan:.1f} gram"); self.lbl_biaya.config(text=format_rupiah(total_biaya))
        teks_st, persen, warna = self._cek_status_perawatan(len(antre), len(self.riwayat_selesai))
        self.lbl_status.config(text=teks_st, fg=warna); self._animasi_progres(persen, warna)

        for w in self.area_antrean.isi.winfo_children(): w.destroy()
        if not antre:
            tk.Label(self.area_antrean.isi, text="Antrean kosong. Tambahkan jadwal lewat form di sebelah kiri.", bg="white", fg=TEMA["redup"],
                     font=self._f(10), pady=24).pack(fill=tk.X)
        for no, p in enumerate(antre, start=1):
            self._buat_tiket(self.area_antrean.isi, no, p)
        self.area_antrean.ke_atas()

        self._isi_tabel(); self._gambar_grafik()


if __name__ == "__main__":
    if MODE_AKTIF:
        akar = tk.Tk(); JagaPeliharaGUI(akar); akar.mainloop()
