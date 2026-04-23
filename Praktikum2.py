# --- Kelas Induk ---
class Person:
    def __init__(self, nama, usia):
        print(f"(Memanggil __init__ Person untuk '{nama}')")
        self.nama = nama
        self.usia = usia

    def perkenalkan_diri(self):
        print(f"Halo, nama saya {self.nama}, usia saya {self.usia} tahun.")

# --- Kelas Anak (mewarisi dari Person) ---
class Student(Person):
    def __init__(self, nama, usia, student_id, jurusan):
        print(f"(Memanggil __init__ Student untuk '{nama}')")
        # Memanggil __init__ dari kelas Person untuk inisialisasi nama dan usia
        super().__init__(nama, usia)

        # Menambahkan atribut khusus Student
        self.student_id = student_id
        self.jurusan = jurusan
        print(f"(Inisialisasi atribut Student selesai untuk '{nama}')")

    def info_akademik(self):
        print(f"ID Mahasiswa: {self.student_id}")
        print(f"Jurusan: {self.jurusan}")

    # Override perkenalkan_diri untuk menambahkan info student
    def perkenalkan_diri(self):
        super().perkenalkan_diri()  # Panggil versi Person
        print(f"Saya adalah mahasiswa dengan ID {self.student_id}, jurusan {self.jurusan}.")

# --- Kode Utama ---
if __name__ == "__main__":
    # Membuat objek Person
    dosen = Person("Pak Anton", 45)
    print("-" * 20)
    dosen.perkenalkan_diri()
    print("\n" + "=" * 30 + "\n")

    # Membuat objek Student
    mahasiswa = Student("Dewi", 20, "MHS001", "Teknik Komputer")
    print("-" * 20)

    # Panggil versi override di Student
    mahasiswa.perkenalkan_diri()
    print("-" * 20)

    # Panggil metode khusus Student
    mahasiswa.info_akademik()

    # Cek atribut yang diwarisi
    print(f"\nUsia mahasiswa {mahasiswa.nama}: {mahasiswa.usia}") # usia diwarisi dari Person