"""
MODUL 8: Panel riwayat perawatan: tabel, grafik, pencarian, hapus, dan ekspor CSV.
"""

import csv
import tkinter as tk
from datetime import datetime
from tkinter import filedialog, messagebox, ttk

from logika.utilitas import format_rupiah

from .helper import gambar_rect_bulat
from .komponen import KontrolSegmen, TombolBulat
from .tema import PALET_HEWAN, TEMA


class RiwayatMixin:
    """Riwayat selesai dalam dua tampilan (tabel / grafik)."""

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
        kolom = ("kode", "hewan", "nama", "usia", "aktivitas", "masuk", "keluar", "berat", "pakan", "biaya")
        judul = {"kode": "Kode", "hewan": "Hewan", "nama": "Nama", "usia": "Usia", "aktivitas": "Aktivitas",
                 "masuk": "Waktu masuk", "keluar": "Waktu keluar", "berat": "Berat", "pakan": "Pakan", "biaya": "Biaya"}
        lebar = {"kode": 66, "hewan": 80, "nama": 90, "usia": 105, "aktivitas": 160, "masuk": 130, "keluar": 130,
                 "berat": 70, "pakan": 80, "biaya": 100}
        rata = {"kode": "center", "hewan": "center", "berat": "center", "pakan": "center", "biaya": "e", "masuk": "center", "keluar": "center"}
        self.tabel = ttk.Treeview(self.wadah_tabel, columns=kolom, show="headings", selectmode="browse")
        for k in kolom:
            self.tabel.heading(k, text=judul[k], anchor=rata.get(k, "w"))
            self.tabel.column(k, width=lebar[k], anchor=rata.get(k, "w"))
        self.tabel.tag_configure("genap", background=TEMA["utama_tipis"])
        self.tabel.bind("<Delete>", lambda _: self.aksi_hapus_riwayat())
        bar = ttk.Scrollbar(self.wadah_tabel, orient="vertical", command=self.tabel.yview)
        bar_x = ttk.Scrollbar(self.wadah_tabel, orient="horizontal", command=self.tabel.xview)
        self.tabel.configure(yscrollcommand=bar.set, xscrollcommand=bar_x.set)
        bar_x.pack(side=tk.BOTTOM, fill=tk.X)
        bar.pack(side=tk.RIGHT, fill=tk.Y)
        self.tabel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        self.lbl_kosong = tk.Label(self.tabel, text="", bg="white", fg=TEMA["redup"], font=self._f(10), justify="center")

        # Tampilan 2: grafik batang (disembunyikan dulu, muncul saat tab "Grafik per hewan" dipilih)
        self.canvas_grafik = tk.Canvas(f_h, bg="white", highlightthickness=0, bd=0)
        self.canvas_grafik.bind("<Configure>", self._gambar_grafik)
        self.var_cari.trace_add("write", lambda *_: self._isi_tabel())

    def _isi_tabel(self) -> None:
        self.tabel.delete(*self.tabel.get_children())
        tampil = self.pengelola.riwayat_terfilter(self.var_cari.get())
        for n, p in enumerate(tampil):
            pakan = f"{p.hitung_pakan_gram()} g" if p.hitung_pakan_gram() > 0 else "-"
            self.tabel.insert("", tk.END, tags=("genap",) if n % 2 else (),
                              values=(p.kode, p.jenis_hewan, p.nama_hewan, p.kategori_usia(), p.aktivitas,
                                      self._format_waktu(p.masuk_pada), self._format_waktu(p.keluar_pada),
                                      f"{p.get_berat_kg():.1f} kg", pakan, format_rupiah(p.estimasi_biaya())))
        if tampil:
            self.lbl_kosong.place_forget()
        else:
            if self.pengelola.riwayat_selesai: teks = f"Tidak ada riwayat yang cocok dengan '{self.var_cari.get().strip()}'."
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
        rekap = self.pengelola.hitung_rekap_per_jenis()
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

    def aksi_hapus_riwayat(self) -> None:
        pilih = self.tabel.selection()
        if not pilih:
            self._toast("Pilih satu baris riwayat dulu.", TEMA["amber"])
            return
        item = self.pengelola.hapus_riwayat(str(self.tabel.item(pilih[0], "values")[0]))
        if item:
            self.perbarui_tampilan()
            self._toast(f"Riwayat {item.nama_hewan} dihapus. Tekan Undo untuk memulihkan.", TEMA["koral"])

    def aksi_ekspor_csv(self) -> None:
        """Menyimpan seluruh riwayat selesai ke file CSV (pemisah titik koma, cocok untuk Excel versi Indonesia)."""
        if not self.pengelola.riwayat_selesai:
            self._toast("Belum ada riwayat untuk diekspor.", TEMA["amber"])
            return
        path = filedialog.asksaveasfilename(title="Ekspor riwayat ke CSV", defaultextension=".csv",
                                            initialfile=f"riwayat_jagapelihara_{datetime.now():%Y%m%d}.csv",
                                            filetypes=[("File CSV", "*.csv"), ("Semua file", "*.*")])
        if not path: return
        try:
            with open(path, "w", newline="", encoding="utf-8-sig") as f:
                tulis = csv.writer(f, delimiter=";")
                tulis.writerow(["Kode", "Hewan", "Nama", "Usia", "Aktivitas", "Waktu Masuk", "Waktu Keluar", "Berat (kg)", "Pakan (g)", "Biaya (Rp)"])
                for p in self.pengelola.riwayat_selesai:
                    tulis.writerow([p.kode, p.jenis_hewan, p.nama_hewan, p.kategori_usia(), p.aktivitas,
                                    self._format_waktu(p.masuk_pada), self._format_waktu(p.keluar_pada), p.get_berat_kg(),
                                    p.hitung_pakan_gram(), int(p.estimasi_biaya())])
        except OSError as err:
            messagebox.showerror("Gagal Ekspor", f"File tidak bisa disimpan:\n{err}")
            return
        self._toast(f"Riwayat diekspor ({len(self.pengelola.riwayat_selesai)} baris).")
