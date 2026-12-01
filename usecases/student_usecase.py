# usecases/student_usecase.py - aturan bisnis dan validasi input
import re

from domain.entities import Mahasiswa
from domain.repository import StudentRepositoryInterface


class StudentUseCase:
    def __init__(self, repository: StudentRepositoryInterface):
        self.repository = repository

    @staticmethod
    def _build(nim, nama, jurusan, ipk, data_baru: bool) -> Mahasiswa:
        nim, nama, jurusan, ipk = (str(v).strip() for v in (nim, nama, jurusan, ipk))
        if not nim or not nama or not jurusan or not ipk:
            raise ValueError("Semua field wajib diisi!")
        # Format NIM hanya diperiksa saat menambah, agar data lama tetap bisa diubah.
        if data_baru and not re.fullmatch(r"[0-9]{5,20}", nim):
            raise ValueError("NIM harus berupa angka, 5 sampai 20 digit!")
        for label, value in (("Nama", nama), ("Jurusan", jurusan)):
            if not 2 <= len(value) <= 100:
                raise ValueError(f"{label} harus 2 sampai 100 karakter!")
            if not any(c.isalpha() for c in value):
                raise ValueError(f"{label} harus mengandung huruf!")
        if not all(c.isalpha() or c in " .,'’`-" for c in nama):
            raise ValueError(
                "Nama hanya boleh berisi huruf, spasi, titik, koma, apostrof, dan tanda hubung!"
            )
        try:
            nilai = float(ipk.replace(",", "."))
        except ValueError:
            raise ValueError("IPK harus berupa angka!")
        if not 0 <= nilai <= 4:  # "nan" dan "inf" juga ditolak di sini
            raise ValueError("IPK harus antara 0.00 - 4.00!")
        return Mahasiswa(nim=nim, nama=nama, jurusan=jurusan, ipk=round(nilai, 2))

    def list_students(self):
        return self.repository.get_all()

    def create_student(self, nim, nama, jurusan, ipk):
        return self.repository.add(self._build(nim, nama, jurusan, ipk, data_baru=True))

    def update_student(self, nim, nama, jurusan, ipk):
        return self.repository.update(self._build(nim, nama, jurusan, ipk, data_baru=False))

    def delete_student(self, nim):
        if not nim:
            raise ValueError("Pilih data mahasiswa yang akan dihapus!")
        return self.repository.delete(nim)
