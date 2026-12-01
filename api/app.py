# api/app.py - REST API Data Mahasiswa (Flask + SQLite)
# Nama: Fatih Ananda Riadi | NIM: 251110022
import math
import os
import re
import sqlite3
from contextlib import contextmanager

from flask import Flask, jsonify, request
from werkzeug.exceptions import HTTPException

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Di PythonAnywhere, lokasi database diatur lewat file WSGI (variabel DB_PATH)
# supaya database berada di luar folder source code dan tidak ikut tertimpa.
DB_PATH = os.environ.get("DB_PATH") or os.path.join(BASE_DIR, "db_kampus.sqlite3")

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 16 * 1024  # batas ukuran data kiriman: 16 KB
app.url_map.strict_slashes = False  # /api/mahasiswa/ sama dengan /api/mahasiswa
app.json.sort_keys = False


@contextmanager
def database():
    """Buka koneksi, simpan perubahan jika sukses, dan selalu tutup koneksi."""
    conn = sqlite3.connect(DB_PATH, timeout=10)
    conn.row_factory = sqlite3.Row
    try:
        with conn:
            yield conn
    finally:
        conn.close()


def init_db():
    os.makedirs(os.path.dirname(os.path.abspath(DB_PATH)), exist_ok=True)
    with database() as conn:
        sudah_ada = conn.execute(
            "SELECT 1 FROM sqlite_master WHERE type='table' AND name='mahasiswa'"
        ).fetchone()
        if sudah_ada:
            return
        conn.execute(
            """CREATE TABLE mahasiswa (
                nim     TEXT PRIMARY KEY,
                nama    TEXT NOT NULL,
                jurusan TEXT NOT NULL,
                ipk     REAL NOT NULL
            )"""
        )
        # Data contoh hanya diisi satu kali, saat tabel baru dibuat.
        conn.executemany(
            "INSERT INTO mahasiswa (nim, nama, jurusan, ipk) VALUES (?, ?, ?, ?)",
            [("2024001", "Budi Santoso", "Teknik Informatika", 3.45),
             ("2024002", "Siti Aminah", "Sistem Informasi", 3.80)],
        )


init_db()


def row_to_dict(row):
    return {"nim": row["nim"], "nama": row["nama"], "jurusan": row["jurusan"], "ipk": float(row["ipk"])}


def find(conn, nim):
    return conn.execute("SELECT * FROM mahasiswa WHERE nim=?", (nim,)).fetchone()


def error(message, status):
    return jsonify(error=message), status


def validate(data, need_nim=True):
    """Periksa data kiriman. Hasil: (data_bersih, pesan_error)."""
    if not isinstance(data, dict):
        return None, "Data harus berupa objek JSON (Content-Type: application/json)"

    fields = ["nim", "nama", "jurusan", "ipk"] if need_nim else ["nama", "jurusan", "ipk"]
    for field in fields:
        value = data.get(field)
        if value is None or (isinstance(value, str) and not value.strip()):
            return None, f"Field '{field}' wajib diisi"

    clean = {}

    if need_nim:
        nim = data["nim"]
        if isinstance(nim, int) and not isinstance(nim, bool):
            nim = str(nim)
        if not isinstance(nim, str) or not re.fullmatch(r"[0-9]{5,20}", nim.strip()):
            return None, "NIM harus berupa angka, 5 sampai 20 digit"
        clean["nim"] = nim.strip()

    for field, label in (("nama", "Nama"), ("jurusan", "Jurusan")):
        value = data[field]
        if not isinstance(value, str):
            return None, f"{label} harus berupa teks"
        value = value.strip()
        if not 2 <= len(value) <= 100:
            return None, f"{label} harus 2 sampai 100 karakter"
        if not any(c.isalpha() for c in value):
            return None, f"{label} harus mengandung huruf"
        clean[field] = value

    if not all(c.isalpha() or c in " .,'’`-" for c in clean["nama"]):
        return None, "Nama hanya boleh berisi huruf, spasi, titik, koma, apostrof, dan tanda hubung"

    ipk = data["ipk"]
    if isinstance(ipk, bool):
        return None, "IPK harus berupa angka"
    try:
        if isinstance(ipk, str):
            ipk = ipk.strip().replace(",", ".")
        ipk = float(ipk)
    except (TypeError, ValueError, OverflowError):
        return None, "IPK harus berupa angka"
    if not math.isfinite(ipk):
        return None, "IPK harus berupa angka"
    if not 0 <= ipk <= 4:
        return None, "IPK harus antara 0.00 - 4.00"
    clean["ipk"] = round(ipk, 2)
    return clean, None


@app.get("/")
@app.get("/api")
def index():
    return jsonify(
        message="REST API Data Mahasiswa aktif",
        endpoints=[
            "GET /api/mahasiswa",
            "GET /api/mahasiswa/<nim>",
            "POST /api/mahasiswa",
            "PUT /api/mahasiswa/<nim>",
            "DELETE /api/mahasiswa/<nim>",
        ],
    )


@app.get("/api/mahasiswa")
def list_mahasiswa():
    with database() as conn:
        data = [row_to_dict(r) for r in conn.execute("SELECT * FROM mahasiswa ORDER BY nim")]
    return jsonify(data)


@app.get("/api/mahasiswa/<nim>")
def get_mahasiswa(nim):
    with database() as conn:
        row = find(conn, nim)
    if not row:
        return error("Mahasiswa tidak ditemukan", 404)
    return jsonify(row_to_dict(row))


@app.post("/api/mahasiswa")
def create_mahasiswa():
    data, pesan = validate(request.get_json(silent=True))
    if pesan:
        return error(pesan, 400)
    try:
        with database() as conn:
            conn.execute(
                "INSERT INTO mahasiswa (nim, nama, jurusan, ipk) VALUES (:nim, :nama, :jurusan, :ipk)",
                data,
            )
    except sqlite3.IntegrityError:
        return error("NIM sudah terdaftar", 409)
    return jsonify(message="Data berhasil ditambahkan", data=data), 201


@app.put("/api/mahasiswa/<nim>")
def update_mahasiswa(nim):
    body = request.get_json(silent=True)
    data, pesan = validate(body, need_nim=False)
    if pesan:
        return error(pesan, 400)
    if body.get("nim") not in (None, "") and str(body["nim"]).strip() != nim:
        return error("NIM tidak boleh diubah", 400)
    with database() as conn:
        cursor = conn.execute(
            "UPDATE mahasiswa SET nama=?, jurusan=?, ipk=? WHERE nim=?",
            (data["nama"], data["jurusan"], data["ipk"], nim),
        )
    if cursor.rowcount == 0:
        return error("Mahasiswa tidak ditemukan", 404)
    return jsonify(message="Data berhasil diubah", data={"nim": nim, **data})


@app.delete("/api/mahasiswa/<nim>")
def delete_mahasiswa(nim):
    with database() as conn:
        cursor = conn.execute("DELETE FROM mahasiswa WHERE nim=?", (nim,))
    if cursor.rowcount == 0:
        return error("Mahasiswa tidak ditemukan", 404)
    return jsonify(message="Data berhasil dihapus")


@app.errorhandler(HTTPException)
def handle_http_error(exc):
    pesan = {
        404: "Alamat endpoint tidak ditemukan",
        405: "Method tidak diizinkan untuk endpoint ini",
        413: "Data yang dikirim terlalu besar",
    }.get(exc.code, exc.description)
    return error(pesan, exc.code)


@app.errorhandler(Exception)
def handle_unexpected_error(exc):
    app.logger.exception("Kesalahan server: %s", exc)  # rinciannya ada di error log
    return error("Terjadi kesalahan pada server", 500)


if __name__ == "__main__":
    # Hanya untuk percobaan di komputer sendiri. PythonAnywhere memakai file WSGI.
    app.run(host="127.0.0.1", port=5000)
