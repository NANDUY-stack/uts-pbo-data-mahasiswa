"""Pengujian lapisan aplikasi desktop terhadap server API sementara."""
import threading
import unittest
from unittest import mock

import requests
from werkzeug.serving import WSGIRequestHandler, make_server

from bantuan import database_baru

import config
from infrastructure.api_client import ApiClient
from infrastructure.student_repository import StudentRepository
from usecases.student_usecase import StudentUseCase


class Senyap(WSGIRequestHandler):
    def log(self, *args):
        pass


class DesktopTest(unittest.TestCase):
    def setUp(self):
        module = database_baru()
        self.server = make_server("127.0.0.1", 0, module.app, request_handler=Senyap)
        threading.Thread(target=self.server.serve_forever, daemon=True).start()
        self.url = f"http://127.0.0.1:{self.server.server_port}/api"
        self.uc = StudentUseCase(StudentRepository(ApiClient(self.url, timeout=5)))

    def tearDown(self):
        self.server.shutdown()
        self.server.server_close()

    def cari(self, nim):
        return next((m for m in self.uc.list_students() if m.nim == nim), None)

    def test_alamat_utama_online(self):
        self.assertEqual(config.API_URL, "https://fatihanandariadidev.pythonanywhere.com/api")

    def test_crud_lewat_http(self):
        self.uc.create_student("0012345", "Andi", "Teknik Informatika", "3,2")
        self.assertEqual(self.cari("0012345").ipk, 3.2)
        self.uc.update_student("0012345", "Andi Saputra", "Sistem Informasi", "4")
        self.assertEqual(self.cari("0012345").nama, "Andi Saputra")
        self.uc.delete_student("0012345")
        self.assertIsNone(self.cari("0012345"))

    def test_validasi_di_aplikasi(self):
        dasar = ["251110022", "Fatih", "TI", "3.5"]
        for posisi, nilai in [(0, ""), (0, "abc"), (1, ""), (1, "123"), (2, ""), (3, ""),
                              (3, "abc"), (3, "4.01"), (3, "-1"), (3, "nan"), (3, "inf")]:
            data = list(dasar)
            data[posisi] = nilai
            with self.subTest(data=data), self.assertRaises(ValueError):
                self.uc.create_student(*data)
        self.assertEqual(len(self.uc.list_students()), 2)

    def test_pesan_error_dari_server(self):
        self.uc.create_student("251110022", "Fatih", "TI", "3.5")
        with self.assertRaisesRegex(RuntimeError, "NIM sudah terdaftar"):
            self.uc.create_student("251110022", "Fatih", "TI", "3.5")
        with self.assertRaisesRegex(RuntimeError, "tidak ditemukan"):
            self.uc.delete_student("999999")

    def test_gagal_terhubung(self):
        client = ApiClient(self.url)
        for exc, teks in [(requests.exceptions.ConnectionError, "Tidak bisa terhubung"),
                          (requests.exceptions.ReadTimeout, "terlalu lama")]:
            with mock.patch("requests.request", side_effect=exc):
                with self.assertRaisesRegex(ConnectionError, teks):
                    client.get("/mahasiswa")

    def test_jawaban_bukan_json(self):
        for ok, status, teks in [(False, 502, "HTTP 502"), (True, 200, "bukan data API")]:
            palsu = mock.Mock(ok=ok, status_code=status)
            palsu.json.side_effect = ValueError
            with mock.patch("requests.request", return_value=palsu):
                with self.assertRaisesRegex(RuntimeError, teks):
                    ApiClient(self.url).get("/mahasiswa")


if __name__ == "__main__":
    unittest.main()
