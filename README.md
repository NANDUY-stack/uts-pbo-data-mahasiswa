# UTSpbo2DataMahasiswa

Aplikasi desktop (Tkinter) CRUD Data Mahasiswa yang terhubung ke REST API online
(Flask + SQLite di PythonAnywhere), dengan Clean Architecture.

| | |
|---|---|
| **Nama** | Fatih Ananda Riadi |
| **NIM** | 251110022 |
| **API online** | https://fatihanandariadidev.pythonanywhere.com/api |
| **Repository** | https://github.com/NANDUY-stack/uts-pbo-data-mahasiswa |

## Screenshot
![Tampilan aplikasi](screenshot/app.png)

*Screenshot diambil sebelum pembaruan. Versi sekarang menambah baris status di bagian bawah dan IPK dua angka desimal.*

## Fitur
- Menampilkan, menambah, mengubah, dan menghapus data mahasiswa
- Refresh data dan Reset form
- Validasi NIM, nama, jurusan, dan IPK (di aplikasi dan di API)
- Pesan berhasil dan gagal, termasuk saat internet atau server bermasalah

## Struktur Folder
```
UTSpbo2DataMahasiswa/
├── main.py                  Menjalankan aplikasi desktop
├── config.py                Alamat API
├── domain/                  Data inti (entity dan kontrak repository)
├── usecases/                Aturan bisnis dan validasi
├── infrastructure/          Komunikasi dengan REST API
├── presentation/            Tampilan (view) dan pengendali (controller)
├── api/
│   ├── app.py                       REST API Flask + SQLite
│   ├── requirements.txt             Kebutuhan server
│   ├── pythonanywhere_wsgi.py       Konfigurasi WSGI
│   └── setup_pythonanywhere.sh      Setup otomatis di PythonAnywhere
├── tests/                   Pengujian otomatis
├── docs/                    Panduan
├── jalankan_aplikasi.bat    Klik dua kali untuk menjalankan (Windows)
├── build_exe.bat            Membuat file .exe (Windows)
└── requirements.txt         Kebutuhan untuk komputer sendiri
```

## Instalasi (di komputer sendiri)
1. Pasang Python 3.10 atau lebih baru dari https://www.python.org (centang **Add Python to PATH**).
2. Buka terminal di folder proyek.
3. Jalankan:
```
python -m pip install -r requirements.txt
```

## Cara Menjalankan
API harus sudah di-deploy (lihat [Panduan PythonAnywhere](docs/PANDUAN_PYTHONANYWHERE.md)).

```
python main.py
```
Di Windows bisa juga klik dua kali `jalankan_aplikasi.bat`.

## Cara Memakai Aplikasi
| Ingin | Lakukan |
|---|---|
| Menambah | Isi semua kolom, klik **Tambah** |
| Mengubah | Klik baris di tabel, ubah nama/jurusan/IPK, klik **Update** |
| Menghapus | Klik baris di tabel, klik **Hapus**, pilih Yes |
| Mengosongkan form | Klik **Reset** |
| Memuat ulang data | Klik **Refresh** |

NIM tidak bisa diubah. Jika NIM salah, hapus data lalu tambahkan lagi.

## Aturan Validasi
| Kolom | Aturan |
|---|---|
| NIM | Angka saja, 5–20 digit, tidak boleh kembar |
| Nama | 2–100 karakter; huruf, spasi, titik, koma, apostrof, tanda hubung |
| Jurusan | 2–100 karakter, harus mengandung huruf |
| IPK | 0.00–4.00, boleh memakai koma (3,5), disimpan dua desimal |

## Daftar Endpoint
Alamat dasar: `https://fatihanandariadidev.pythonanywhere.com`

| Method | Endpoint | Fungsi | Berhasil | Gagal |
|---|---|---|---|---|
| GET | `/api` | Cek API aktif | 200 | |
| GET | `/api/mahasiswa` | Semua mahasiswa | 200 | |
| GET | `/api/mahasiswa/<nim>` | Satu mahasiswa | 200 | 404 |
| POST | `/api/mahasiswa` | Tambah | 201 | 400, 409 |
| PUT | `/api/mahasiswa/<nim>` | Ubah | 200 | 400, 404 |
| DELETE | `/api/mahasiswa/<nim>` | Hapus | 200 | 404 |

URL untuk dicoba di browser (hanya GET):
- https://fatihanandariadidev.pythonanywhere.com/api
- https://fatihanandariadidev.pythonanywhere.com/api/mahasiswa
- https://fatihanandariadidev.pythonanywhere.com/api/mahasiswa/2024001 (jika data contoh masih ada)

Contoh data untuk POST dan PUT:
```json
{"nim": "251110022", "nama": "Fatih Ananda Riadi", "jurusan": "Teknik Informatika", "ipk": 3.5}
```

## Pengujian
```
python -m unittest discover -s tests -v
python tests/cek_api_online.py
```
Perintah pertama memakai database sementara. Perintah kedua menguji API online, membuat satu data uji, lalu menghapusnya.
Rincian: [Hasil Pengujian](docs/HASIL_PENGUJIAN.md).

## Membuat File .exe (opsional, Windows)
Klik dua kali `build_exe.bat`. Hasilnya `dist/app_mahasiswa.exe`.

## Panduan Lain
- [Deployment PythonAnywhere](docs/PANDUAN_PYTHONANYWHERE.md)
- [Upload ke GitHub](docs/PANDUAN_GITHUB.md)
- [Kumpulan perintah terminal](docs/PERINTAH_TERMINAL.md)

## Catatan Keamanan
Proyek tugas ini **tidak memakai login**. Siapa pun yang tahu alamat API bisa mengubah data,
jadi jangan masukkan data pribadi yang sensitif. Jangan menaruh password atau token di dalam kode.
