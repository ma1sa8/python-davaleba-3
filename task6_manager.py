class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def annual_salary(self):
        return self.salary * 12

    def __str__(self):
        return f"{self.__class__.__name__}: {self.name}, salary {self.salary}"

class Manager(Employee):
    def __init__(self, name, salary, bonus):
        super().__init__(name, salary)
        self.bonus = bonus
        self.team = []

    def annual_salary(self):
        return super().annual_salary() + self.bonus

    def add_to_team(self, employee):
        self.team.append(employee)

m = Manager("Sandro", 3000, 5000)
print(m.annual_salary())
print(m)


e = Employee("Ani", 1000)
assert e.annual_salary() == 12000
m = Manager("Sandro", 3000, 5000)
assert m.annual_salary() == 41000
assert str(m) == "Manager: Sandro, salary 3000", str(m)
assert m.team == []
m.add_to_team(e)
assert len(m.team) == 1 and m.team[0] is e
assert isinstance(m, Employee) and not isinstance(e, Manager)
print("ამოცანა 6: OK")
