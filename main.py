"""main.py - Program utama Sistem Nilai Modular."""
import utils  # import modul fungsi


def main():
    """Alur utama: input data, proses, lalu tampilkan hasil."""
    daftar = []
    jumlah = int(input("Jumlah mahasiswa: "))

    # 1. Simpan data mahasiswa (nama + 3 nilai)
    for i in range(jumlah):
        print(f"\nMahasiswa ke-{i + 1}")
        m = utils.input_mahasiswa()
        # 2. Hitung rata-rata
        m["rata_rata"] = utils.hitung_rata_rata(m["nilai"])
        # 3. Tentukan status lulus / tidak
        m["status"] = utils.tentukan_status(m["rata_rata"])
        daftar.append(m)

    utils.tampilkan_data(daftar)

    # 4. Nilai tertinggi & terendah
    top = utils.cari_tertinggi(daftar)
    low = utils.cari_terendah(daftar)
    print(f"Tertinggi : {top['nama']} ({top['rata_rata']:.2f})")
    print(f"Terendah  : {low['nama']} ({low['rata_rata']:.2f})")


if __name__ == "__main__":
    main()
