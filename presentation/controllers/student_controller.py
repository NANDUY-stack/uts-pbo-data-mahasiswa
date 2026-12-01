# presentation/controllers/student_controller.py
from usecases.student_usecase import StudentUseCase
from presentation.view.student_view import StudentView


class StudentController:
    def __init__(self, usecase: StudentUseCase, view: StudentView):
        self.usecase = usecase
        self.view = view
        self.view.set_controller(self)

    def _call(self, func, *args):
        """Jalankan permintaan ke API sambil menampilkan kursor menunggu."""
        self.view.set_busy(True)
        try:
            return func(*args)
        finally:
            self.view.set_busy(False)

    def load_students(self):
        try:
            students = self._call(self.usecase.list_students)
            self.view.display_students(students)
            self.view.set_status(f"Terhubung ke API. Jumlah data: {len(students)}")
        except Exception as e:
            self.view.set_status("Gagal mengambil data dari API.")
            self.view.show_error("Error", str(e))

    def add_student(self):
        try:
            self._call(self.usecase.create_student, *self.view.get_inputs())
            self.view.show_info("Sukses", "Data mahasiswa berhasil ditambahkan!")
            self.view.clear_inputs()
            self.load_students()
        except Exception as e:
            self.view.show_error("Error", str(e))

    def update_student(self):
        try:
            inputs = self.view.get_inputs()
            if self.view.selected_nim and inputs[0] != self.view.selected_nim:
                raise ValueError("NIM tidak bisa diubah. Klik Reset jika ingin mengisi data lain.")
            self._call(self.usecase.update_student, *inputs)
            self.view.show_info("Sukses", "Data mahasiswa berhasil diubah!")
            self.view.clear_inputs()
            self.load_students()
        except Exception as e:
            self.view.show_error("Error", str(e))

    def delete_student(self):
        try:
            nim = self.view.get_inputs()[0]
            if not nim:
                raise ValueError("Pilih data mahasiswa yang akan dihapus!")
            if not self.view.confirm("Konfirmasi", f"Yakin hapus mahasiswa dengan NIM {nim}?"):
                return
            self._call(self.usecase.delete_student, nim)
            self.view.show_info("Sukses", "Data mahasiswa berhasil dihapus!")
            self.view.clear_inputs()
            self.load_students()
        except Exception as e:
            self.view.show_error("Error", str(e))
