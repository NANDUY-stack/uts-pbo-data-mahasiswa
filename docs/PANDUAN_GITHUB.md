# Panduan Upload GitHub

Fatih Ananda Riadi — 251110022

Repository: https://github.com/NANDUY-stack/uts-pbo-data-mahasiswa

Folder proyek hasil ekstrak sudah berisi pengaturan Git (`.git`) dengan remote yang benar.
Perubahan baru **belum di-commit**; Anda yang melakukannya.

## Langkah 1 — Persiapan
1. Pasang Git dari https://git-scm.com.
2. Ekstrak ZIP ke **folder baru** (jangan ditimpa ke folder lama).
3. Buka folder `UTSpbo2DataMahasiswa`, klik kanan, pilih **Open Git Bash here**.

## Langkah 2 — Periksa
```bash
git remote -v
git status
```
Remote harus `https://github.com/NANDUY-stack/uts-pbo-data-mahasiswa.git`.
Tulisan `deleted` pada `dist/app_mahasiswa.exe` dan file kosong (`+`, `At`, `git`, `operable`, `path`) itu **memang benar**.

## Langkah 3 — Simpan Perubahan
```bash
git add -A
git status
```
Pastikan tidak ada file `.sqlite3`, `.env`, atau file berisi password. Lalu:
```bash
git commit -m "Perbaiki API, aplikasi desktop, dan dokumentasi"
```
Jika Git meminta identitas, jalankan ini (isi email akun GitHub Anda), lalu ulangi commit:
```bash
git config user.name "Fatih Ananda Riadi"
git config user.email "EMAIL_GITHUB_ANDA"
```

## Langkah 4 — Upload
```bash
git pull --rebase origin main
git push origin main
```
Jika muncul jendela login, masuk dengan akun yang punya akses ke repository.
Jika terminal meminta password, yang dimasukkan adalah **Personal Access Token**, bukan password akun.
Jangan pernah menyimpan token di dalam file proyek.

## Update Berikutnya
```bash
git add -A
git commit -m "Jelaskan perubahan Anda"
git pull --rebase origin main
git push origin main
```

## Jika Ada Masalah
| Pesan | Solusi |
|---|---|
| `CONFLICT` saat pull | `git rebase --abort`, jangan dipaksa; minta bantuan dengan menyalin pesannya |
| `403` / `Permission denied` | Anda login dengan akun GitHub yang salah |
| `nothing to commit` | Tidak ada perubahan baru |

Jangan gunakan `git push --force`.

## Tentang File .exe
File `.exe` lama dihapus karena masih mengarah ke alamat API lain (`zyyan.pythonanywhere.com`).
Folder `dist/` sekarang diabaikan Git. (File lama masih ada di riwayat commit.)
Jika dosen meminta `.exe` di GitHub: jalankan `build_exe.bat`, uji, lalu:
```bash
git add -f dist/app_mahasiswa.exe
git commit -m "Tambah file exe"
git push origin main
```
