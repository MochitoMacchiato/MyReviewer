# Python fundamentals

## Basic syntax and variables

Python creates or updates a variable when you assign to it; there is no separate declaration statement. Indentation groups statements into blocks, and a colon introduces an indented block. Use `#` for a comment.

```python
name = "Ada"           # str: text
age = 17                # int: whole number
temperature = 21.5      # float: decimal number
is_student = True       # bool: True or False
missing_value = None    # NoneType: no value
```

`=` assigns a value; `==` compares values. Other common arithmetic operators are `+`, `-`, `*`, `/`, `//` (floor division), `%` (remainder), and `**` (power). Comparisons include `==`, `!=`, `<`, `<=`, `>`, and `>=`; combine conditions with `and`, `or`, and `not`.

```python
total = 3 + 4 * 2
is_even = total % 2 == 0
allowed = total > 5 and not is_even
print(total, is_even, allowed)  # 11 False True
```

## Strings and collections

Use quotes for strings. An f-string, prefixed with `f`, inserts values or expressions inside braces:

```python
name = "Ada"
print(f"Hello, {name}!")  # Hello, Ada!
```

Common collection types:

- **List:** ordered, changeable values, written with `[]`.
- **Tuple:** ordered, immutable values, written with commas, often inside `()`.
- **Dictionary:** key-value pairs, written with `{key: value}`.
- **Set:** unique values, written with `{value, ...}` (an empty set is `set()`).

Indexes start at zero; negative indexes count from the end. Lists and tuples use numeric indexes, while dictionaries use keys:

```python
colors = ["red", "blue", "green"]
person = {"name": "Ada", "age": 17}
print(colors[0], colors[-1], person["name"])  # red green Ada
```

## Control flow

Use `if`, `elif`, and `else` to choose a path. Conditions are checked in order; the first true branch runs.

```python
score = 82
if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
else:
    grade = "below B"
```

Use a `for` loop to go through items. `range(stop)` produces integers starting at zero and ending before `stop`:

```python
for number in range(3):
    print(number)  # 0, then 1, then 2
```

A `while` loop repeats while its condition is true. Make sure the loop changes something that eventually makes the condition false:

```python
count = 0
while count < 3:
    print(count)
    count += 1
```

## Functions

Use `def` to define a function. Parameters receive inputs, and `return` sends a result back to the caller. A function that reaches its end without `return` returns `None`.

```python
def greet(name):
    return f"Hello, {name}!"

print(greet("Ada"))  # Hello, Ada!
```

# Python: Mutability and shared references

## Names, identity, and equality

Assignment binds another name to the same object:

```python
a = [1, 2]
b = a
print(a is b)  # True: same object
print(a == b)  # True: same contents
```

- `is` checks object identity.
- `==` checks value equality.
- A slice such as `a[:]` makes a new outer list.

## Mutable default arguments

Default values are created once when the function is defined. Avoid mutable defaults such as `tags=[]` when each call should get its own list. Use the `None` sentinel pattern:

```python
def add_tag(tag, tags=None):
    if tags is None:
        tags = []
    tags.append(tag)
    return tags
```

A new list is made inside each call that omits `tags`.

## Shallow and deep copies

`list.copy()` and `a[:]` create shallow copies: the outer list is new, but nested objects are still shared.

```python
a = [[1, 2]]
c = a.copy()
c[0].append(3)
# a and c are both [[1, 2, 3]]
```

Use `copy.deepcopy(a)` when nested mutable objects also need independent copies.

### Repeating nested lists

List repetition repeats references to nested objects; it does not make independent copies of them:

```python
x = [[0] * 2] * 2
x[0][0] = 9
print(x)  # [[9, 0], [9, 0]]
```

Both outer-list entries refer to the same inner row:

```text
x -> [ row reference --+
      row reference ---+--> [9, 0] ]
```

Create each row separately with a comprehension:

```python
x = [[0] * 2 for _ in range(2)]
x[0][0] = 9
print(x)  # [[9, 0], [0, 0]]
```

## Mutability and augmented assignment

Lists are mutable. `a += [2]` updates the list in place, so other names pointing to that list see the change.

Tuples are immutable. `x += (2,)` creates a new tuple and rebinds `x`; other names still point to the original tuple.

A tuple can contain a mutable object, such as a list. The tuple's references cannot be reassigned, but the inner list can still be changed.

## Mutable class attributes

A mutable attribute assigned in the class body is shared through the class by its instances. For per-instance lists, initialize the list in `__init__`:

```python
class A:
    def __init__(self):
        self.items = []
```

# Python: Functions, scope, and closures

## Flexible function arguments

`*args` gathers extra positional arguments into a tuple. `**kwargs` gathers extra keyword arguments into a dictionary. Parameters after `*args` are keyword-only; in the example, `sep` can be passed only by name.

```python
def log(level, *args, sep=" ", **kwargs):
    print(level, sep.join(map(str, args)), kwargs)

log("INFO", "a", "b", user="x")
# INFO a b {'user': 'x'}
```

For this call, `level` is `"INFO"`, `args` is `("a", "b")`, `sep` is the default space, and `kwargs` is `{"user": "x"}`. `map(str, args)` converts each positional item to text; `sep.join(...)` joins those strings.

## Scope and closures

Python looks up names using LEGB: Local, Enclosing, Global, then Built-in. An inner function can keep using a variable from its enclosing function after the enclosing function returns; this remembered connection is a closure.

```python
def make_counter():
    n = 0

    def inc():
        nonlocal n
        n += 1
        return n

    return inc

c = make_counter()
print(c(), c())  # 1 2
```

`nonlocal n` tells `inc` to rebind the `n` from `make_counter`, so calls to `c` keep incrementing the same value. `global` similarly tells a function to rebind a name at module level.

## Lambda basics

A `lambda` is a short, anonymous function expression. Write `lambda parameters: expression`; when called, it evaluates that one expression and returns its value. It can take zero or more parameters, but its body must be a single expression, not a block of statements. Use `def` when the function needs multiple steps, a descriptive reusable name, or a docstring.

```python
double = lambda x: x * 2
add = lambda x, y: x + y
print(double(4), add(2, 3))  # 8 5
```

`lambda x: x * 2` is roughly equivalent to `def double(x): return x * 2`. Here, `x` is the parameter and `x * 2` is the returned expression. In a sorting key, `key=lambda item: item["name"]` means “for each item, use its `name` value as the sort value.” Lambdas are often useful for short callbacks passed to functions such as `sorted`, but a named `def` is clearer for complicated logic.

## Lambdas created in a loop

A lambda that refers to a loop variable looks up that variable when called. If all lambdas are called after the loop, they all see the final value:

```python
fs = [lambda: i for i in range(3)]
print([f() for f in fs])  # [2, 2, 2]
```

Each lambda refers to the same `i`, which is `2` when the calls happen. Capture each iteration's value as a default argument to get a separate saved value:

```python
fs = [lambda i=i: i for i in range(3)]
print([f() for f in fs])  # [0, 1, 2]
```

Each lambda's default is set when it is created.

# Python: Iterators, generators, and comprehensions

## Iterables and iterators

An iterable can provide an iterator with `iter(...)`. An iterator produces its next item with `next(...)`; when it has no items left, it raises `StopIteration`. A `for` loop handles that signal and stops normally.

```python
it = iter([1, 2])
print(next(it), next(it))  # 1 2
# next(it) would raise StopIteration
```

## Generator functions and file reading

A function containing `yield` is a generator function. Calling it returns a generator. Each `yield` provides one value and pauses the function until the next value is requested.

```python
def read_lines(path):
    with open(path) as f:
        for line in f:
            yield line.rstrip()
```

The file object is already iterable, so the `for` loop reads one line at a time instead of loading the whole file into a list. The `with` block closes the file when iteration finishes.

## Generator expressions and single use

A generator expression uses parentheses and a `for` clause. It produces values lazily and can be consumed only once:

```python
gen = (x * x for x in range(5))
print(list(gen), list(gen))  # [0, 1, 4, 9, 16] []
```

The first `list(gen)` consumes the values; the generator is exhausted, so the second call gets an empty list. Generators do not support `len()` or indexing. Store the values in a list if you need a length, an index, or repeated access.

Parentheses with a `for` clause indicate a generator expression, not a tuple. A tuple is written with comma-separated values, such as `(1, 4)`. A list comprehension uses square brackets, a set comprehension uses braces with one expression, and a dict comprehension uses braces with `key: value` pairs.

## Comprehensions and `sum`

Comprehensions eagerly build a list, set, or dictionary. They work well for simple transformations and filters; use a regular loop when nested steps or conditions become hard to read.

```python
numbers = [1, 2, 3, 4, 5]
squares_of_evens = [n * n for n in numbers if n % 2 == 0]
print(squares_of_evens)  # [4, 16]
```

A generator expression can be passed directly to `sum` without an extra pair of parentheses:

```python
data = [1, 2, 3]
total = sum(x * x for x in data)
print(total)  # 14
```

For more involved nested work, a loop can be clearer:

```python
results = []
for row in rows:
    for value in row:
        if value > 0:
            results.append(value * 2)
```

# Python: Decorators

## Basic decorator

A decorator takes a function and returns a function, often a wrapper that adds behavior before or after calling the original. Writing `@timed` above a function is shorthand for assigning the decorated function back to the same name: `work = timed(work)`.

```python
import functools
import time

def timed(fn):
    @functools.wraps(fn)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        try:
            return fn(*args, **kwargs)
        finally:
            elapsed = time.perf_counter() - start
            print(f"{fn.__name__} took {elapsed:.4f}s")
    return wrapper

@timed
def work(n):
    return sum(range(n))

work(10**6)
```

`wrapper` accepts and forwards any positional and keyword arguments. `perf_counter()` measures elapsed time. The `finally` block prints the duration even if the function raises an error. `functools.wraps(fn)` preserves metadata such as the original function's name and docstring. The call returns the sum, but the example doesn't print that return value; it prints only the timing message. The duration varies from run to run.

## Decorators with arguments

A decorator that takes its own arguments needs three layers: the outer function receives the decorator argument, the middle function receives the decorated function, and the inner wrapper runs when that function is called.

```python
def repeat(times):
    def decorate(fn):
        def wrapper(*args, **kwargs):
            result = None
            for _ in range(times):
                result = fn(*args, **kwargs)
            return result
        return wrapper
    return decorate

@repeat(3)
def greet(name):
    print(f"Hello, {name}!")

greet("Sam")  # prints Hello, Sam! three times
```

## Stacked decorators

Decorators apply from the bottom upward. In this example, `second` decorates `work` first, then `first` decorates that result:

```python
@first
@second
def work():
    ...
```

This is equivalent to `work = first(second(work))`. The outer (`first`) wrapper runs before the inner (`second`) wrapper, then the calls unwind in reverse order.

# Python: Exceptions and context managers

## Exception handling flow

`except` handles a matching exception. `else` runs only if the `try` block completed without an exception. `finally` runs whether the `try` block succeeded or failed, so it is useful for cleanup.

```python
try:
    value = int("12")
except ValueError:
    print("could not convert")
else:
    print("converted", value)
finally:
    print("cleanup runs either way")
```

This prints `converted 12`, then `cleanup runs either way`. Catch specific exceptions, such as `ValueError`, so unrelated errors are not hidden.

## Keep the cause when raising a clearer error

Use `raise ... from err` to add a useful message while preserving the original exception as the cause:

```python
def read_count(text):
    try:
        return int(text)
    except ValueError as err:
        raise ValueError("count must be an integer") from err
```

## EAFP and LBYL

EAFP means try the operation and handle a specific failure. LBYL means check first, then act. EAFP often avoids a check-then-act gap where the situation changes after the check.

```python
try:
    with open("notes.txt") as file:
        contents = file.read()
except FileNotFoundError:
    contents = ""
```

This attempts to open the file and handles the missing-file case directly.

## Context managers

A context manager supports `with`: it sets up a resource on entry and cleans it up on exit, including when the body raises an exception. `@contextmanager` turns a generator into a context manager: setup goes before its single `yield`, and cleanup goes in `finally` after it.

```python
from contextlib import contextmanager

@contextmanager
def opened(path):
    f = open(path)
    try:
        yield f
    finally:
        f.close()

try:
    with opened("missing.txt") as f:
        pass
except FileNotFoundError as e:
    print("caught", e.filename)
```

This prints `caught missing.txt`. Opening fails before `yield`, so the `with` body never starts and there is no opened file to close. When opening succeeds, `yield` supplies the file to the body, and `finally` closes it on exit.

# Python: OOP core

## Classes, instances, and attributes

A class bundles data and behavior. `self` refers to the current instance. An attribute assigned on `self` is per instance; an attribute defined in the class body is shared through the class unless an instance overrides it.

## Encapsulation and properties

Python uses naming conventions rather than strict private access. A leading underscore, as in `_notifier` or `_c`, signals that an attribute is intended for internal use. A double leading underscore triggers name mangling, which renames the attribute to reduce accidental clashes; it is not true privacy. `@property` lets a method be read like an attribute, which is useful for computed or validated values.

```python
class Temp:
    def __init__(self, c):
        self._c = c

    @property
    def f(self):
        return self._c * 9 / 5 + 32

print(Temp(100).f)  # 212.0
```

`Temp(100)` stores 100 degrees Celsius. Accessing `.f` calls the property method and computes Fahrenheit, giving `212.0`.

## Composition and duck typing

Composition means “has-a”: an object stores another object and delegates work to it. In the example, `Tracker` has a notifier and calls its `send` method:

```python
class Notifier:
    def send(self, msg):
        print("EMAIL", msg)

class Tracker:
    def __init__(self, notifier):
        self._notifier = notifier

    def open_incident(self, title):
        self._notifier.send(f"opened {title}")

Tracker(Notifier()).open_incident("db down")
# EMAIL opened db down
```

This is also an example of duck typing: `Tracker` can work with any object that provides a compatible `send` method. The object does not need to inherit from `Notifier`.

## Inheritance and polymorphism

Inheritance represents an “is-a” relationship, for example `class B(A)`. A subclass can reuse or override parent behavior; `super()` calls the next implementation in the method resolution order (MRO). The MRO determines where Python searches for a method, including in multiple inheritance.

Polymorphism means different object types can respond to the same method call. Duck typing lets Python code use that shared behavior without requiring the types to share a base class. The `Notifier`/`Tracker` example uses duck typing, but does not demonstrate inheritance or MRO.

# Python: Dunder methods, dataclasses, and type hints

## Dunder methods

Dunder methods have names that begin and end with double underscores. They let a class work with Python syntax and built-in operations. Python often calls them for you:

- `__init__` initializes a new instance.
- `__repr__` provides a developer-focused representation; `__str__` provides user-facing text.
- `__eq__` defines equality; `__len__` defines the result of `len(obj)`.
- `__getitem__` defines indexed access such as `obj[key]`.
- `__enter__` and `__exit__` let an object manage setup and cleanup in a `with` statement.

## Dataclasses

`@dataclass` uses annotated fields to generate common methods, including `__init__`, `__repr__`, and `__eq__`:

```python
from dataclasses import dataclass, field

@dataclass(frozen=True)
class Point:
    x: int
    y: int

@dataclass
class Incident:
    title: str
    tags: list[str] = field(default_factory=list)
    note: str | None = None

print(Incident("db"))
# Incident(title='db', tags=[], note=None)
print(Point(1, 2) == Point(1, 2))
# True
```

`frozen=True` prevents assigning new values to a `Point`'s fields. It does not deeply freeze mutable objects stored in fields. `field(default_factory=list)` calls `list()` for each `Incident`, giving each instance its own list instead of sharing one default list. `order=True` can additionally generate comparison methods based on field order.

## Type hints

Hints such as `int`, `list[str]`, and `str | None` document expected values for readers and tools. Python does not enforce them automatically at runtime; assigning a value of another type is still possible unless code or a separate checking tool validates it.

# Python: SOLID and dependency injection

## SOLID in one line each

- **Single Responsibility:** a class has one reason to change.
- **Open/Closed:** extend behavior without editing existing code.
- **Liskov Substitution:** a subclass should work wherever its parent is expected.
- **Interface Segregation:** prefer small, focused interfaces over one large interface.
- **Dependency Inversion:** depend on abstractions rather than concrete implementations.

## Dependency injection

Dependency injection (DI) means passing a dependency into an object, often through its constructor, instead of creating the dependency inside that object. This makes it easier to swap implementations, such as using a fake repository in a test and a real repository in an application.

```python
class Service:
    def __init__(self, repo):
        self.repo = repo

class FakeRepo:
    def all(self):
        return ["fake"]

class RealRepo:
    def all(self):
        return ["real data"]  # Example result; a real repo might read from storage.

print(Service(FakeRepo()).repo.all())
print(Service(RealRepo()).repo.all())
```

Output:

```text
['fake']
['real data']
```

Each repository instance is passed to `Service` and stored as `self.repo`. `Service` can use either one because both provide the `all()` method it needs. This demonstrates DI and duck typing. It suggests dependency inversion, though it does not define a formal interface or base class.


