class Car:
    def __init__(self, name: str, color: str, plat: str) -> None:
        self.name = name
        self.color = color
        self.plat = plat

mobil_1 = Car("BMW", "Black", "BK 2056 SA")
mobil_2 = Car("Lamborghini", "Red", "BK 2000 LB")

print(mobil_1.name)
print(mobil_2.name)
