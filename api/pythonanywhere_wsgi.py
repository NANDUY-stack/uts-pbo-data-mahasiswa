# Konfigurasi WSGI PythonAnywhere - REST API Data Mahasiswa
# Nama: Fatih Ananda Riadi | NIM: 251110022
#
# Isi file ini disalin ke:
# /var/www/fatihanandariadidev_pythonanywhere_com_wsgi.py
# (otomatis dilakukan oleh setup_pythonanywhere.sh, atau salin manual)
import os
import sys

PROJECT_DIR = "/home/fatihanandariadidev/UTSpbo2DataMahasiswa/api"
DB_PATH = "/home/fatihanandariadidev/data_mahasiswa/db_kampus.sqlite3"

if PROJECT_DIR not in sys.path:
    sys.path.insert(0, PROJECT_DIR)

os.environ["DB_PATH"] = DB_PATH  # harus diatur sebelum aplikasi di-import

from app import app as application  # noqa: E402,F401
