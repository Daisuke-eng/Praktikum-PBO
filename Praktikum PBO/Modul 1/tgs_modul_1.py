class Mahasiswa:
    # Class attribute
    universitas = "STITEK Bontang"

    # Constructor
    def __init__(self, nama, nim, jurusan, ipk=0.0):
        self.nama = nama
        self.nim = nim
        self.jurusan = jurusan
        self.ipk = ipk

    # Method perkenalan diri
    def perkenalan_diri(self):
        return (
            f"Halo, saya {self.nama} (NIM: {self.nim}) dari jurusan "
            f"{self.jurusan}, {self.universitas}. IPK saat ini: {self.ipk:.2f}"
        )

    # Method update IPK
    def update_ipk(self, ipk_baru):
        if 0.0 <= ipk_baru <= 4.0:
            self.ipk = ipk_baru
            return f"IPK {self.nama} berhasil diperbarui menjadi {self.ipk:.2f}"
        return "Nilai IPK tidak valid (harus berada di antara 0.0 - 4.0)."

    # Method penentuan predikat kelulusan
    def predikat_kelulusan(self):
        if self.ipk >= 3.5:
            return "Cum Laude"
        elif self.ipk >= 3.0:
            return "Sangat Memuaskan"
        elif self.ipk >= 2.5:
            return "Memuaskan"
        elif self.ipk >= 2.0:
            return "Lulus"
        else:
            return "Belum Lulus"


# Instansiasi 3 object mahasiswa dengan data berbeda
mhs1 = Mahasiswa("Ahmad Fauzi", "20240101", "Teknik Informatika", 3.78)
mhs2 = Mahasiswa("Putri Maharani", "20240102", "Sistem Informasi", 3.25)
mhs3 = Mahasiswa("Dimas Pratama", "20240103", "Teknik Elektro")  # IPK default 0.0

# Demonstrasi semua method
print("=== Perkenalan Diri & Predikat Awal ===")
for mhs in (mhs1, mhs2, mhs3):
    print(mhs.perkenalan_diri())
    print(f"Predikat Kelulusan: {mhs.predikat_kelulusan()}\n")

print("=== Demonstrasi Update IPK ===")
print(mhs3.update_ipk(2.75))
print(mhs3.perkenalan_diri())
print(f"Predikat Kelulusan baru: {mhs3.predikat_kelulusan()}\n")

print(mhs2.update_ipk(3.60))
print(f"Predikat Kelulusan baru {mhs2.nama}: {mhs2.predikat_kelulusan()}")