class MyQueue:
    def __init__(self):
        self.in_stack = []
        self.out_stack = []

    def push(self, x):
        self.in_stack.append(x)

    def _refill(self):
        if not self.out_stack:                      # only when out is empty
            while self.in_stack:
                self.out_stack.append(self.in_stack.pop())

    def pop(self):
        self._refill()
        if not self.out_stack:
            raise IndexError("pop from empty MyQueue")
        return self.out_stack.pop()

    def peek(self):
        self._refill()
        if not self.out_stack:
            raise IndexError("peek from empty MyQueue")
        return self.out_stack[-1]

    def empty(self):
        return not self.in_stack and not self.out_stack


def check(label, got, expected):
    print("PASS" if got == expected else "FAIL", label, "got", got, "expected", expected)


def raises_index_error(fn):
    try:
        fn()
    except IndexError:
        return True
    return False


if __name__ == "__main__":
    q = MyQueue()
    q.push(1); q.push(2)
    check("A peek", q.peek(), 1)
    check("A pop", q.pop(), 1)
    check("A empty", q.empty(), False)
    check("A pop", q.pop(), 2)
    check("A empty", q.empty(), True)

    q = MyQueue()
    q.push(1); q.push(2)
    check("B pop", q.pop(), 1)
    q.push(3)
    check("B pop", q.pop(), 2)
    check("B pop", q.pop(), 3)

    q = MyQueue()
    for n in range(1, 6):
        q.push(n)
    for n in range(1, 6):
        check("C pop", q.pop(), n)

    q = MyQueue()
    q.push(1)
    check("D pop", q.pop(), 1)
    check("D empty", q.empty(), True)
    q.push(2)
    check("D peek", q.peek(), 2)

    q = MyQueue()
    check("E pop raises", raises_index_error(q.pop), True)
    check("E peek raises", raises_index_error(q.peek), True)