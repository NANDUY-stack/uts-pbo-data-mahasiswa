# Panduan Deployment PythonAnywhere

Fatih Ananda Riadi — 251110022

Siapkan file **UTSpbo2DataMahasiswa_FINAL.zip**. Ikuti urutannya.

## Langkah 1 — Upload ZIP
1. Login ke https://www.pythonanywhere.com dengan akun `fatihanandariadidev`.
2. Buka tab **Files**. Pastikan posisinya di `/home/fatihanandariadidev`.
3. Klik **Upload a file**, pilih ZIP, tunggu selesai.

## Langkah 2 — Ekstrak ZIP
1. Buka tab **Consoles**, klik **Bash**.
2. Salin perintah ini lalu tekan Enter:
```bash
cd ~ && unzip -o UTSpbo2DataMahasiswa_FINAL.zip
```

## Langkah 3 — Siapkan Web App
Buka tab **Web**.

**Jika belum punya web app:**
1. Klik **Add a new web app**, lalu **Next**.
2. Pilih **Manual configuration** (jangan pilih "Flask").
3. Pilih **Python 3.13**. Jika tidak ada, pilih versi tertinggi (minimal 3.10).
4. Klik **Next** sampai selesai.

**Jika web app sudah ada:** jangan buat baru. Cukup catat **Python version** yang tertulis.

## Langkah 4 — Jalankan Setup Otomatis
Kembali ke Bash. Ganti `3.13` jika versi di tab Web berbeda.
```bash
bash ~/UTSpbo2DataMahasiswa/api/setup_pythonanywhere.sh python3.13
```
Script ini membuat virtualenv, memasang Flask, membuat folder database, menguji API,
dan mengisi file WSGI (isi lama dicadangkan di `~/data_mahasiswa`).
Berhasil jika muncul tulisan **SELESAI**.

## Langkah 5 — Atur Virtualenv dan Reload
1. Di tab **Web**, bagian **Virtualenv**, isi:
```
/home/fatihanandariadidev/venv-mahasiswa
```
2. Klik centang untuk menyimpan.
3. Klik tombol hijau **Reload** di bagian atas.

## Langkah 6 — Cek Hasil
Buka https://fatihanandariadidev.pythonanywhere.com/api/mahasiswa

Berhasil jika tampil daftar data, diawali `[` dan diakhiri `]`.

Lalu di komputer sendiri, dari folder proyek:
```
python -m pip install -r requirements.txt
python tests/cek_api_online.py
```
Harus berakhir dengan **HASIL: SEMUA LULUS**.

---

## Cara Manual (hanya jika script gagal)
Di Bash:
```bash
python3.13 -m venv ~/venv-mahasiswa
~/venv-mahasiswa/bin/pip install -r ~/UTSpbo2DataMahasiswa/api/requirements.txt
mkdir -p ~/data_mahasiswa
cat ~/UTSpbo2DataMahasiswa/api/pythonanywhere_wsgi.py
```
Di tab **Web**, klik link **WSGI configuration file**, hapus seluruh isinya, tempel isi file
yang tampil dari perintah `cat`, klik **Save**. Lanjutkan Langkah 5.

## Lokasi Database
```
/home/fatihanandariadidev/data_mahasiswa/db_kampus.sqlite3
```
Database berada di luar folder proyek, sehingga upload ulang source code tidak menimpanya.
Data contoh hanya dibuat saat database pertama kali dibuat.

Jika Anda punya database lama, script menyalinnya otomatis bila hanya ditemukan satu.
Jika ditemukan beberapa, salin yang benar (ganti LOKASI_LAMA), lalu klik **Reload**:
```bash
cp LOKASI_LAMA ~/data_mahasiswa/db_kampus.sqlite3
```

## Memperbarui Kode
Upload ZIP baru, lalu:
```bash
cd ~ && unzip -o UTSpbo2DataMahasiswa_FINAL.zip
```
Klik **Reload** di tab Web.

## Akun Gratis Punya Masa Aktif
Web app gratis kedaluwarsa setelah 1 bulan. Login secara berkala, buka tab **Web**,
klik **Run until 1 month from today**. Lakukan juga menjelang hari penilaian.

## Jika Ada Masalah
Buka tab **Web** → **Error log**, baca baris paling bawah.

| Gejala | Solusi |
|---|---|
| `No module named 'flask'` | Isi kolom Virtualenv (Langkah 5), Reload |
| `No module named 'app'` | Jalankan ulang Langkah 4, Reload |
| Versi Python tidak cocok | Jalankan Langkah 4 dengan versi yang sama dengan tab Web |
| Halaman "Coming Soon" atau tulisan Hello | WSGI belum terisi: ulangi Langkah 4, Reload |
| "Something went wrong" | Baca Error log |
| Web mati setelah beberapa minggu | Klik **Run until 1 month from today** |
| Tidak bisa membuka Bash baru | Tutup console lama (akun gratis dibatasi 2) |
