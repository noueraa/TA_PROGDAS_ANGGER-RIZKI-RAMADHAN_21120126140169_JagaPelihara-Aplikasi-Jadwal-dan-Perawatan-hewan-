"""
MODUL 2 & 3: Pengkondisian (IF/ELIF/ELSE) & Perulangan (FOR/WHILE/DO-WHILE).

PengelolaJadwal memegang SELURUH logika aplikasi: antrean (Queue), undo (Stack), riwayat,
pembuatan kode, penghitungan total, status progres, pencarian, dan rekap.
Berkas ini tidak mengimpor tkinter, jadi GUI hanya perlu memanggil method di sini.
"""

from datetime import datetime

from .model import HewanDewasa, HewanMuda, PerawatanHewan
from .struktur_data import QueuePerawatan, StackRiwayat
from .utilitas import validasi_berat


class PengelolaJadwal:
    """Pengelola jadwal perawatan: Queue untuk antrean, Stack untuk Undo, list untuk riwayat selesai."""

    def __init__(self) -> None:
        self.queue_jadwal = QueuePerawatan()
        self.stack_undo = StackRiwayat()
        self.riwayat_selesai: list[PerawatanHewan] = []
        self.nomor_urut = 1

    # ---------- Data awal & pembuatan kode ----------
    def isi_contoh_awal(self) -> None:
        self.queue_jadwal.enqueue(HewanMuda(self.buat_kode_unik(), "Kucing", "Mochi", "Pakan Anak (3x/hari)", 1.6, True))
        self.queue_jadwal.enqueue(HewanDewasa(self.buat_kode_unik(), "Anjing", "Bruno", "Grooming / Mandi", 8.5, False))
        selesai = HewanDewasa(self.buat_kode_unik(), "Kelinci", "Snowy", "Pakan Harian", 2.4, False)
        selesai.keluar_pada = datetime.now()
        self.riwayat_selesai.append(selesai)

    def buat_kode_unik(self) -> str:
        """MODUL 3 (Simulasi DO-WHILE): membuat kode jadwal unik, dieksekusi minimal 1x."""
        while True:
            kode = f"JP-{self.nomor_urut:03d}"
            self.nomor_urut += 1
            if not any(p.kode == kode for p in self.queue_jadwal.semua() + self.riwayat_selesai):
                return kode

    def cari_riwayat_by_kode(self, kode_cari: str) -> int:
        """MODUL 3 (Perulangan WHILE): mencari indeks jadwal di daftar riwayat."""
        i = 0
        while i < len(self.riwayat_selesai):
            if self.riwayat_selesai[i].kode == kode_cari: return i
            i += 1
        return -1

    # ---------- Perhitungan & status ----------
    def hitung_total_harian(self) -> tuple[float, float]:
        """MODUL 3 (Perulangan FOR): menjumlahkan takaran pakan (gram) & estimasi biaya."""
        total_pakan, total_biaya = 0.0, 0.0
        for item in self.riwayat_selesai:
            total_pakan += item.hitung_pakan_gram()
            total_biaya += item.estimasi_biaya()
        return total_pakan, total_biaya

    @staticmethod
    def cek_status_perawatan(jml_antre: int, jml_selesai: int) -> tuple[str, float, str]:
        """MODUL 2 (Pengkondisian IF / ELIF / ELSE): mengevaluasi progres perawatan hari ini.
        Elemen ketiga adalah KUNCI warna di TEMA ("hijau" / "biru" / "amber"); GUI yang menerjemahkannya ke kode warna."""
        persen = (jml_selesai / max(1, jml_antre + jml_selesai)) * 100.0
        if jml_antre == 0 and jml_selesai > 0: return "Semua Terurus! (100%)", 100.0, "hijau"
        elif persen >= 50.0: return f"Hampir Selesai ({persen:.0f}%)", persen, "biru"
        else: return f"Perlu Diurus ({persen:.0f}%)", persen, "amber"

    def riwayat_terfilter(self, kata_kunci: str) -> list[PerawatanHewan]:
        """MODUL 3 (Perulangan FOR + IF): menyaring riwayat (terbaru dulu) berdasarkan kata kunci pencarian."""
        kata, hasil = kata_kunci.strip().lower(), []
        for p in reversed(self.riwayat_selesai):
            teks = f"{p.kode} {p.jenis_hewan} {p.nama_hewan} {p.aktivitas} {p.kategori_usia()}".lower()
            if kata in teks: hasil.append(p)
        return hasil

    def hitung_rekap_per_jenis(self) -> dict[str, tuple[int, float, float]]:
        """MODUL 3 (Perulangan FOR) + MODUL 1 (dict): merekap jumlah, biaya, dan pakan per jenis hewan."""
        rekap: dict[str, tuple[int, float, float]] = {}
        for item in self.riwayat_selesai:
            jml, biaya, pakan = rekap.get(item.jenis_hewan, (0, 0.0, 0.0))
            rekap[item.jenis_hewan] = (jml + 1, biaya + item.estimasi_biaya(), pakan + item.hitung_pakan_gram())
        return rekap

    # ---------- Aksi (dipanggil oleh GUI) ----------
    def daftar_antrean(self) -> list[PerawatanHewan]:
        return self.queue_jadwal.semua()

    def tambah_jadwal(self, usia: str, jenis_hewan: str, nama: str, aktivitas: str, berat_teks: str, prioritas: bool) -> PerawatanHewan:
        """Validasi input lalu Enqueue. Melempar ValueError (pesan siap tampil) jika input tidak valid."""
        nama = nama.strip()
        if not nama: raise ValueError("Nama peliharaan tidak boleh kosong!")
        berat = validasi_berat(berat_teks)
        kode = self.buat_kode_unik()
        item: PerawatanHewan = (HewanMuda(kode, jenis_hewan, nama, aktivitas, berat, prioritas) if usia == "Muda"
                                else HewanDewasa(kode, jenis_hewan, nama, aktivitas, berat, prioritas))
        self.queue_jadwal.enqueue(item)
        return item

    def selesaikan_terdepan(self) -> PerawatanHewan | None:
        """Dequeue jadwal terdepan, masukkan ke riwayat, dan catat ke Stack Undo. None jika antrean kosong."""
        item = self.queue_jadwal.dequeue()
        if not item: return None
        item.keluar_pada = datetime.now()
        self.riwayat_selesai.append(item)
        self.stack_undo.push({"aksi": "selesai", "item": item})
        return item

    def ubah_jadwal(self, kode: str, usia: str, jenis_hewan: str, nama: str, aktivitas: str,
                    berat_teks: str, prioritas: bool) -> PerawatanHewan:
        """Ubah detail jadwal antrean tanpa mengganti kode atau waktu masuknya."""
        nama = nama.strip()
        if not nama: raise ValueError("Nama peliharaan tidak boleh kosong!")
        berat = validasi_berat(berat_teks)
        lama = next((p for p in self.queue_jadwal.semua() if p.kode == kode), None)
        if lama is None: raise ValueError("Jadwal sudah tidak ada di antrean.")
        kelas = HewanMuda if usia == "Muda" else HewanDewasa
        baru = kelas(kode, jenis_hewan, nama, aktivitas, berat, prioritas, masuk_pada=lama.masuk_pada)
        self.queue_jadwal.ganti(kode, baru)
        self.stack_undo.push({"aksi": "ubah", "item": lama, "item_baru": baru})
        return baru

    def aksi_undo_berikutnya(self) -> dict | None:
        """Lihat aksi di puncak stack tanpa mengubahnya."""
        return self.stack_undo.lihat()

    def hapus_riwayat(self, kode: str) -> PerawatanHewan | None:
        """Hapus satu riwayat berdasarkan kode dan catat ke Stack Undo. None jika kode tidak ditemukan."""
        idx = self.cari_riwayat_by_kode(kode)
        if idx == -1: return None
        item = self.riwayat_selesai.pop(idx)
        self.stack_undo.push({"aksi": "hapus", "item": item, "indeks": idx})
        return item

    def undo(self) -> tuple[str | None, PerawatanHewan | None]:
        """Pop Stack lalu batalkan aksinya. Mengembalikan (jenis_aksi, item); (None, None) bila Stack kosong.
        item bisa None bila aksi "selesai" tidak lagi ditemukan di riwayat."""
        aksi = self.stack_undo.pop()
        if not aksi: return None, None
        item = None
        if aksi["aksi"] == "selesai":
            idx = self.cari_riwayat_by_kode(aksi["item"].kode)
            if idx != -1:
                item = self.riwayat_selesai.pop(idx)
                item.keluar_pada = None
                self.queue_jadwal.masukkan_terdepan(item)
        elif aksi["aksi"] == "hapus":
            self.riwayat_selesai.insert(aksi["indeks"], aksi["item"])
            item = aksi["item"]
        elif aksi["aksi"] == "ubah":
            item = self.queue_jadwal.ganti(aksi["item_baru"].kode, aksi["item"])
        return aksi["aksi"], item
