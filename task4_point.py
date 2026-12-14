import math

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self):
        return f"Point({self.x}, {self.y})"

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

    def distance_from_origin(self):
        return math.sqrt(self.x ** 2 + self.y ** 2)

    def __ge__(self, other):
        return self.distance_from_origin() >= other.distance_from_origin()

    def __gt__(self, other):
        return self.distance_from_origin() > other.distance_from_origin()

    def __le__(self, other):
        return self.distance_from_origin() <= other.distance_from_origin()

    def __lt__(self, other):
        return self.distance_from_origin() < other.distance_from_origin()

pts = sorted([Point(3, 4), Point(0, 2), Point(1, 1)])
print([str(p) for p in pts])


a, b, c = Point(3, 4), Point(1, 1), Point(0, 5)
assert a.distance_from_origin() == 5.0
assert a > b and b < a and a >= b and b <= a
assert not (b > a) and not (a < b)
assert a >= c and a <= c
assert not (a > c) and not (a < c)
assert a != c
assert [str(p) for p in sorted([a, Point(0, 2), b])] == ["Point(1, 1)", "Point(0, 2)", "Point(3, 4)"]
print("ამოცანა 4: OK")
