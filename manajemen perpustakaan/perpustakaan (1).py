"""
Proyek Python: Manajemen Perpustakaan
Konsep:
  - Percabangan : if / elif / else (menu, status buku, validasi)
  - Perulangan  : while (menu, validasi input), for (tampil, cari, hitung)
  - Sorting     : insertion sort manual (tahun) + sorted() bawaan (judul)
Data disimpan di perpustakaan.json (satu folder dengan program ini).
Cek cepat logika: python perpustakaan.py uji
"""
import json
import os
import sys

FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "perpustakaan.json")

DATA_AWAL = [
    {"id": 1, "judul": "Laskar Pelangi", "penulis": "Andrea Hirata", "tahun": 2005, "dipinjam": False},
    {"id": 2, "judul": "Bumi Manusia", "penulis": "Pramoedya Ananta Toer", "tahun": 1980, "dipinjam": False},
    {"id": 3, "judul": "Negeri 5 Menara", "penulis": "Ahmad Fuadi", "tahun": 2009, "dipinjam": True},
    {"id": 4, "judul": "Dilan 1990", "penulis": "Pidi Baiq", "tahun": 2014, "dipinjam": False},
]


# ---------- FILE ----------
def muat():
    if not os.path.exists(FILE):
        return [b.copy() for b in DATA_AWAL]
    with open(FILE, encoding="utf-8") as f:
        return json.load(f)


def simpan(buku):
    with open(FILE, "w", encoding="utf-8") as f:
        json.dump(buku, f, ensure_ascii=False, indent=2)


# ---------- SORTING ----------
def insertion_sort(data, kunci, menurun=False):
    """Insertion sort manual; mengembalikan salinan sehingga data asli aman."""
    hasil = data[:]
    for i in range(1, len(hasil)):
        item = hasil[i]
        j = i - 1
        # geser elemen yang "lebih besar" (atau "lebih kecil" bila menurun) ke kanan
        while j >= 0 and (kunci(hasil[j]) < kunci(item) if menurun else kunci(hasil[j]) > kunci(item)):
            hasil[j + 1] = hasil[j]
            j -= 1
        hasil[j + 1] = item
    return hasil


# ---------- LOGIKA ----------
def cari(buku, kata):
    """Pencarian judul/penulis (tidak peka huruf besar-kecil)."""
    kata = kata.lower()
    hasil = []
    for b in buku:
        if kata in b["judul"].lower() or kata in b["penulis"].lower():
            hasil.append(b)
    return hasil


def temukan(buku, id_buku):
    for b in buku:
        if b["id"] == id_buku:
            return b
    return None


def ubah_status(buku, id_buku, pinjam):
    """Pinjam (pinjam=True) atau kembalikan (False). Mengembalikan pesan hasil."""
    b = temukan(buku, id_buku)
    if b is None:
        return "ID buku tidak ditemukan."
    if pinjam and b["dipinjam"]:
        return f"'{b['judul']}' sedang dipinjam."
    if not pinjam and not b["dipinjam"]:
        return f"'{b['judul']}' tidak sedang dipinjam."
    b["dipinjam"] = pinjam
    return f"'{b['judul']}' berhasil {'dipinjam' if pinjam else 'dikembalikan'}."


# ---------- TAMPILAN & INPUT ----------
def tampilkan(data):
    if not data:
        print("  (tidak ada data)")
        return
    print(f"\n{'ID':<4}{'Judul':<22}{'Penulis':<24}{'Tahun':<7}Status")
    print("-" * 66)
    for b in data:
        status = "Dipinjam" if b["dipinjam"] else "Tersedia"
        print(f"{b['id']:<4}{b['judul'][:20]:<22}{b['penulis'][:22]:<24}{b['tahun']:<7}{status}")


def input_angka(pesan, minimal=None, maksimal=None):
    """Minta angka bulat; diulang sampai valid."""
    while True:
        teks = input(pesan).strip()
        if not teks.isdigit():
            print("  ! Masukkan angka bulat.")
        elif minimal is not None and int(teks) < minimal:
            print(f"  ! Minimal {minimal}.")
        elif maksimal is not None and int(teks) > maksimal:
            print(f"  ! Maksimal {maksimal}.")
        else:
            return int(teks)


def tambah(buku):
    judul = input("Judul   : ").strip()
    penulis = input("Penulis : ").strip()
    if judul == "" or penulis == "":
        print("  ! Judul dan penulis tidak boleh kosong.")
        return
    tahun = input_angka("Tahun   : ", 1000, 2100)
    id_baru = max([b["id"] for b in buku], default=0) + 1
    buku.append({"id": id_baru, "judul": judul, "penulis": penulis, "tahun": tahun, "dipinjam": False})
    print(f"  Buku ditambahkan dengan ID {id_baru}.")


def hapus(buku):
    b = temukan(buku, input_angka("ID buku yang dihapus: "))
    if b is None:
        print("  ! ID buku tidak ditemukan.")
    elif b["dipinjam"]:
        print("  ! Buku sedang dipinjam, tidak bisa dihapus.")
    else:
        buku.remove(b)
        print(f"  '{b['judul']}' dihapus.")


def menu_urut(buku):
    print("  a. Judul A-Z (sorted)")
    print("  b. Tahun terbaru -> terlama (insertion sort)")
    print("  c. Tahun terlama -> terbaru (insertion sort)")
    pilihan = input("  Urutkan berdasarkan: ").strip().lower()
    if pilihan == "a":
        tampilkan(sorted(buku, key=lambda b: b["judul"].lower()))
    elif pilihan == "b":
        tampilkan(insertion_sort(buku, lambda b: b["tahun"], menurun=True))
    elif pilihan == "c":
        tampilkan(insertion_sort(buku, lambda b: b["tahun"]))
    else:
        print("  ! Pilihan tidak valid.")


def ringkasan(buku):
    dipinjam = 0
    for b in buku:
        if b["dipinjam"]:
            dipinjam += 1
    print(f"\n  Total {len(buku)} buku | Tersedia {len(buku) - dipinjam} | Dipinjam {dipinjam}")


def menu():
    print("\n=== MANAJEMEN PERPUSTAKAAN ===")
    print("1. Tampilkan semua buku")
    print("2. Tambah buku")
    print("3. Cari buku (judul/penulis)")
    print("4. Pinjam buku")
    print("5. Kembalikan buku")
    print("6. Urutkan buku")
    print("7. Hapus buku")
    print("8. Ringkasan")
    print("0. Simpan & keluar")


def main():
    buku = muat()
    print("Data disimpan di:", FILE)
    while True:
        simpan(buku)  # simpan otomatis setelah setiap aksi; file langsung terbentuk
        menu()
        pilihan = input("Pilih menu: ").strip()

        if pilihan == "1":
            tampilkan(buku)
        elif pilihan == "2":
            tambah(buku)
        elif pilihan == "3":
            tampilkan(cari(buku, input("Kata kunci: ")))
        elif pilihan == "4":
            print(" ", ubah_status(buku, input_angka("ID buku: "), True))
        elif pilihan == "5":
            print(" ", ubah_status(buku, input_angka("ID buku: "), False))
        elif pilihan == "6":
            menu_urut(buku)
        elif pilihan == "7":
            hapus(buku)
        elif pilihan == "8":
            ringkasan(buku)
        elif pilihan == "0":
            print("Terima kasih!")
            break
        else:
            print("  ! Pilihan tidak valid.")


def uji():
    d = [b.copy() for b in DATA_AWAL]
    tahun = lambda b: b["tahun"]
    assert [b["tahun"] for b in insertion_sort(d, tahun)] == [1980, 2005, 2009, 2014]
    assert [b["tahun"] for b in insertion_sort(d, tahun, menurun=True)] == [2014, 2009, 2005, 1980]
    assert insertion_sort([], tahun) == []
    assert len(cari(d, "andrea")) == 1 and cari(d, "zzz") == []
    assert "berhasil dipinjam" in ubah_status(d, 1, True)
    assert "sedang dipinjam" in ubah_status(d, 1, True)
    assert "berhasil dikembalikan" in ubah_status(d, 1, False)
    assert "tidak ditemukan" in ubah_status(d, 99, True)
    print("Semua pengecekan lulus.")


if __name__ == "__main__":
    uji() if sys.argv[1:] == ["uji"] else main()
