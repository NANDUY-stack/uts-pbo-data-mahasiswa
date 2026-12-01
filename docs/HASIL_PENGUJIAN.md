# Hasil Pengujian

Proyek: UTSpbo2DataMahasiswa — Fatih Ananda Riadi (251110022)
Tanggal: 1 Desember 2026. Lingkungan: Linux, Python 3.13, Flask 3.1.3, requests 2.34.2.

## Sudah diuji
| Pengujian | Cara | Hasil |
|---|---|---|
| CRUD, validasi IPK/NIM/nama/jurusan, NIM ganda, JSON rusak, 404/405/413/500, data permanen | `tests/test_api.py` (database sementara) | 13 tes lulus |
| Aplikasi ke API lewat HTTP: CRUD, validasi, pesan gagal | `tests/test_desktop.py` (server lokal sementara) | 6 tes lulus |
| Alur tombol Tambah, Update, Hapus, Reset, Refresh, server mati | `tests/test_gui.py` dengan **Tkinter tiruan** | 5 tes lulus |
| Sintaks semua file Python | compile di Python 3.11, 3.12, 3.13, 3.14 | Lulus |
| Import semua modul aplikasi | dengan Tkinter tiruan | Lulus |
| Script setup PythonAnywhere | simulasi dengan folder HOME sementara | Database lama tersalin, WSGI terisi |
| File WSGI hasil script | dijalankan sebagai server lokal, diuji `cek_api_online.py` | 12 pemeriksaan lulus, data tetap ada setelah restart |

Pada simulasi, Flask sudah tersedia di lingkungan uji, jadi pengunduhan paket dari internet tidak ikut teruji.

## Belum diuji (perlu Anda lakukan)
| Pengujian | Alasan | Cara menguji |
|---|---|---|
| API online PythonAnywhere | Akses ke domain diblokir dari lingkungan uji (403 proxy) | `python tests/cek_api_online.py` |
| Aplikasi desktop ke API online | Sama seperti di atas | `python main.py` |
| Tampilan Tkinter asli | Library Tk tidak tersedia di lingkungan uji | `python -m unittest discover -s tests -v` di Windows |
| File `.bat` dan `.exe` | Tidak ada Windows | Jalankan `jalankan_aplikasi.bat` / `build_exe.bat` |
| Push ke GitHub | Dilakukan oleh pemilik akun | Ikuti Panduan GitHub |
