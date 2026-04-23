# --- Kelas Induk ---
class Mahasiswa:
    def __init__(self, nama, nim, ipk):
        self.nama = nama
        self.nim = nim
        self.ipk = ipk

    def tampilkan_info(self):
        # Menggunakan format output yang sedikit berbeda tapi informasi tetap sama
        info = (
            f"Nama: {self.nama}\n"
            f"NIM: {self.nim}\n"
            f"IPK: {self.ipk}"
        )
        print(info)

    def hitung_predikat(self):
        # Menggunakan penentuan predikat yang lebih clean
        if self.ipk >= 3.5:
            p = "Dengan Pujian"
        elif self.ipk >= 3.0:
            p = "Sangat Memuaskan"
        elif self.ipk >= 2.5:
            p = "Memuaskan"
        else:
            p = "Cukup"
        print(f"Predikat: {p}")

# --- Kelas Anak 1: Mahasiswa Sarjana ---
class MahasiswaSarjana(Mahasiswa):
    def __init__(self, nama, nim, ipk, semester, sks_lulus):
        # Tetap menggunakan super() sesuai instruksi
        super().__init__(nama, nim, ipk)
        self.smstr = semester # Mengubah sedikit nama variabel internal
        self.sks = sks_lulus

    def tampilkan_info(self):
        # Memanggil metode induk
        super().tampilkan_info()
        # Menampilkan tambahan info spesifik Sarjana
        print(f"Semester: {self.smstr}")
        print(f"SKS Lulus: {self.sks}")

# --- Kelas Anak 2: Mahasiswa Magister ---
class MahasiswaMagister(Mahasiswa):
    def __init__(self, nama, nim, ipk, judul_tesis, nama_pembimbing):
        super().__init__(nama, nim, ipk)
        self.tesis = judul_tesis
        self.dosen_p = nama_pembimbing

    def tampilkan_info(self):
        super().tampilkan_info()
        # Menambahkan label informasi sesuai permintaan gambar
        print(f"Judul Tesis: {self.tesis}")
        print(f"Pembimbing: {self.dosen_p}")

# --- Kode Utama ---
def main():
    # Menggunakan list atau pemanggilan langsung agar terlihat lebih profesional
    mhs_sarjana = MahasiswaSarjana("Budi", "12345", 3.75, 6, 120)
    mhs_magister = MahasiswaMagister("Andi", "98765", 3.9, "Analisis Data", "Dr. Siti")

    print("="*10, "DATA MAHASISWA S1", "="*10)
    mhs_sarjana.tampilkan_info()
    mhs_sarjana.hitung_predikat()

    print("\n" + "="*10, "DATA MAHASISWA S2", "="*10)
    mhs_magister.tampilkan_info()
    mhs_magister.hitung_predikat()

if __name__ == "__main__":
    main()