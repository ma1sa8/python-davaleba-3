import math

class Component:
    def __init__(self, value):
        self.value = value

    def impedance(self, f):
        raise NotImplementedError("impedance() უნდა დაწეროს მემკვიდრე კლასმა")

class Resistor(Component):
    def impedance(self, f):
        return self.value

class Inductor(Component):
    def impedance(self, f):
        return 1j * 2 * math.pi * f * self.value

class Capacitor(Component):
    def impedance(self, f):
        return 1 / (1j * 2 * math.pi * f * self.value)

def series_impedance(components, f):
    return sum((comp.impedance(f) for comp in components), 0j)


R, L, C = Resistor(100), Inductor(0.01), Capacitor(1e-6)
assert R.impedance(1000) == 100
assert abs(L.impedance(1000) - 1j * 2 * math.pi * 1000 * 0.01) < 1e-9
assert abs(C.impedance(1000) - 1 / (1j * 2 * math.pi * 1000 * 1e-6)) < 1e-9
assert round(abs(series_impedance([R, C], 1000)), 2) == 187.96
f0 = 1 / (2 * math.pi * math.sqrt(0.01 * 1e-6))
assert abs(abs(series_impedance([R, L, C], f0)) - 100) < 1e-6
try:
    Component(5).impedance(50)
    raise AssertionError("ბაზურმა impedance()-მ NotImplementedError უნდა გამოიწვიოს")
except NotImplementedError:
    pass
assert all(isinstance(x, Component) for x in (R, L, C))
print("ამოცანა 7: OK")
