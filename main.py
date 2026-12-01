# main.py - titik awal aplikasi desktop Data Mahasiswa
# Nama: Fatih Ananda Riadi | NIM: 251110022
from config import API_TIMEOUT, API_URL
from infrastructure.api_client import ApiClient
from infrastructure.student_repository import StudentRepository
from presentation.controllers.student_controller import StudentController
from presentation.view.student_view import StudentView
from usecases.student_usecase import StudentUseCase


def main():
    repo = StudentRepository(ApiClient(API_URL, timeout=API_TIMEOUT))
    usecase = StudentUseCase(repo)
    view = StudentView()
    controller = StudentController(usecase, view)
    view.after(200, controller.load_students)  # jendela tampil dulu, baru ambil data
    view.mainloop()


if __name__ == "__main__":
    main()
