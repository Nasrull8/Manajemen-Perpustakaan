# Manajemen Perpustakaan (Python)

Aplikasi terminal sederhana untuk mengelola data buku perpustakaan. Proyek ini dibuat untuk latihan tiga konsep dasar pemrograman Python: **percabangan**, **perulangan**, dan **sorting**.

## Fitur

| Menu | Fungsi |
|------|--------|
| 1 | Tampilkan semua buku |
| 2 | Tambah buku (judul, penulis, tahun) |
| 3 | Cari buku berdasarkan judul atau penulis |
| 4 | Pinjam buku |
| 5 | Kembalikan buku |
| 6 | Urutkan buku (judul A-Z, tahun terbaru, tahun terlama) |
| 7 | Hapus buku |
| 8 | Ringkasan (total, tersedia, dipinjam) |
| 0 | Keluar |

Data disimpan otomatis ke `perpustakaan.json` setelah setiap aksi.

## Konsep yang Dipakai

- **Percabangan (`if / elif / else`)**: pemilihan menu, status buku (tersedia atau dipinjam), dan validasi, misalnya buku yang sedang dipinjam tidak bisa dipinjam lagi atau dihapus.
- **Perulangan**:
  - `while` untuk loop menu utama dan mengulang input sampai valid.
  - `for` untuk menampilkan tabel, mencari buku, dan menghitung ringkasan.
- **Sorting**:
  - `insertion_sort()` ditulis manual untuk mengurutkan tahun terbit.
  - `sorted()` bawaan Python untuk mengurutkan judul.

## Cara Menjalankan

Kebutuhan: Python 3.8 atau lebih baru. Tidak ada library tambahan.

```bash
python perpustakaan.py
```

Menjalankan pengecekan otomatis (sorting, pencarian, pinjam dan kembali):

```bash
python perpustakaan.py uji
```

## Struktur Proyek

```
.
├── perpustakaan.py      # program utama
├── perpustakaan.json    # data buku (dibuat otomatis saat program dijalankan)
└── README.md
```

File `perpustakaan.json` dibuat di folder yang sama dengan `perpustakaan.py`. Lokasi lengkapnya ditampilkan di awal program.

## Format Data

Setiap buku disimpan sebagai objek JSON:

```json
{
  "id": 1,
  "judul": "Laskar Pelangi",
  "penulis": "Andrea Hirata",
  "tahun": 2005,
  "dipinjam": false
}
```

## Modul yang Dipakai

Semuanya modul bawaan Python:

- `json`: membaca dan menulis data buku.
- `os`: menentukan lokasi file data di folder yang sama dengan program.
- `sys`: membaca argumen perintah (`uji`) untuk menjalankan pengecekan.

## Contoh Tampilan

```
ID  Judul                 Penulis                 Tahun  Status
------------------------------------------------------------------
1   Laskar Pelangi        Andrea Hirata           2005   Tersedia
2   Bumi Manusia          Pramoedya Ananta Toer   1980   Tersedia
3   Negeri 5 Menara       Ahmad Fuadi             2009   Dipinjam
4   Dilan 1990            Pidi Baiq               2014   Tersedia
```

## Batasan dan Pengembangan Lanjutan

- Pencarian memakai pencarian linear, cukup untuk data berukuran kecil.
- Belum ada data anggota, tanggal pinjam, dan denda keterlambatan.
- Semua kode masih dalam satu file; bisa dipecah menjadi modul terpisah (data, sorting, tampilan).
