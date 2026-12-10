import db_manager

# untuk menambah kan data 
def tambah_data(data_baru):
    """Menambahkan satu data baru ke daftar.

    Args:
        data_baru (dict): Data yang akan ditambahkan.
    """
    daftar = db_manager.load_data()
    daftar.append(data_baru)
    db_manager.save_data(daftar)

# mengembalikan/melihat semua data
def lihat_data():
    """Mengembalikan seluruh data yang tersimpan.

    Returns:
        list: List of dictionary berisi semua data.
    """
    return db_manager.load_data()

# untuk ubah data 
def ubah_data(index, data_baru):
    """Mengganti data pada indeks tertentu.

    Args:
        index (int): Posisi data yang diubah.
        data_baru (dict): Data pengganti.

    Returns:
        bool: True jika berhasil, False jika indeks salah.
    """
    daftar = db_manager.load_data()
    if index < 0 or index >= len(daftar):
        return False
    daftar[index] = data_baru
    db_manager.save_data(daftar)
    return True

# untuk mengubah atau hapus data 
def hapus_data(index):
    """Menghapus data pada indeks tertentu.

    Args:
        index (int): Posisi data yang dihapus.

    Returns:
        bool: True jika berhasil, False jika indeks salah.
    """
    daftar = db_manager.load_data()
    if index < 0 or index >= len(daftar):
        return False
    del daftar[index]
    db_manager.save_data(daftar)
    return True

# menghitung jumlah per status dgn loop dan dictionery
def hitung_rekap():
    """Menghitung jumlah data per status.

    Returns:
        dict: Jumlah data untuk setiap status (Antri, Proses, Selesai).
    """
    daftar = db_manager.load_data()
    rekap = {"Antri": 0, "Proses": 0, "Selesai": 0}
    for item in daftar:
        status = item.get("status", "")
        if status in rekap:
            rekap[status] += 1
        else:
            rekap[status] = 1
    return rekap
