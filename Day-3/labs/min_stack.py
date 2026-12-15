class MinStack:
    def __init__(self):
        self.items = []

    def push(self, x):
        if not self.items or x < self.items[-1][1]:
            smallest = x
        else:
            smallest = self.items[-1][1]
        self.items.append((x, smallest))

    def pop(self):
        if not self.items:
            raise IndexError("pop from empty MinStack")
        return self.items.pop()[0]

    def top(self):
        if not self.items:
            raise IndexError("top from empty MinStack")
        return self.items[-1][0]

    def get_min(self):
        if not self.items:
            raise IndexError("get_min from empty MinStack")
        return self.items[-1][1]


def check(label, got, expected):
    print("PASS" if got == expected else "FAIL", label, "got", got, "expected", expected)


def raises_index_error(fn):
    try:
        fn()
    except IndexError:
        return True
    return False


if __name__ == "__main__":
    s = MinStack()
    s.push(-2); s.push(0); s.push(-3)
    check("A get_min", s.get_min(), -3)
    s.pop()
    check("A top", s.top(), 0)
    check("A get_min", s.get_min(), -2)

    s = MinStack()
    s.push(2); s.push(2); s.push(1)
    check("B get_min", s.get_min(), 1)
    s.pop()
    check("B get_min", s.get_min(), 2)
    s.pop()
    check("B get_min", s.get_min(), 2)
    s.pop()
    check("B empty get_min raises", raises_index_error(s.get_min), True)

    s = MinStack()
    s.push(5)
    check("C get_min", s.get_min(), 5)
    s.push(3)
    check("C get_min", s.get_min(), 3)
    s.push(3)
    s.pop()
    check("C get_min", s.get_min(), 3)
    s.pop()
    check("C get_min", s.get_min(), 5)

    s = MinStack()
    s.push(1); s.push(2); s.push(3)
    check("D get_min", s.get_min(), 1)
    s.pop(); s.pop()
    check("D get_min", s.get_min(), 1)