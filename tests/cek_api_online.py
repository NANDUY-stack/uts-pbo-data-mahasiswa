"""Uji CRUD pada API ONLINE. Data uji sementara dibuat lalu dihapus lagi.

Pakai:  python tests/cek_api_online.py
"""
import os
import sys
import time

import requests

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import API_URL  # noqa: E402

BASE = (sys.argv[1] if len(sys.argv) > 1 else API_URL).rstrip("/")
NIM = "99" + str(int(time.time()))  # NIM sementara yang unik
gagal = 0


def cek(nama, method, path, harapan, **kw):
    global gagal
    r = requests.request(method, BASE + path, timeout=30, **kw)
    ok = r.status_code == harapan
    try:
        r.json()
    except ValueError:
        ok = False
    gagal += not ok
    print(f"[{'LULUS' if ok else 'GAGAL'}] {nama}: {method} {path} -> {r.status_code} (harapan {harapan})")
    return r


def main():
    global gagal
    print("Menguji:", BASE)
    data = {"nim": NIM, "nama": "Data Uji", "jurusan": "Teknik Informatika", "ipk": 3.5}
    path = f"/mahasiswa/{NIM}"
    if requests.get(BASE + path, timeout=30).status_code == 200:
        sys.exit("NIM uji sudah ada, jalankan ulang.")
    try:
        cek("Info API", "GET", "", 200)
        cek("Daftar mahasiswa", "GET", "/mahasiswa", 200)
        cek("IPK di atas 4 ditolak", "POST", "/mahasiswa", 400, json={**data, "ipk": 4.5})
        cek("IPK bukan angka ditolak", "POST", "/mahasiswa", 400, json={**data, "ipk": "abc"})
        cek("Tambah data", "POST", "/mahasiswa", 201, json=data)
        cek("NIM ganda ditolak", "POST", "/mahasiswa", 409, json=data)
        cek("Ambil satu data", "GET", path, 200)
        cek("Ubah data", "PUT", path, 200, json={**data, "ipk": 3.9})
        r = cek("Periksa hasil ubah", "GET", path, 200)
        if r.ok and r.json().get("ipk") != 3.9:
            gagal += 1
            print("[GAGAL] IPK tidak berubah")
        cek("Ubah dengan IPK negatif ditolak", "PUT", path, 400, json={**data, "ipk": -1})
        cek("Hapus data", "DELETE", path, 200)
        cek("Data sudah terhapus", "GET", path, 404)
    finally:
        requests.delete(BASE + path, timeout=30)  # bersih-bersih jika ada langkah yang gagal
    print("\nHASIL:", "SEMUA LULUS" if not gagal else f"{gagal} pemeriksaan GAGAL")
    sys.exit(1 if gagal else 0)


if __name__ == "__main__":
    try:
        main()
    except requests.exceptions.RequestException as exc:
        sys.exit(f"Tidak bisa terhubung ke API: {exc}")
