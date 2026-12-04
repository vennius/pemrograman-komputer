from prettytable import PrettyTable

n = int(input("Masukkan jumlah siswa yang akan di-input datanya: "))

mahasiswa = []

for i in range(n):
    nim = input(f"Masukkan NIM mahasiswa ke-{i+1}\t: ")
    nama = input(f"Masukkan nama mahasiswa ke-{i+1}\t: ")
    nilai_otomasi = input(f"Masukkan nilai mata kuliah Otomasi\t: ")
    nilai_programming = input(f"Masukkan nilai mata kuliah Programming\t: ")
    nilai_leadership = input(f"Masukkan nilai mata kuliah Leadership\t: ")

    mahasiswa.append([nim, nama, "Otomasi", nilai_otomasi])
    mahasiswa.append([nim, nama, "Programming", nilai_programming])
    mahasiswa.append([nim, nama, "Leadership", nilai_leadership])

table = PrettyTable()
table.field_names = ["No", "NIM", "Nama", "Nama Matkul", "Nilai"]

for i in range(len(mahasiswa)):
    table.add_row([i + 1, *mahasiswa[i]])


print(table)
