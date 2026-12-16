'''
Struktur data di pandas:
    1. Series: Seperti Array. Dengann index yg bisa diatur. Seperti 1 row / column di excel
    2. Dataframe: Struktur data 2D seperti table excel. Terdiri dari kumpulan series yang memiliki indeks yg sama.
'''

import pandas as pd

## Series

# data_penjualan: dict = {
#         "januari": 150,
#         "februari": 200,
#         "maret": 120
#         }
# data_series = pd.Series(data_penjualan, name="Data Penjualan")
# print(data_series)

# nilai_konstan = pd.Series(5, index=["a", "b", "c"], name="Data Konstanta")
# print(nilai_konstan)

# temp: list[int] = [23, 25, 30, 35, 42]
# hari: list[str] = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat"]
# data_series = pd.Series(temp, index=hari, name="Laporan Suhu Harian Dalam Celcius")
# print(f"Index: {data_series.index}")
# print(f"Values: {data_series.values}")
# print(f"2 Baris pertama:\n{data_series.head(2)}")
# print(f"Nama Series: {data_series.name}")
# print(f"2 Baris terakhir:\n{data_series.tail(2)}")

## DataFrame
# data: dict = {
#         "nama": ["John", "Jane", "Doe", "Alpha"],
#         "usia": [23, 18, 30, 43],
#         "kota": ["Jakarta", "Bandung", "Medan", "Bali"],
#         "gaji": [7_000_000, 8_500_000, 2_000_000, 500_000]
# }
#
# dataframe = pd.DataFrame(data, index=["pegawai_pertama", "pegawai_kedua", "pegawai_ketiga", "pegawai_keempat"])
# print(dataframe)


data = [
        {"nama": "John", "usia": 23, "kota": "Jakarta", "gaji": 7_000_000},
        {"nama": "Jane", "usia": 18, "kota": "Medan", "gaji": 1_000_000},
        {"nama": "Doe", "usia": 20, "kota": "Medan", "gaji": 1_500_000},
        {"nama": "Alpha", "usia": 17, "kota": "Bali", "gaji": 5000_000},
]

dataframe = pd.DataFrame(data)
print(dataframe)
print()
print(dataframe.head(2))
print()
print(dataframe.tail(2))
print()
print(dataframe.info())
