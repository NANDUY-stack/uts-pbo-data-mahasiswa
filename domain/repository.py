# domain/repository.py - kontrak penyimpanan data mahasiswa
from abc import ABC, abstractmethod

from domain.entities import Mahasiswa


class StudentRepositoryInterface(ABC):
    @abstractmethod
    def get_all(self) -> list:
        ...

    @abstractmethod
    def add(self, mhs: Mahasiswa):
        ...

    @abstractmethod
    def update(self, mhs: Mahasiswa):
        ...

    @abstractmethod
    def delete(self, nim: str):
        ...
