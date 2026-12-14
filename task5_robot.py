class Robot:
    count = 0

    def __init__(self, name):
        self.name = name
        Robot.count += 1
        print(f"Robot {self.name} created")

    def __del__(self):
        Robot.count -= 1
        print(f"Robot {self.name} deleted")

r1 = Robot("R1")
r2 = Robot("R2")
alias = r2
del r1
print(Robot.count)
del r2
print(Robot.count)
del alias
print(Robot.count)


base = Robot.count
a = Robot("A"); b = Robot("B")
assert Robot.count == base + 2
alias = b
del a
assert Robot.count == base + 1
del b
assert Robot.count == base + 1
del alias
assert Robot.count == base
print("ამოცანა 5: OK")
