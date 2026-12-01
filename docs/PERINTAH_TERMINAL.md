# Kumpulan Perintah Terminal

Fatih Ananda Riadi — 251110022

## A. PythonAnywhere (Bash console)
Setelah ZIP di-upload dan web app dibuat:
```bash
cd ~ && unzip -o UTSpbo2DataMahasiswa_FINAL.zip
bash ~/UTSpbo2DataMahasiswa/api/setup_pythonanywhere.sh python3.13
```
Lalu di tab Web isi Virtualenv `/home/fatihanandariadidev/venv-mahasiswa` dan klik Reload.

## B. Menjalankan Aplikasi (Windows, di folder proyek)
```
python -m pip install -r requirements.txt
python main.py
```

## C. Pengujian
```
python -m unittest discover -s tests -v
python tests/cek_api_online.py
```

## D. Upload ke GitHub (Git Bash, di folder proyek)
```bash
git remote -v
git add -A
git status
git commit -m "Perbaiki API, aplikasi desktop, dan dokumentasi"
git pull --rebase origin main
git push origin main
```

## E. Coba CRUD Manual (Windows PowerShell)
```powershell
$api = "https://fatihanandariadidev.pythonanywhere.com/api/mahasiswa"

# Tampilkan semua
Invoke-RestMethod $api

# Tambah
$data = @{ nim="251110022"; nama="Fatih Ananda Riadi"; jurusan="Teknik Informatika"; ipk=3.5 } | ConvertTo-Json
Invoke-RestMethod $api -Method Post -ContentType "application/json" -Body $data

# Tampilkan satu
Invoke-RestMethod "$api/251110022"

# Ubah
$ubah = @{ nama="Fatih Ananda Riadi"; jurusan="Teknik Informatika"; ipk=3.75 } | ConvertTo-Json
Invoke-RestMethod "$api/251110022" -Method Put -ContentType "application/json" -Body $ubah

# Hapus
Invoke-RestMethod "$api/251110022" -Method Delete
```

## F. Membuat .exe
```
.\build_exe.bat
```
