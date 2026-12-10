import logika
import os

# untuk mencetak tampilan utama/isinya nya atau menu nya
def tampilkan_menu():
    print("\n=== Sistem Kelola Bantuan Berbasis SDG 1 & SDG 9 ===")
    print("1. Tambah data bantuan")
    print("2. Lihat semua data bantuan")
    print("3. Ubah data bantuan")
    print("4. Hapus data bantuan")
    print("5. Lihat rekap per status")
    print("0. Keluar")

# untuk mengambil/menambahkan nama,jumlah dan status 
def input_data_baru():
    nama = input("Nama penerima bantuan: ").strip()
    while not nama:
        print("Nama tidak boleh kosong.")
        nama = input("Nama penerima bantuan: ").strip()

    while True:
        try:
            jumlah = int(input("Jumlah bantuan (angka): "))
            if jumlah <= 0:
                print("Jumlah harus lebih besar dari 0.")
                continue
            break
        except ValueError:
            print("Input tidak valid. Masukkan angka.")

    print("Status: 1 = Antri, 2 = Proses, 3 = Selesai")
    while True:
        try:
            pilih_status = int(input("Pilih status (1-3): "))
            if pilih_status == 1:
                status = "Antri"
                break
            elif pilih_status == 2:
                status = "Proses"
                break
            elif pilih_status == 3:
                status = "Selesai"
                break
            else:
                print("Pilihan harus antara 1 sampai 3.")
        except ValueError:
            print("Input tidak valid. Masukkan angka.")

    return {"nama": nama, "jumlah": jumlah, "status": status}

# untuk menampilkan daftar
def tampilkan_semua(daftar):
    if not daftar:
        print("Belum ada data bantuan.")
        return
    print("\n--- Daftar Bantuan ---")
    for i, item in enumerate(daftar):
        print(f"{i}. {item['nama']} | Jumlah: {item['jumlah']} | Status: {item['status']}")

# untuk menampilkan rekapan 
def tampilkan_rekap(rekap):
    print("\n--- Rekap Bantuan per Status ---")
    for status, jumlah in rekap.items():
        print(f"{status}: {jumlah}")

# sebagai loop utama yg membaca pilihan menu
def main():
    while True:
        tampilkan_menu()
        try:
            pilihan = int(input("Pilih menu: "))
        except ValueError:
            print("Input tidak valid. Masukkan angka.")
            continue

        if pilihan == 1:
            data_baru = input_data_baru()
            logika.tambah_data(data_baru)
            print("Data berhasil ditambahkan.")

        elif pilihan == 2:
            daftar = logika.lihat_data()
            tampilkan_semua(daftar)

        elif pilihan == 3:
            daftar = logika.lihat_data()
            tampilkan_semua(daftar)
            if not daftar:
                continue
            try:
                index = int(input("Masukkan indeks data yang diubah: "))
            except ValueError:
                print("Input tidak valid.")
                continue
            if index < 0 or index >= len(daftar):
                print("Indeks tidak valid.")
                continue
            data_baru = input_data_baru()
            if logika.ubah_data(index, data_baru):
                print("Data berhasil diubah.")
            else:
                print("Gagal mengubah data.")

        elif pilihan == 4:
            daftar = logika.lihat_data()
            tampilkan_semua(daftar)
            if not daftar:
                continue
            try:
                index = int(input("Masukkan indeks data yang dihapus: "))
            except ValueError:
                print("Input tidak valid.")
                continue
            if index < 0 or index >= len(daftar):
                print("Indeks tidak valid.")
                continue
            if logika.hapus_data(index):
                print("Data berhasil dihapus.")
            else:
                print("Gagal menghapus data.")

        elif pilihan == 5:
            rekap = logika.hitung_rekap()
            tampilkan_rekap(rekap)

        elif pilihan == 0:
            print("Terima kasih. Program selesai.")
            break

        else:
            print("Menu tidak tersedia.")


if __name__ == "__main__":
    main()
