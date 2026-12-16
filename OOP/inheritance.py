class Hewan:
    def __init__(self, nama: str) -> None:
        self.nama = nama

    def makan(self):
        print(f"{self.nama} sedang makan.")

class Kucing(Hewan):
    def __init__(self, nama: str, warna: str) -> None:
        super().__init__(nama)
        self.warna: str = warna

    def mengeong(self) -> None:
        print(f"{self.nama} mengeong.")

    def get_warna(self) -> None:
        print(f"{self.nama} berwarna {self.warna}")

kucing_1 = Kucing("Garfield", "Orange")

kucing_1.get_warna()
