# JagaPelihara — Jadwal Makan, Kebersihan & Antrean Perawatan Hewan Peliharaan

Program Tugas Akhir Praktikum Pemrograman Dasar (Progdas 2026) berbasis **Python + Tkinter GUI** dalam 1 file ringkas (`main.py`) agar mudah dipahami asisten praktikum saat asistensi dan responsi.

![Tampilan JagaPelihara](screenshot.png)

---

## Alasan Pemilihan Judul
1. **Makna Nama:** *JagaPelihara* menekankan tanggung jawab merawat hewan peliharaan secara teratur dan terjadwal (bukan sekadar memelihara).
2. **Masalah Dunia Nyata:** Pemilik kucing/anjing/kelinci/hamster/burung di rumah atau kos yang sibuk kuliah maupun bekerja sering lupa apakah hewan sudah diberi makan, berapa takaran pakan yang tepat sesuai berat badan/usia, atau kapan jadwal bersih kotak pasir, grooming, dan vaksin berikutnya.
3. **Kesesuaian Teknis Modul 1–8:** Pembedaan kebutuhan perawatan antara `HewanMuda` dan `HewanDewasa` sangat alami menggunakan **OOP (Abstraction, Inheritance, Polymorphism)**, urutan tugas harian sangat cocok dengan **Queue (FIFO)**, dan pembatalan jika salah menandai tugas selesai sangat pas dengan **Stack (LIFO)**.

---

## Fitur Utama
- **Jadwal perawatan** untuk 5 jenis hewan (kucing, anjing, kelinci, hamster, burung), dibedakan antara **hewan muda** dan **hewan dewasa** beserta pilihan aktivitasnya.
- **Perhitungan otomatis** takaran pakan (gram) berdasarkan berat badan, usia, dan jenis hewan, serta **estimasi biaya** tiap aktivitas.
- **Antrean perawatan (Queue / FIFO):** jadwal yang masuk duluan dikerjakan duluan. Jadwal paling depan diberi tanda *Giliran berikutnya*.
- **Undo (Stack / LIFO):** membatalkan aksi *selesaikan jadwal* dan aksi *hapus riwayat*.
- **Riwayat perawatan selesai** dalam tabel, dengan **pencarian langsung** (kode, jenis hewan, nama, aktivitas, usia) dan **grafik batang** total biaya per jenis hewan.
- **Ekspor riwayat ke file CSV** untuk dibuka di Excel.
- **Dashboard ringkasan:** jumlah antrean, total pakan, total biaya, dan progres perawatan hari ini (status *Perlu Diurus* / *Hampir Selesai* / *Semua Terurus!*).
- **Visual hewan chibi** di `Canvas` yang berubah mengikuti jenis dan nama hewan yang dipilih (bisa berkedip, dan melompat kecil saat jadwal baru masuk).
- **Notifikasi singkat (toast)** setiap kali jadwal ditambah, diselesaikan, dihapus, atau di-undo.

---

## Alur Penggunaan
1. Pilih **Hewan muda** atau **Hewan dewasa**, lalu isi jenis hewan, nama peliharaan, jenis aktivitas, dan berat badan (kg). Centang **Mendesak** bila perlu.
2. Klik **+ Masukkan ke Antrean (Enqueue)** (atau tekan `Enter` di kolom nama/berat). Jadwal masuk ke bagian belakang antrean dan mendapat kode unik seperti `JP-003`.
3. Klik **Selesaikan terdepan (Dequeue)** untuk mengerjakan jadwal paling depan. Jadwal itu pindah ke riwayat, dan ringkasan di bagian atas ikut diperbarui.
4. Salah menyelesaikan atau menghapus? Klik **Undo (Stack)** di pojok kanan atas, atau tekan `Ctrl + Z`.
5. Di panel riwayat, gunakan kotak **Cari**, pindah ke tab **Grafik per hewan**, atau klik **Ekspor CSV**.

Program dimulai dengan 3 data contoh (Mochi, Bruno, dan Snowy). Data **tidak disimpan** setelah program ditutup.

---

## Aturan Perhitungan

**Takaran pakan** (hanya untuk aktivitas yang mengandung kata *Pakan*):

`pakan (gram) = berat badan (kg) × gram per kg × faktor jenis hewan`

| Kategori | Gram per kg | | Jenis hewan | Faktor |
|---|---|---|---|---|
| Hewan Muda | 35 | | Kucing | 1.0 |
| Hewan Dewasa | 25 | | Anjing | 1.1 |
| | | | Kelinci | 1.2 |
| | | | Hamster | 0.4 |
| | | | Burung | 0.5 |

Contoh: kucing muda 1,6 kg → 1,6 × 35 × 1,0 = **56,0 gram**.

**Estimasi biaya** per aktivitas:

| Hewan Muda | Biaya | Hewan Dewasa | Biaya |
|---|---|---|---|
| Pakan Anak (3x/hari) | Rp 10.000 | Pakan Harian | Rp 12.000 |
| Minum & Vitamin | Rp 15.000 | Grooming / Mandi | Rp 50.000 |
| Bersih Kotak Pasir | Rp 10.000 | Bersih Kandang & Pasir | Rp 12.000 |
| Cek Vaksin Awal | Rp 85.000 | Potong Kuku & Obat | Rp 25.000 |

**Validasi input:** nama tidak boleh kosong, dan berat badan harus berupa angka antara 0,05 sampai 100 kg (koma maupun titik desimal diterima).

---

## Pemetaan Lengkap Modul 1 – Modul 8 (dalam `main.py`)

| Modul | Materi Praktikum | Implementasi di Program |
|---|---|---|
| **Modul 1** | Variabel, Tipe Data, Array | `APP_TITLE` (`str`), `MODE_AKTIF` (`bool`), `PILIHAN_HEWAN`, `AKTIVITAS_MUDA`, `AKTIVITAS_DEWASA`, `HARI`, `BULAN` (`list`), `FAKTOR_PAKAN`, `TEMA`, `PALET_HEWAN`, `LATAR_HEWAN` (`dict`), `riwayat_selesai` (`list`) |
| **Modul 2** | Pengkondisian | `if / elif / else` di `_cek_status_perawatan()` (*Semua Terurus!*, *Hampir Selesai*, *Perlu Diurus*), validasi input berat, estimasi biaya tiap aktivitas, dan pemilihan gambar hewan di `_gambar_bentuk_hewan()` |
| **Modul 3** | Perulangan (`While`, `Do While`, `for`) | `for` di `_hitung_total_harian()`, `_riwayat_terfilter()` (pencarian), `_hitung_rekap_per_jenis()` (data grafik) & `perbarui_tampilan()`; `while` di `_cari_riwayat_by_kode()`; simulasi `do-while` (`while True ...`) di `_buat_kode_unik()` |
| **Modul 4** | Function & Method | Function standalone `format_rupiah()`, `validasi_berat()`, `format_tanggal()`, `gelapkan()`, `gambar_rect_bulat()`, `gambar_paw()` serta method di setiap class |
| **Modul 5** | OOP I (Class, Object, Constructor, Inheritance) | Class `PerawatanHewan`, `HewanMuda(PerawatanHewan)`, `HewanDewasa(PerawatanHewan)`, `QueuePerawatan`, `StackRiwayat`, `JagaPeliharaGUI` beserta `__init__`; widget buatan sendiri yang mewarisi Tkinter: `TombolBulat(tk.Canvas)`, `KontrolSegmen(tk.Frame)`, `AreaGulir(tk.Frame)` |
| **Modul 6** | OOP II (Polymorphism, Abstraction, Encapsulation, Getter/Setter, Modifier) | Abstract class `PerawatanHewan(ABC)` (`@abstractmethod`); polymorphism `kategori_usia()`, `hitung_pakan_gram()`, `estimasi_biaya()`; modifier `public` (`kode`, `jenis_hewan`, `nama_hewan`), `_protected` (`_prioritas`), `__private` (`__berat_kg`); getter/setter (`is_prioritas()`, `get_berat_kg()`, `set_berat_kg()`) |
| **Modul 7** | Struktur Data Stack & Queue | `QueuePerawatan` (**FIFO**: `enqueue`/`dequeue`) untuk **Antrean Perawatan Hari Ini**; `StackRiwayat` (**LIFO**: `push`/`pop`) untuk **Undo Aksi** |
| **Modul 8** | GUI Programming | Antarmuka desktop dengan `tkinter` & `ttk`: kartu ringkasan, `Progressbar` beranimasi, visual hewan chibi pastel, tombol bulat, dan grafik batang di `Canvas`; form jadwal dengan `Combobox`, `Entry`, dan `Checkbutton`; kartu tiket antrean dalam area yang bisa di-scroll; `Treeview` riwayat selesai; event binding (`<Return>`, `<Delete>`, `<Control-z>`, `<KeyRelease>`) dan `after()` untuk jam serta animasi |

### Fitur di luar materi Modul 1–8
- **Ekspor CSV** memakai modul bawaan `csv` dan dialog simpan file `tkinter.filedialog`. Fitur ini tidak memengaruhi logika Queue/Stack sama sekali.

---

## Cara Menjalankan
1. Pastikan **Python 3.10+** sudah terpasang (Tkinter sudah tersedia bawaan Python di Windows dan macOS). Di Linux (Ubuntu/Debian), pasang dulu dengan `sudo apt install python3-tk`.
2. Jalankan perintah berikut di terminal:
   ```bash
   python main.py
   ```
3. Tidak ada pustaka tambahan yang perlu dipasang: seluruh modul yang dipakai (`tkinter`, `csv`, `datetime`, `random`, `abc`) sudah bawaan Python.

Tampilan paling optimal di Windows (font *Segoe UI*). Di sistem lain, program otomatis memilih font yang tersedia.

---

## Struktur Repositori
```
JagaPelihara/
├── main.py          # seluruh kode program (Modul 1–8)
├── README.md        # dokumentasi ini
└── screenshot.png   # tangkapan layar tampilan program
```

---

## Catatan & Batasan
- Penanda **Mendesak** hanya label visual; urutan antrean tetap murni **FIFO** dan tidak berubah.
- **Undo** pada aksi *selesaikan jadwal* mengembalikan jadwal ke **belakang** antrean (lewat `enqueue`), bukan ke posisi semula.
- Aksi *tambah jadwal* tidak termasuk dalam Undo.
- Data hanya tersimpan selama program berjalan. Gunakan **Ekspor CSV** untuk menyimpan riwayat.

## Rencana Pengembangan
- Simpan dan muat data otomatis (JSON) agar data tidak hilang saat program ditutup.
- Batalkan jadwal langsung dari antrean.
- Mode gelap.

---

## Pembuat
- **Nama:** [Nama Lengkap]
- **NIM:** [NIM]
- **Kelas / Kelompok:** [Kelas atau Kelompok Praktikum]
