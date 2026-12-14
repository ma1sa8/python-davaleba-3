import random

class MyList:
    number_of_elements = 20

    def __init__(self):
        self.data = []

    def fill(self, a, b):
        for _ in range(self.number_of_elements):
            self.data.append(random.randint(a, b))

    def average(self):
        return sum(self.data) / len(self.data)

    def odd(self):
        return [x for x in self.data if x % 2 == 1]

    def even(self):
        return [x for x in self.data if x % 2 == 0]

    def median(self):
        s = sorted(self.data)
        n = len(s)
        mid = n // 2
        if n % 2 == 1:
            return s[mid]
        return (s[mid - 1] + s[mid]) / 2

    def count_in_range(self, low, high):
        return sum(1 for x in self.data if low <= x <= high)

    def split_by_sign(self):
        negatives = [x for x in self.data if x < 0]
        non_negatives = [x for x in self.data if x >= 0]
        return (negatives, non_negatives)


l = MyList()
l.data = [5, -3, 8, 1, -2, 7, 4]
assert l.median() == 4
assert l.data == [5, -3, 8, 1, -2, 7, 4]
assert l.count_in_range(1, 5) == 3
assert l.split_by_sign() == ([-3, -2], [5, 8, 1, 7, 4])
l.data = [1, 2, 3, 4]
assert l.median() == 2.5
print("ამოცანა 2: OK")
