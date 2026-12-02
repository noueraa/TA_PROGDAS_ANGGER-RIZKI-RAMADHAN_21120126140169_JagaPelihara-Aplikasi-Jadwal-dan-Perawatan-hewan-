"""
MODUL 8: GUI Programming (Tkinter) - perakit utama.
Setiap bagian tampilan ada di modulnya sendiri (gaya, pembantu, animasi, panel_*);
kelas JagaPeliharaGUI hanya menyatukannya dan memanggil logika lewat self.pengelola.
"""

import tkinter as tk
from tkinter import messagebox, ttk

from logika.konfigurasi import APP_TITLE
from logika.pengelola import PengelolaJadwal
from logika.utilitas import format_rupiah

from .animasi import AnimasiMixin
from .gaya import GayaMixin
from .panel_antrean import AntreanMixin
from .panel_form import FormMixin
from .panel_header import HeaderMixin
from .panel_riwayat import RiwayatMixin
from .pembantu import PembantuMixin
from .tema import TEMA


class JagaPeliharaGUI(GayaMixin, PembantuMixin, AnimasiMixin, HeaderMixin, FormMixin, AntreanMixin, RiwayatMixin):
    """Kelas utama: merakit semua bagian tampilan (mixin) dan menghubungkannya ke PengelolaJadwal."""

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title(APP_TITLE)
        self.font_dasar = self._pilih_font()
        self._atur_jendela()
        self._atur_gaya()
        self.pengelola = PengelolaJadwal()  # seluruh logika jadwal ada di logika/pengelola.py
        self._toast_aktif: tk.Label | None = None
        self._mata_tutup, self._offset_lompat, self._id_lompat, self._id_progres = False, 0, 0, None
        self.pengelola.isi_contoh_awal()
        self.konfirmasi_selesai = tk.BooleanVar(self.root, value=True)
        self.tampilkan_waktu_antrean = tk.BooleanVar(self.root, value=True)
        self.tinggi_antrean = 152
        self._bangun_antarmuka()
        self.perbarui_tampilan()
        self._perbarui_jam()
        self.root.after(3000, self._kedip)
        self.root.bind("<Control-z>", lambda _: self.aksi_undo())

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

    def aksi_undo(self) -> None:
        aksi_berikutnya = self.pengelola.aksi_undo_berikutnya()
        if aksi_berikutnya is None:
            messagebox.showinfo("Undo", "Stack kosong: tidak ada aksi untuk dibatalkan.", parent=self.root)
            return
        if aksi_berikutnya["aksi"] == "selesai":
            nama = aksi_berikutnya["item"].nama_hewan
            if not messagebox.askyesno(
                "Kembalikan ke antrean?",
                f"Apakah Anda ingin mengembalikan perawatan {nama} ke antrean perawatan?",
                parent=self.root,
            ):
                return
        jenis_aksi, item = self.pengelola.undo()
        if jenis_aksi is None:
            messagebox.showinfo("Undo", "Stack kosong: tidak ada aksi untuk dibatalkan.", parent=self.root)
            return
        pesan = "Undo berhasil."
        if jenis_aksi == "selesai" and item is not None:
            pesan = f"Undo: {item.nama_hewan} kembali ke antrean perawatan."
        elif jenis_aksi == "hapus" and item is not None:
            pesan = f"Undo: riwayat {item.nama_hewan} dipulihkan."
        elif jenis_aksi == "ubah" and item is not None:
            pesan = f"Undo: perubahan jadwal {item.nama_hewan} dibatalkan."
        self.perbarui_tampilan()
        self._toast(pesan, TEMA["amber"])

    def perbarui_tampilan(self) -> None:
        antre = self.pengelola.daftar_antrean()
        total_pakan, total_biaya = self.pengelola.hitung_total_harian()
        self.lbl_antre.config(text=f"{len(antre)} Jadwal"); self.lbl_pakan.config(text=f"{total_pakan:.1f} gram"); self.lbl_biaya.config(text=format_rupiah(total_biaya))
        teks_st, persen, kunci_warna = self.pengelola.cek_status_perawatan(len(antre), len(self.pengelola.riwayat_selesai))
        warna = TEMA[kunci_warna]  # logika mengembalikan kunci warna; GUI yang memilih kode warnanya
        self.lbl_status.config(text=teks_st, fg=warna); self._animasi_progres(persen, warna)

        for w in self.area_antrean.isi.winfo_children(): w.destroy()
        if not antre:
            tk.Label(self.area_antrean.isi, text="Antrean kosong. Tambahkan jadwal lewat form di sebelah kiri.", bg="white", fg=TEMA["redup"],
                     font=self._f(10), pady=24).pack(fill=tk.X)
        for no, p in enumerate(antre, start=1):
            self._buat_tiket(self.area_antrean.isi, no, p)
        self.area_antrean.ke_atas()

        self._isi_tabel(); self._gambar_grafik()
