class Dosen:
    def __init__(self, nama, nidn):
        self.nama = nama
        self.nidn = nidn

    def ajar_mata_kuliah(self, mata_kuliah):
        return f"Dosen {self.nama} (NIDN: {self.nidn}) mengajar mata kuliah {mata_kuliah}."


# Pembuatan (instansiasi) 2 object dosen
dosen1 = Dosen("Dr. Andi Wijaya, M.Kom.", "0112088501")
dosen2 = Dosen("Rina Kartika, S.T., M.T.", "0124059002")

# Pemanggilan method
print(dosen1.ajar_mata_kuliah("Pemrograman Berorientasi Objek"))
print(dosen2.ajar_mata_kuliah("Basis Data"))