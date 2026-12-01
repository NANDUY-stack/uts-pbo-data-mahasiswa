"""Pengujian tampilan Tkinter (kotak pesan diganti tiruan agar otomatis)."""
import threading
import unittest
from unittest import mock

from werkzeug.serving import make_server

from bantuan import database_baru
from test_desktop import Senyap

try:
    import tkinter

    tkinter.Tk().destroy()
    ADA_LAYAR = True
except Exception:
    ADA_LAYAR = False


@unittest.skipUnless(ADA_LAYAR, "Tkinter atau layar tidak tersedia")
class GuiTest(unittest.TestCase):
    def setUp(self):
        from infrastructure.api_client import ApiClient
        from infrastructure.student_repository import StudentRepository
        from presentation.controllers.student_controller import StudentController
        from presentation.view.student_view import StudentView
        from usecases.student_usecase import StudentUseCase

        module = database_baru()
        self.server = make_server("127.0.0.1", 0, module.app, request_handler=Senyap)
        threading.Thread(target=self.server.serve_forever, daemon=True).start()
        api = ApiClient(f"http://127.0.0.1:{self.server.server_port}/api", timeout=5)
        self.view = StudentView()
        self.view.show_info = mock.Mock()
        self.view.show_error = mock.Mock()
        self.view.confirm = mock.Mock(return_value=True)
        self.controller = StudentController(StudentUseCase(StudentRepository(api)), self.view)
        self.controller.load_students()
        self.view.update()

    def tearDown(self):
        self.view.destroy()
        self.server.shutdown()
        self.server.server_close()

    def tekan(self, teks):
        def cari(widget):
            for anak in widget.winfo_children():
                if anak.winfo_class() == "TButton" and str(anak.cget("text")) == teks:
                    return anak
                hasil = cari(anak)
                if hasil:
                    return hasil

        cari(self.view).invoke()
        self.view.update()

    def pilih(self, nim):
        self.view.tree.selection_set(nim)
        self.view.update()

    def baris(self):
        return self.view.tree.get_children()

    def test_alur_tombol(self):
        self.assertEqual(len(self.baris()), 2)

        self.view.set_inputs("0012345", "Andi", "Teknik Informatika", "3,5")
        self.tekan("Tambah")
        self.assertIn("0012345", self.baris())
        self.assertEqual(self.view.get_inputs(), ("", "", "", ""))

        self.pilih("0012345")
        self.assertEqual(self.view.get_inputs(), ("0012345", "Andi", "Teknik Informatika", "3.50"))
        self.view.set_inputs("0012345", "Andi Saputra", "Sistem Informasi", "3.9")
        self.tekan("Update")
        self.assertEqual(self.view.tree.set("0012345", "ipk"), "3.90")

        self.pilih("0012345")
        self.tekan("Hapus")
        self.assertNotIn("0012345", self.baris())
        self.assertEqual(self.view.show_info.call_count, 3)
        self.view.show_error.assert_not_called()

    def test_pesan_gagal(self):
        self.view.set_inputs("251110022", "Fatih", "TI", "9")
        self.tekan("Tambah")
        self.assertIn("IPK harus antara", self.view.show_error.call_args[0][1])
        self.tekan("Reset")
        self.tekan("Hapus")
        self.assertIn("Pilih data", self.view.show_error.call_args[0][1])

    def test_nim_baris_terpilih_tidak_boleh_diganti(self):
        self.pilih("2024001")
        self.view.set_inputs("2024002", "Salah Orang", "TI", "1")
        self.tekan("Update")
        self.assertIn("NIM tidak bisa diubah", self.view.show_error.call_args[0][1])
        self.assertEqual(self.view.tree.set("2024002", "nama"), "Siti Aminah")

    def test_reset_batal_hapus_dan_refresh(self):
        self.pilih("2024001")
        self.view.confirm.return_value = False
        self.tekan("Hapus")
        self.tekan("Refresh")
        self.assertEqual(len(self.baris()), 2)
        self.tekan("Reset")
        self.assertEqual(self.view.get_inputs(), ("", "", "", ""))
        self.assertIsNone(self.view.selected_nim)

    def test_server_mati(self):
        self.server.shutdown()
        self.server.server_close()
        self.tekan("Refresh")
        self.assertIn("Tidak bisa terhubung", self.view.show_error.call_args[0][1])
        self.assertIn("Gagal", self.view.status.get())


if __name__ == "__main__":
    unittest.main()
