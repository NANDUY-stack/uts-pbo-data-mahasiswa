#!/bin/bash
# Setup otomatis REST API di PythonAnywhere.
# Pakai di Bash console PythonAnywhere:
#   bash ~/UTSpbo2DataMahasiswa/api/setup_pythonanywhere.sh python3.13
# Ganti python3.13 sesuai versi Python yang tertulis di tab Web.
set -eu

API_DIR="$(cd "$(dirname "$0")" && pwd)"
PY="${1:-python3.13}"
USERNAME="$(whoami)"
VENV="$HOME/venv-mahasiswa"
DATA_DIR="$HOME/data_mahasiswa"
DB="$DATA_DIR/db_kampus.sqlite3"
WSGI="/var/www/${USERNAME,,}_pythonanywhere_com_wsgi.py"

if ! command -v "$PY" >/dev/null 2>&1; then
    echo "GAGAL: $PY tidak tersedia. Contoh: bash $0 python3.10"
    exit 1
fi

echo "== 1. Menyiapkan virtualenv ($PY)"
MINTA="$("$PY" -c 'import sys; print("%d.%d" % sys.version_info[:2])')"
if [ -x "$VENV/bin/python" ]; then
    ADA="$("$VENV/bin/python" -c 'import sys; print("%d.%d" % sys.version_info[:2])' || echo rusak)"
    if [ "$ADA" != "$MINTA" ]; then
        rm -rf "$VENV"
    fi
fi
[ -x "$VENV/bin/python" ] || "$PY" -m venv "$VENV"

echo "== 2. Memasang Flask"
"$VENV/bin/python" -m pip install -q -r "$API_DIR/requirements.txt"

echo "== 3. Menyiapkan folder database permanen: $DATA_DIR"
mkdir -p "$DATA_DIR"
if [ ! -f "$DB" ]; then
    LAMA="$(find "$HOME" -name db_kampus.sqlite3 -not -path "$DATA_DIR/*" 2>/dev/null || true)"
    if [ -n "$LAMA" ] && [ "$(echo "$LAMA" | wc -l)" -eq 1 ]; then
        cp "$LAMA" "$DB"
        echo "   Database lama disalin dari: $LAMA"
    elif [ -n "$LAMA" ]; then
        echo "   PERHATIAN: ada beberapa database lama, tidak ada yang disalin otomatis:"
        echo "$LAMA"
    fi
fi

echo "== 4. Menguji API dan database"
DB_PATH="$DB" API_DIR="$API_DIR" "$VENV/bin/python" - <<'PYTHON'
import os, sys
sys.path.insert(0, os.environ["API_DIR"])
from app import app
r = app.test_client().get("/api/mahasiswa")
if r.status_code != 200:
    sys.exit(f"GAGAL: status {r.status_code} {r.get_data(as_text=True)}")
print(f"   OK, jumlah data mahasiswa: {len(r.get_json())}")
PYTHON

echo "== 5. Memasang konfigurasi WSGI"
if [ -f "$WSGI" ]; then
    cp "$WSGI" "$DATA_DIR/wsgi_cadangan_$(date +%Y%m%d_%H%M%S).py"
    sed -e "s|^PROJECT_DIR = .*|PROJECT_DIR = \"$API_DIR\"|" \
        -e "s|^DB_PATH = .*|DB_PATH = \"$DB\"|" \
        "$API_DIR/pythonanywhere_wsgi.py" > "$WSGI"
    echo "   OK: $WSGI sudah diisi"
else
    echo "   BELUM: $WSGI tidak ditemukan."
    echo "   Buat web app dulu di tab Web, lalu jalankan script ini sekali lagi."
    exit 1
fi

echo
echo "SELESAI. Sekarang buka tab Web:"
echo "  1) Isi kolom Virtualenv dengan: $VENV"
echo "  2) Pastikan Python version: $MINTA"
echo "  3) Klik tombol Reload"
echo "  4) Buka https://${USERNAME,,}.pythonanywhere.com/api/mahasiswa"
