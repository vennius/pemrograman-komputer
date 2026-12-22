transaksi = [
    ("TR001", "A", 10, 5000),
    ("TR002", "B", 5, 10000),
    ("TR003", "A", 8, 5000),
    ("TR004", "C", 12, 7000),
    ("TR005", "B", 7, 10000),
    ("TR006", "D", 4, 15000),
]


def hitung_total_nilai(data):
    total = 0
    for _, _, jumlah, harga in data:
        total += jumlah * harga
    return total


def hitung_total_kuantitas(data, awal=0, akhir=None):
    if akhir is None:
        akhir = len(data)
    if akhir - awal == 0:          
        return 0
    if akhir - awal == 1:          
        return data[awal][2]
    tengah = (awal + akhir) // 2
    return (hitung_total_kuantitas(data, awal, tengah) +
            hitung_total_kuantitas(data, tengah, akhir))


class Queue:
    def __init__(self):
        self.items = []
        self.depan = 0             

    def enqueue(self, item):
        self.items.append(item)

    def is_empty(self):
        return self.depan >= len(self.items)

    def dequeue(self):
        if self.is_empty():
            return None
        item = self.items[self.depan]
        self.items[self.depan] = None
        self.depan += 1            
        return item

class Stack:
    def __init__(self, kapasitas=5):
        self.items = []
        self.kapasitas = kapasitas

    def push(self, item):
        if len(self.items) == self.kapasitas:
            self.items.pop(0)      
        self.items.append(item)

    def pop(self):
        return self.items.pop() if self.items else None

    def isi_dari_atas(self):
        return self.items[::-1]

antrean = Queue()
for t in transaksi:
    antrean.enqueue(t)

penjualan = {}                 
barang_unik = set()            
riwayat = Stack(5)

print("=== Proses Transaksi (urutan kedatangan) ===")
while not antrean.is_empty():
    t = antrean.dequeue()
    id_trx, kode, jumlah, harga = t
    nilai = jumlah * harga
    print(f"{id_trx} | Barang {kode} | {jumlah} x {harga} = {nilai}")

    penjualan[kode] = penjualan.get(kode, 0) + nilai
    barang_unik.add(kode)
    riwayat.push(t)

print("\nTotal nilai transaksi :", hitung_total_nilai(transaksi))
print("Total kuantitas barang:", hitung_total_kuantitas(transaksi))

print("\nTotal penjualan per barang:")
for kode, total in penjualan.items():
    print(f"  Barang {kode}: {total}")

print("\nKode barang unik:", sorted(barang_unik))

print("\n5 transaksi terakhir (terbaru di atas):")
for t in riwayat.isi_dari_atas():
    print(" ", t)


if penjualan:
    terbaik = max(penjualan, key=penjualan.get)
    print(f"\nPenjualan tertinggi: Barang {terbaik} ({penjualan[terbaik]})")


