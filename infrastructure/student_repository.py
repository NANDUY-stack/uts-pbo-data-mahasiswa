# infrastructure/student_repository.py - akses data mahasiswa lewat REST API
from urllib.parse import quote

from domain.entities import Mahasiswa
from domain.repository import StudentRepositoryInterface
from infrastructure.api_client import ApiClient


class StudentRepository(StudentRepositoryInterface):
    def __init__(self, api: ApiClient):
        self.api = api

    @staticmethod
    def _path(nim: str) -> str:
        return f"/mahasiswa/{quote(nim, safe='')}"

    def get_all(self):
        data = self.api.get("/mahasiswa")
        try:
            return [Mahasiswa(d["nim"], d["nama"], d["jurusan"], float(d["ipk"])) for d in data]
        except (KeyError, TypeError, ValueError):
            raise RuntimeError("Format data dari API tidak sesuai.")

    def add(self, mhs: Mahasiswa):
        return self.api.post("/mahasiswa", mhs.to_dict())

    def update(self, mhs: Mahasiswa):
        return self.api.put(self._path(mhs.nim), mhs.to_dict())

    def delete(self, nim: str):
        return self.api.delete(self._path(nim))
