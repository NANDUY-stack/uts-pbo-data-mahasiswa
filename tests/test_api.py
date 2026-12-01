"""Pengujian REST API: CRUD dan validasi."""
import unittest

from bantuan import database_baru

VALID = {"nim": "251110022", "nama": "Fatih Ananda Riadi", "jurusan": "Teknik Informatika", "ipk": 3.5}


class ApiTest(unittest.TestCase):
    def setUp(self):
        self.module = database_baru()
        self.c = self.module.app.test_client()

    def tambah(self, **ubah):
        return self.c.post("/api/mahasiswa", json={**VALID, **ubah})

    def test_info_dan_daftar(self):
        self.assertEqual(self.c.get("/api").status_code, 200)
        r = self.c.get("/api/mahasiswa")
        self.assertEqual(r.status_code, 200)
        self.assertEqual(len(r.get_json()), 2)
        self.assertEqual(self.c.get("/api/mahasiswa/").status_code, 200)

    def test_siklus_crud(self):
        self.assertEqual(self.tambah().status_code, 201)
        r = self.c.get("/api/mahasiswa/251110022")
        self.assertEqual(r.get_json(), VALID)
        baru = {"nama": "Fatih A. Riadi", "jurusan": "Sistem Informasi", "ipk": "3,75"}
        self.assertEqual(self.c.put("/api/mahasiswa/251110022", json=baru).status_code, 200)
        self.assertEqual(self.c.get("/api/mahasiswa/251110022").get_json()["ipk"], 3.75)
        self.assertEqual(self.c.delete("/api/mahasiswa/251110022").status_code, 200)
        self.assertEqual(self.c.get("/api/mahasiswa/251110022").status_code, 404)

    def test_nim_ganda(self):
        self.tambah()
        r = self.tambah()
        self.assertEqual(r.status_code, 409)
        self.assertEqual(r.get_json()["error"], "NIM sudah terdaftar")

    def test_ipk_valid(self):
        for i, ipk in enumerate([0, 4, "0", "4.00", "3,5", 2.5]):
            with self.subTest(ipk=ipk):
                self.assertEqual(self.tambah(nim=f"900000{i}", ipk=ipk).status_code, 201)

    def test_ipk_tidak_valid(self):
        for ipk in [-0.01, 4.01, 5, "abc", "", "  ", None, True, "nan", "inf", [], {}, 10 ** 400]:
            with self.subTest(ipk=ipk):
                self.assertEqual(self.tambah(ipk=ipk).status_code, 400)

    def test_field_tidak_valid(self):
        kasus = {
            "nim": ["", "abc", "1234", "1" * 21, "12/345", "12345 6", True, 1.5, None],
            "nama": ["", "   ", "A", "12345", "Budi123", "x" * 101, 123, ["a"]],
            "jurusan": ["", "  ", "1", "12345", "x" * 101, 7],
        }
        for field, nilai in kasus.items():
            for v in nilai:
                with self.subTest(field=field, nilai=v):
                    self.assertEqual(self.tambah(**{field: v}).status_code, 400)
        self.assertEqual(len(self.c.get("/api/mahasiswa").get_json()), 2)

    def test_body_rusak(self):
        for kw in [{}, {"data": "{rusak", "content_type": "application/json"}, {"json": [1, 2]},
                   {"json": "teks"}, {"json": 5}, {"data": "nim=1"}]:
            with self.subTest(kw=kw):
                self.assertEqual(self.c.post("/api/mahasiswa", **kw).status_code, 400)
                self.assertEqual(self.c.put("/api/mahasiswa/2024001", **kw).status_code, 400)

    def test_tidak_ditemukan_dan_salah_alamat(self):
        isi = {"nama": "Budi", "jurusan": "TI", "ipk": 3}
        for r in [self.c.get("/api/mahasiswa/999999"), self.c.put("/api/mahasiswa/999999", json=isi),
                  self.c.delete("/api/mahasiswa/999999"), self.c.get("/api/salah")]:
            self.assertEqual(r.status_code, 404)
            self.assertIn("error", r.get_json())
        r = self.c.delete("/api/mahasiswa")
        self.assertEqual(r.status_code, 405)
        self.assertIn("error", r.get_json())

    def test_nim_tidak_boleh_diubah(self):
        isi = {"nim": "999999", "nama": "Budi", "jurusan": "TI", "ipk": 3}
        self.assertEqual(self.c.put("/api/mahasiswa/2024001", json=isi).status_code, 400)

    def test_data_terlalu_besar(self):
        self.assertEqual(self.tambah(nama="a" * 20000).status_code, 413)

    def test_sql_injection_tidak_berpengaruh(self):
        self.assertEqual(self.c.delete("/api/mahasiswa/' OR '1'='1").status_code, 404)
        self.assertEqual(len(self.c.get("/api/mahasiswa").get_json()), 2)

    def test_data_permanen_dan_contoh_tidak_muncul_lagi(self):
        self.c.delete("/api/mahasiswa/2024001")
        self.c.delete("/api/mahasiswa/2024002")
        self.module.init_db()  # sama seperti web app di-Reload
        self.assertEqual(self.c.get("/api/mahasiswa").get_json(), [])
        self.tambah()
        self.module.init_db()
        self.assertEqual(self.c.get("/api/mahasiswa").get_json(), [VALID])

    def test_error_database_berbentuk_json(self):
        with self.module.database() as conn:
            conn.execute("DROP TABLE mahasiswa")
        with self.assertLogs(self.module.app.logger, "ERROR"):
            r = self.c.get("/api/mahasiswa")
        self.assertEqual(r.status_code, 500)
        self.assertIn("error", r.get_json())


if __name__ == "__main__":
    unittest.main()
