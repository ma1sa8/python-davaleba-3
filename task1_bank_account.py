class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            return True
        return False

    def __str__(self):
        return f"{self.owner}: {self.balance} GEL"


a = BankAccount("Sandro", 100)
a.deposit(50.5)
assert a.balance == 150.5
assert a.withdraw(200) is False and a.balance == 150.5
assert a.withdraw(30) is True and a.balance == 120.5
assert str(a) == "Sandro: 120.5 GEL", str(a)
assert BankAccount("Ani").balance == 0
print("ამოცანა 1: OK")
