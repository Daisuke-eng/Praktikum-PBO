class Kendaraan:
    # Class attribute (dimiliki bersama oleh semua object Kendaraan)
    bahan_bakar = "Bensin"

    # Constructor untuk inisialisasi instance attributes
    def __init__(self, merk, warna, tahun):
        self.merk = merk
        self.warna = warna
        self.tahun = tahun

    def info_kendaraan(self):
        return f"Kendaraan {self.merk} warna {self.warna} tahun {self.tahun} (Bahan bakar: {self.bahan_bakar})"


# Instansiasi object
mobil1 = Kendaraan("Toyota Avanza", "Hitam", 2022)
mobil2 = Kendaraan("Honda Civic", "Putih", 2024)

# 1. Akses Instance Attribute (berbeda untuk setiap object)
print("=== Akses Instance Attribute ===")
print(f"Mobil 1: {mobil1.merk}, Warna: {mobil1.warna}, Tahun: {mobil1.tahun}")
print(f"Mobil 2: {mobil2.merk}, Warna: {mobil2.warna}, Tahun: {mobil2.tahun}")

# 2. Akses Class Attribute (bisa lewat nama class maupun object)
print("\n=== Akses Class Attribute ===")
print(f"Akses lewat class  : {Kendaraan.bahan_bakar}")
print(f"Akses lewat mobil1 : {mobil1.bahan_bakar}")
print(f"Akses lewat mobil2 : {mobil2.bahan_bakar}")

# 3. Demonstrasi perubahan Class Attribute vs Instance Attribute
Kendaraan.bahan_bakar = "Pertamax"
print("\n=== Setelah Class Attribute Diubah Menjadi 'Pertamax' ===")
print(mobil1.info_kendaraan())
print(mobil2.info_kendaraan())