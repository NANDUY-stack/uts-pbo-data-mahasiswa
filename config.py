# config.py - pengaturan aplikasi desktop
import os

# Alamat REST API online (PythonAnywhere).
# Variabel lingkungan MAHASISWA_API_URL hanya dipakai bila ingin mengganti alamat saat pengujian.
API_URL = os.environ.get("MAHASISWA_API_URL", "https://fatihanandariadidev.pythonanywhere.com/api")

# Batas waktu menunggu jawaban server (detik)
API_TIMEOUT = 15
