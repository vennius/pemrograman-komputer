class Account:
    def __init__(self, balance: int) -> None:
        self.__balance: int = balance 

    def __str__(self) -> str:
        return f"Account balance: {self.balance}"

    def __eq__(self, other) -> bool:
        return self.balance == other.balance


    def __add__(self, other: Account) -> int:
        return self.balance + other.balance

    @property
    def balance(self) -> int:
        return self.__balance

    @balance.setter
    def balance(self, value: int) -> None:
        if value < 0: return
        self.__balance += value



rekening = Account(10000)
rekening_2 = Account(10000)

rekening.balance = 10000
rekening_2.balance = 10000

print(rekening + rekening_2)
print(rekening == rekening_2)
print(rekening.balance)
print(rekening)
