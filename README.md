# Sistem Kelola Bantuan Berbasis SDG 1 & SDG 9

## Identitas
- Nama: Revaldi syahmaliah
- Kelas: X RPL
- Mata pelajaran: PBO
- Project: Sistem kelola bantuan

## 01. Masalah dan poin SDG
Masalah: Penyaluran bantuan sosial (bantuan langsung) kepada warga yang kurang termata, yang menyebabkan data bantuan tidak tercatat dengan rapi dan sulit ditelusuri keberlangsungan penerimanya.

Poin SDG yang ditangkatkan:
- **SDG 1 - Tanpa Kemiskinan**: Membantu memetakan penerima bantuan kemiskinan agar bantuan tersalur tepat sasaran.
- **SDG 9 - Industri, Inovasi, dan Infrastruktur**: Menggunakan aplikasi sederhana berbasis Python sebagai inovasi dalam mencatat dan mengelola data bantuan secara terstruktur.

## 02. Fitur
1. Tambah data bantuan (nama, jumlah, status)
2. Lihat semua data bantuan
3. Ubah data bantuan berdasarkan indeks
4. Hapus data bantuan berdasarkan indeks
5. Lihat rekap jumlah bantuan per status (Antri, Proses, Selesai)
6. Penanganan error: input bukan angka, angka nol/negatif, indeks salah, file JSON hilang, file JSON rusak
7. Data disimpan permanen dalam file `data.json` (CRUD berjalan)

## 03. Cara menjalankan
1. Pastikan Python sudah terinstall.
2. Masuk ke folder proyek:
   ```
   cd nama_proyek
   ```
3. Jalankan program:
   ```
   python main.py
   ```
4. Pilih menu sesuai kebutuhan. Data akan otomatis tersimpan di `data.json`.

## 04. Tabel uji
| No | Skenario | Hasil yang diharapkan | Hasil aktual |
|----|----------|-----------------------|--------------|
| 1 | Input jumlah berupa huruf | Program menampilkan "Input tidak valid. Masukkan angka." dan meminta ulang | Berhasil |
| 2 | Input jumlah 0 atau negatif | Program menampilkan "Jumlah harus lebih besar dari 0." dan meminta ulang | Berhasil |
| 3 | Pilih indeks yang tidak ada untuk ubah/hapus | Program menampilkan "Indeks tidak valid." | Berhasil |
| 4 | File `data.json` dihapus | Program tetap berjalan, data dimulai kosong | Berhasil |
| 5 | File `data.json` rusak (bukan JSON valid) | Program tetap berjalan, data dimulai kosong | Berhasil |
| 6 | Tambah, lihat, ubah, hapus data | CRUD berjalan dan data tersimpan di `data.json` | Berhasil |
| 7 | Lihat rekap | Menampilkan jumlah per status (Antri, Proses, Selesai) | Berhasil |

## 05. Keputusan desain
1. **Pemisahan tiga berkas**: `main.py` untuk menu/tampilan, `logika.py` untuk proses dan perhitungan, `db_manager.py` untuk baca/simpan JSON. Tujuannya adalah agar tanggung jawab masing-masing berkas jelas (segregation of concerns) dan mudah diperbaiki.
2. **List of dictionary dengan field status**: Setiap data disimpan sebagai dictionary yang memiliki kunci `status`, sehingga rekap per status bisa dilakukan dengan loop dan dictionary tanpa harus mengubah struktur data.

## 06. Link Video Presentasi
https://drive.google.com/file/d/1HP7LmPQnAfLSydhyKRw7YoWhScE8G1BK/view?usp=sharing
