class Stack:
    def __init__(self):
        self.items = []

    def push(self, x):
        self.items.append(x)

    def pop(self):
        if not self.items:
            raise IndexError("Stack is empty")
        return self.items.pop()

    def peek(self):
        if not self.items:
            raise IndexError("Stack is empty")
        return self.items[-1]

    def is_empty(self):
        return len(self.items) == 0

    def __len__(self):
        return len(self.items)


s = Stack()
assert s.is_empty() and len(s) == 0
s.push(1); s.push(2); s.push(3)
assert len(s) == 3 and s.peek() == 3 and len(s) == 3
assert s.pop() == 3 and s.pop() == 2
assert not s.is_empty()
assert s.pop() == 1
try:
    s.pop()
    raise AssertionError("ცარიელ სტეკზე pop() უნდა იძლეოდეს IndexError-ს")
except IndexError as e:
    assert str(e) == "Stack is empty", str(e)
try:
    s.peek()
    raise AssertionError("ცარიელ სტეკზე peek() უნდა იძლეოდეს IndexError-ს")
except IndexError:
    pass
print("ამოცანა 3: OK")
