import json
import os

# Path dikunci ke folder tempat db_manager.py berada, supaya program
# membaca file yang sama meski dijalankan dari folder terminal mana pun.
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILE_DATA = os.path.join(BASE_DIR, "data.json")
FILE_BACKUP = os.path.join(BASE_DIR, "data_backup.json")
FOLDER_CADANGAN = os.path.join(BASE_DIR, "cadangan")
FILE_CADANGAN = os.path.join(FOLDER_CADANGAN, "data.json")


def _baca_file(path):
    """Membaca satu file JSON. Return None jika file hilang/rusak."""
    try:
        with open(path, "r", encoding="utf-8") as file:
            data = json.load(file)
        if not isinstance(data, list):
            return None
        return data
    except (FileNotFoundError, json.JSONDecodeError):
        return None


def _tulis_file(path, data):
    """Menulis list of dictionary ke satu file JSON."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=2, ensure_ascii=False)


def _simak_semua(data):
    """Menyimpan data yang sama ke data.json, data_backup.json, dan cadangan/data.json."""
    _tulis_file(FILE_DATA, data)
    _tulis_file(FILE_BACKUP, data)
    _tulis_file(FILE_CADANGAN, data)


def load_data():
    """Membaca daftar data dari file JSON.

    Urutan pemulihan:
      1. data.json
      2. data_backup.json
      3. cadangan/data.json
    Sumber pertama yang terbaca dipakai untuk menulis ulang ketiga file,
    jadi menghapus data.json (bahkan sekaligus data_backup.json) tidak
    menghilangkan data selama folder cadangan/ masih ada.

    Return:
        list: List of dictionary berisi semua data.
              List kosong hanya jika ketiga salinan hilang/rusak.
    """
    for path in (FILE_DATA, FILE_BACKUP, FILE_CADANGAN):
        data = _baca_file(path)
        if data is not None:
            _simak_semua(data)
            return data
    return []


def save_data(data):
    """Menyimpan daftar data ke ketiga salinan file.

    Setiap perubahan data (tambah/ubah/hapus) langsung dicadangkan
    ke data_backup.json dan cadangan/data.json.

    Args:
        data (list): List of dictionary yang akan disimpan.
    """
    _simak_semua(data)
