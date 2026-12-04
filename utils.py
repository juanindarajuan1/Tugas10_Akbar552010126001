"""utils.py - Kumpulan fungsi untuk Sistem Nilai Modular."""

BATAS_LULUS = 70  # nilai rata-rata minimal untuk dinyatakan lulus


def input_mahasiswa():
    """Meminta input nama dan 3 nilai, lalu mengembalikannya sebagai dictionary."""
    nama = input("Nama mahasiswa : ")
    nilai = []
    for i in range(1, 4):
        while True:
            try:
                n = float(input(f"  Nilai {i}       : "))
                if 0 <= n <= 100:
                    nilai.append(n)
                    break
                print("  Nilai harus 0-100!")
            except ValueError:
                print("  Masukkan angka yang valid!")
    return {"nama": nama, "nilai": nilai}


def hitung_rata_rata(nilai):
    """Menghitung rata-rata dari list nilai."""
    return sum(nilai) / len(nilai)


def tentukan_status(rata_rata):
    """Mengembalikan 'LULUS' jika rata-rata >= BATAS_LULUS, selain itu 'TIDAK LULUS'."""
    return "LULUS" if rata_rata >= BATAS_LULUS else "TIDAK LULUS"


def cari_tertinggi(daftar):
    """Mengembalikan mahasiswa dengan rata-rata tertinggi."""
    return max(daftar, key=lambda m: m["rata_rata"])


def cari_terendah(daftar):
    """Mengembalikan mahasiswa dengan rata-rata terendah."""
    return min(daftar, key=lambda m: m["rata_rata"])


def tampilkan_data(daftar):
    """Menampilkan tabel seluruh data mahasiswa."""
    print("\n" + "=" * 52)
    print(f"{'Nama':<15}{'N1':>6}{'N2':>6}{'N3':>6}{'Rata2':>8}  Status")
    print("-" * 52)
    for m in daftar:
        n1, n2, n3 = m["nilai"]
        print(f"{m['nama']:<15}{n1:>6.0f}{n2:>6.0f}{n3:>6.0f}"
              f"{m['rata_rata']:>8.2f}  {m['status']}")
    print("=" * 52)
