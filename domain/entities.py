class Mahasiswa:
    def __init__(self, nim: str, nama: str, jurusan: str, ipk: float):
        self.nim = nim
        self.nama = nama
        self.jurusan = jurusan
        self.ipk = ipk

    def to_dict(self):
        return {"nim": self.nim, "nama": self.nama, "jurusan": self.jurusan, "ipk": self.ipk}
