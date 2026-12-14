class Animal:
    def __init__(self, species):
        self.species = species

class CanFly:
    def __init__(self, speed):
        self.speed = speed

    def fly(self):
        return f"flying at {self.speed} km/h"

class CanSwim:
    def __init__(self, depth):
        self.depth = depth

    def swim(self):
        return f"swimming at depth {self.depth} m"

class Duck(Animal, CanFly, CanSwim):
    def __init__(self, speed, depth):
        Animal.__init__(self, "Duck")
        CanFly.__init__(self, speed)
        CanSwim.__init__(self, depth)

    def speak(self):
        return "kva kva"

class Penguin(Animal, CanSwim):
    def __init__(self, depth):
        Animal.__init__(self, "Penguin")
        CanSwim.__init__(self, depth)

    def speak(self):
        return "..."

def abilities(animal):
    result = []
    if isinstance(animal, CanFly):
        result.append(animal.fly())
    if isinstance(animal, CanSwim):
        result.append(animal.swim())
    return result


d = Duck(35, 4)
assert (d.species, d.speed, d.depth) == ("Duck", 35, 4)
assert d.fly() == "flying at 35 km/h" and d.swim() == "swimming at depth 4 m"
assert d.speak() == "kva kva"
p = Penguin(50)
assert (p.species, p.depth) == ("Penguin", 50)
assert p.speak() == "..." and not hasattr(p, "fly")
assert abilities(d) == ["flying at 35 km/h", "swimming at depth 4 m"]
assert abilities(p) == ["swimming at depth 50 m"]
assert isinstance(d, CanFly) and not isinstance(p, CanFly)
print("ამოცანა 8: OK")
