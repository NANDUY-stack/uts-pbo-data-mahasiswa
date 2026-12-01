"""Pembantu pengujian: memakai database sementara, data asli tidak disentuh."""
import os
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT, os.path.join(ROOT, "api")]

_TMP = tempfile.TemporaryDirectory()
os.environ["DB_PATH"] = os.path.join(_TMP.name, "awal.sqlite3")

import app as api_module  # noqa: E402

_nomor = 0


def database_baru():
    global _nomor
    _nomor += 1
    api_module.DB_PATH = os.path.join(_TMP.name, f"uji{_nomor}.sqlite3")
    api_module.init_db()
    return api_module
