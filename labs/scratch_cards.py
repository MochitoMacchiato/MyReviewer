# Python Fundamentals: core syntax
# Python uses indentation to group code blocks. A colon starts an indented block.
# Use # for a one-line comment. Names are created by assignment; no declaration keyword is needed.

# 1. Variables, basic types, and assignment.

# -------------------------- Uncomment to run ---------------------------------------- #
# name = "Ada"            # str: text
# age = 17                 # int: whole number
# temperature = 21.5       # float: decimal number
# is_student = True        # bool: True or False
# missing_value = None     # NoneType: no value
# print(name, age, temperature, is_student, missing_value)

# ------------------------------------------------------------------------------------ #
# Output: Ada 17 21.5 True None
# = assigns a value to a name. == compares two values for equality.


# 2. Arithmetic, comparison, and Boolean operators form expressions.

# -------------------------- Uncomment to run ---------------------------------------- #
# total = 3 + 4 * 2
# is_even = total % 2 == 0
# allowed = total > 5 and not is_even
# print(total, is_even, allowed)

# ------------------------------------------------------------------------------------ #
# Output: 11 False True
# *, /, // (floor division), % (remainder), and ** (power) do arithmetic.
# Comparisons include ==, !=, <, <=, >, >=; Boolean operators include and, or, not.


# 3. if / elif / else choose a branch; indentation defines each branch's body.

# -------------------------- Uncomment to run ---------------------------------------- #
# score = 82
# if score >= 90:
#     grade = "A"
# elif score >= 80:
#     grade = "B"
# else:
#     grade = "below B"
# print(grade)

# ------------------------------------------------------------------------------------ #
# Output: B
# Conditions are checked from top to bottom; the first true branch runs.


# 4. Lists and dictionaries hold collections; indexing starts at zero.

# -------------------------- Uncomment to run ---------------------------------------- #
# colors = ["red", "blue", "green"]
# person = {"name": "Ada", "age": 17}
# print(colors[0], colors[-1], person["name"])

# ------------------------------------------------------------------------------------ #
# Output: red green Ada
# A list uses numeric indexes; a dictionary looks up values by key.


# 5. for loops iterate over items; range(stop) produces integers from 0 up to stop-1.

# -------------------------- Uncomment to run ---------------------------------------- #
# for number in range(3):
#     print(number)

# ------------------------------------------------------------------------------------ #
# Output: 0, then 1, then 2 (each on its own line).


# 6. while repeats as long as its condition is true.

# -------------------------- Uncomment to run ---------------------------------------- #
# count = 0
# while count < 3:
#     print(count)
#     count += 1

# ------------------------------------------------------------------------------------ #
# Output: 0, then 1, then 2 (each on its own line).
# Update the condition's values so the loop eventually stops.


# 7. def creates a function; return sends a result back to the caller.

# -------------------------- Uncomment to run ---------------------------------------- #
# def greet(name):
#     return f"Hello, {name}!"
#
# print(greet("Ada"))

# ------------------------------------------------------------------------------------ #
# Output: Hello, Ada!
# f-strings put an expression inside braces to format it into text.


# Concept Card: Mutability, identity, and shared references

# 1. Mutable default argument: the list is created once when the function is defined.

# -------------------------- Uncomment to run ---------------------------------------- #
# def add_tag_bug(tag, tags=[]):
#     tags.append(tag)
#     return tags

# print("Shared default:", add_tag_bug("a"), add_tag_bug("b"))
# ------------------------------------------------------------------------------------ #
# Output: Shared default: ['a', 'b'] ['a', 'b']


# 2. None sentinel: make a fresh list inside each call when none was provided.

# -------------------------- Uncomment to run ---------------------------------------- #
# def add_tag(tag, tags=None):
#     if tags is None:
#         tags = []
#     tags.append(tag)
#     return tags

# print("Fresh defaults:", add_tag("a"), add_tag("b"))
# ------------------------------------------------------------------------------------ #
# Output: Fresh defaults: ['a'] ['b']


# 3. Assignment creates another reference; slicing makes a shallow list copy.

# -------------------------- Uncomment to run ---------------------------------------- #
# a = [1, 2, 3]
# b = a
# b.append(4)
# c = a[:]
# print("Identity and equality:", a is b, a == c, a is c)
# ------------------------------------------------------------------------------------ #
# Output: Identity and equality: True True False
# 'is' checks whether references point to the same object; '==' checks equal values.


# 4. A shallow copy duplicates the outer list, but shares nested lists.

# -------------------------- Uncomment to run ---------------------------------------- #
# a = [[1, 2]]
# c = a.copy()
# c[0].append(3)
# print("Shallow copy, original:", a)
# print("Shallow copy, copy:", c)
# ------------------------------------------------------------------------------------ #
# Both print [[1, 2, 3]] because a[0] and c[0] refer to the same inner list.
# Use copy.deepcopy(a) when nested mutable objects also need to be copied.


# 5. Repeating a nested list repeats its reference, so both rows are the same object.

# # -------------------------- Uncomment to run ---------------------------------------- #
# x = [[0] * 2] * 2
# x[0][0] = 9
# print("Repeated rows:", x)
# ------------------------------------------------------------------------------------ #
# Output: Repeated rows: [[9, 0], [9, 0]]
# Visually, x[0] and x[1] both point to one shared inner list:
# x -> [ row reference --+ 
#       row reference ---+--> [9, 0] ]


# Use a comprehension to create a separate row on each iteration.
# -------------------------- Uncomment to run ---------------------------------------- #
# x = [[0] * 2 for _ in range(2)]
# x[0][0] = 9
# print("Independent rows:", x)
# ------------------------------------------------------------------------------------ #
# Output: Independent rows: [[9, 0], [0, 0]]


# 6. += on a list mutates that list in place, so aliases observe the change.
# -------------------------- Uncomment to run ---------------------------------------- #
# a = [1]
# b = a
# a += [2]
# print("List alias:", b)
# ------------------------------------------------------------------------------------ #
# Output: List alias: [1, 2]


# A tuple is immutable: += creates a new tuple and rebinds x; y stays on the old tuple.
# -------------------------- Uncomment to run ---------------------------------------- #
# x = (1,)
# y = x
# x += (2,)
# print("Tuple original:", y)
# print("Tuple after +=:", x)
# ------------------------------------------------------------------------------------ #
# Output: Tuple original: (1,)
# Output: Tuple after +=: (1, 2)


# A tuple cannot have its elements replaced, but a mutable item inside it can change.
# -------------------------- Uncomment to run ---------------------------------------- #
# t = ([1, 2],)
# t[0].append(3)
# print("Tuple containing a list:", t)
# ------------------------------------------------------------------------------------ #
# Output: Tuple containing a list: ([1, 2, 3],)


# 7. A mutable class attribute is shared by instances unless shadowed on each instance.

# -------------------------- Uncomment to run ---------------------------------------- #
# class SharedItems:
#     items = []


# first = SharedItems()
# second = SharedItems()
# first.items.append("shared")
# print("Shared class attribute:", second.items)
# ------------------------------------------------------------------------------------ #
# Output: Shared class attribute: ['shared']


# Initialize mutable instance data in __init__ to give each instance its own list.

# -------------------------- Uncomment to run ---------------------------------------- #
# class SeparateItems:
#     def __init__(self):
#         self.items = []


# first = SeparateItems()
# second = SeparateItems()
# first.items.append("first only")
# print("Separate instance attribute:", second.items)
# ------------------------------------------------------------------------------------ #
# Output: Separate instance attribute: []



# Concept Card: Functions, scope and closures

# 1. *args collects extra positional arguments; **kwargs collects extra keyword arguments.
# Parameters after the bare *args parameter are keyword-only (such as sep).

# -------------------------- Uncomment to run ---------------------------------------- #
# def log(level, *args, sep=" ", **kwargs):
#     print(level, sep.join(map(str, args)), kwargs)
#
# log("INFO", "a", "b", user="x")

# ------------------------------------------------------------------------------------ #
# Output: INFO a b {'user': 'x'}
# Binding: level = "INFO", args = ("a", "b"), sep = " ", kwargs = {"user": "x"}
# map(str, args) converts each item to text; sep.join(...) combines them with sep.


# 2. A closure remembers an enclosing variable; nonlocal allows rebinding it.
# Scope lookup follows LEGB: Local, Enclosing, Global, Built-in.

# -------------------------- Uncomment to run ---------------------------------------- #
# def make_counter():
#     n = 0
#
#     def inc():
#         nonlocal n
#         n += 1
#         return n
#
#     return inc
#
# c = make_counter()
# print(c(), c())

# ------------------------------------------------------------------------------------ #
# Output: 1 2
# make_counter returns inc. The returned function keeps n alive after make_counter ends.
# Each call updates that same enclosing n. nonlocal means rebind the enclosing n.


# 3. Lambdas in a loop look up the loop variable when called (late binding).

# -------------------------- Uncomment to run ---------------------------------------- #
# fs = [lambda: i for i in range(3)]
# print([f() for f in fs])

# ------------------------------------------------------------------------------------ #
# Output: [2, 2, 2]
# Each lambda looks up the same i after the loop, when i is 2.
# Visually: fs[0] --+
#           fs[1] --+--> i = 2
#           fs[2] --+


# Capture each iteration's value as a default argument to get 0, 1, 2 instead.
# -------------------------- Uncomment to run ---------------------------------------- #
# fs = [lambda i=i: i for i in range(3)]
# print([f() for f in fs])

# ------------------------------------------------------------------------------------ #
# Output: [0, 1, 2]
# The default value on each lambda is set when that lambda is created.



# Concept Card: Iterators, generators and comprehensions

# 1. A generator function yields one cleaned line at a time as the caller requests it.
# A file object is iterable, so the for loop streams through it line by line.

# -------------------------- Uncomment to run ---------------------------------------- #
# def read_lines(path):
#     with open(path) as f:
#         for line in f:
#             yield line.rstrip()
#
# for line in read_lines("notes.txt"):
#     print(line)

# ------------------------------------------------------------------------------------ #
# Each yield pauses the function and provides one line. The next request resumes it.
# The with block closes the file when iteration finishes.


# 2. A generator expression computes values lazily and is single-use.

# -------------------------- Uncomment to run ---------------------------------------- #
# gen = (x * x for x in range(5))
# print(list(gen), list(gen))

# ------------------------------------------------------------------------------------ #
# Output: [0, 1, 4, 9, 16] []
# The first list(...) consumes the generator; the second finds it exhausted.


# 3. iter(...) gets an iterator; next(...) requests and advances one item.

# -------------------------- Uncomment to run ---------------------------------------- #
# it = iter([1, 2])
# print(next(it), next(it))
# # next(it) now raises StopIteration because there are no items left.

# ------------------------------------------------------------------------------------ #
# Output: 1 2
# A for loop handles StopIteration automatically and ends normally.


# 4. Pass a generator expression directly to sum; extra parentheses aren't needed.

# -------------------------- Uncomment to run ---------------------------------------- #
# data = [1, 2, 3]
# total = sum(x * x for x in data)
# print(total)

# ------------------------------------------------------------------------------------ #
# Output: 14
# The generator produces 1, 4, 9 one at a time for sum to add.


# 5. Use a comprehension for a simple transform and filter; use a loop for layered logic.

# -------------------------- Uncomment to run ---------------------------------------- #
# numbers = [1, 2, 3, 4, 5]
# squares_of_evens = [n * n for n in numbers if n % 2 == 0]
# print(squares_of_evens)

# ------------------------------------------------------------------------------------ #
# Output: [4, 16]
# For multiple steps or nested conditions, a regular loop is often easier to read:
# results = []
# for row in rows:
#     for value in row:
#         if value > 0:
#             results.append(value * 2)


# 6. A for loop over a file object already reads the file one line at a time.

# -------------------------- Uncomment to run ---------------------------------------- #
# with open("notes.txt") as file:
#     for line in file:
#         print(line.rstrip())

# ------------------------------------------------------------------------------------ #
# The file isn't first loaded into a list; each line is handled as iteration advances.
# The with block closes the file after the loop.


# 7. Generators have no length or index and cannot be reused after exhaustion.

# -------------------------- Uncomment to run ---------------------------------------- #
# gen = (n * n for n in range(3))
# # len(gen) raises TypeError; gen[0] raises TypeError.
# print(list(gen))
# print(list(gen))

# ------------------------------------------------------------------------------------ #
# Output: [0, 1, 4]
# Output: []
# If values need indexing, a length, or repeated access, store them in a list instead.

# Concept Card: Decorators

# 1. A decorator takes a function and returns a wrapped function.
# @timed is shorthand for work = timed(work). wraps preserves the original metadata.

# -------------------------- Uncomment to run ---------------------------------------- #
# import functools
# import time
#
# def timed(fn):
#     @functools.wraps(fn)
#     def wrapper(*args, **kwargs):
#         start = time.perf_counter()
#         try:
#             return fn(*args, **kwargs)
#         finally:
#             elapsed = time.perf_counter() - start
#             print(f"{fn.__name__} took {elapsed:.4f}s")
#     return wrapper
#
# @timed
# def work(n):
#     return sum(range(n))
#
# work(10**6)

# ------------------------------------------------------------------------------------ #
# Output: work took <elapsed time>s (the duration varies by machine and run).
# timed receives work and returns wrapper; calling work(...) now calls that wrapper.
# wrapper records the start time, calls the original function, and returns its result.
# finally prints elapsed time even if the wrapped function raises an exception.
# This call does not print work's returned sum; it only prints the timing message.


# 2. A decorator with arguments has three layers: arguments, function, then wrapper.

# -------------------------- Uncomment to run ---------------------------------------- #
# def repeat(times):
#     def decorate(fn):
#         def wrapper(*args, **kwargs):
#             result = None
#             for _ in range(times):
#                 result = fn(*args, **kwargs)
#             return result
#         return wrapper
#     return decorate
#
# @repeat(3)
# def greet(name):
#     print(f"Hello, {name}!")
#
# greet("Sam")

# ------------------------------------------------------------------------------------ #
# repeat(3) receives the decorator argument; decorate receives greet; wrapper runs it.
# Output: Hello, Sam! (printed three times)


# 3. Stacked decorators apply from the bottom upward.

# -------------------------- Uncomment to run ---------------------------------------- #
# def first(fn):
#     def wrapper():
#         print("first before")
#         result = fn()
#         print("first after")
#         return result
#     return wrapper
#
# def second(fn):
#     def wrapper():
#         print("second before")
#         result = fn()
#         print("second after")
#         return result
#     return wrapper
#
# @first
# @second
# def work():
#     print("work")
#
# work()

# ------------------------------------------------------------------------------------ #
# The stack is equivalent to work = first(second(work)).
# Output: first before, second before, work, second after, first after.



# Concept Card: Exceptions and context managers

# 1. try/except/else/finally: else runs only when no exception occurs; finally always runs.

# -------------------------- Uncomment to run ---------------------------------------- #
# try:
#     value = int("12")
# except ValueError:
#     print("could not convert")
# else:
#     print("converted", value)
# finally:
#     print("cleanup runs either way")

# ------------------------------------------------------------------------------------ #
# Output: converted 12
# Output: cleanup runs either way


# 2. Catch a specific exception; raise a clearer exception and preserve its cause.

# -------------------------- Uncomment to run ---------------------------------------- #
# def read_count(text):
#     try:
#         return int(text)
#     except ValueError as err:
#         raise ValueError("count must be an integer") from err

# read_count("many")

# ------------------------------------------------------------------------------------ #
# The raised ValueError explains the problem; `from err` keeps the original cause.


# 3. EAFP: try the operation and handle the expected failure.
# This avoids checking first and then having the file state change before opening it.

# -------------------------- Uncomment to run ---------------------------------------- #
# try:
#     with open("notes.txt") as file:
#         contents = file.read()
# except FileNotFoundError:
#     contents = ""

# ------------------------------------------------------------------------------------ #
# If opening succeeds, read the file. If it is missing, handle that specific error.
# LBYL would check whether the path exists first, then open it; the state could change
# between the check and the open.


# 4. A context manager sets up resources on entry and cleans them up on exit.
# contextmanager adapts a generator: code before yield sets up; code after cleans up.

# -------------------------- Uncomment to run ---------------------------------------- #
# from contextlib import contextmanager
#
# @contextmanager
# def opened(path):
#     f = open(path)
#     try:
#         yield f
#     finally:
#         f.close()
#
# try:
#     with opened("missing.txt") as f:
#         pass
# except FileNotFoundError as e:
#     print("caught", e.filename)

# ------------------------------------------------------------------------------------ #
# Output: caught missing.txt
# `open` fails before yield, so the with-body never starts and there is no file to close.
# If opening succeeds, yield provides f to the with-body and finally closes it on exit,
# including when an exception occurs inside the body.



# Concept Card: OOP core: classes, encapsulation, inheritance vs composition, polymorphism

# 1. Composition: Tracker has a Notifier and delegates the sending work to it.
# This also uses duck typing: Tracker only needs an object with a send(...) method.

# -------------------------- Uncomment to run ---------------------------------------- #
# class Notifier:
#     def send(self, msg):
#         print("EMAIL", msg)
#
# class Tracker:
#     def __init__(self, notifier):
#         self._notifier = notifier
#
#     def open_incident(self, title):
#         self._notifier.send(f"opened {title}")
#
# Tracker(Notifier()).open_incident("db down")

# ------------------------------------------------------------------------------------ #
# Output: EMAIL opened db down
# Notifier is passed into Tracker, stored on the instance, and used by open_incident.
# The leading underscore in _notifier marks it as internal by Python convention.


# 2. @property exposes a computed value through attribute-style access.

# -------------------------- Uncomment to run ---------------------------------------- #
# class Temp:
#     def __init__(self, c):
#         self._c = c
#
#     @property
#     def f(self):
#         return self._c * 9 / 5 + 32
#
# print(Temp(100).f)

# ------------------------------------------------------------------------------------ #
# Output: 212.0
# Temp(100) stores Celsius in _c; reading .f runs the method and converts to Fahrenheit.
# The underscore signals an internal attribute by convention; it is not access control.
# This snippet demonstrates composition and a property, not inheritance or MRO.


# Concept Card: Dunder methods, dataclasses and type hints

# 1. @dataclass generates common dunder methods from annotated fields.
# frozen=True prevents reassigning Point fields after an instance is created.

# -------------------------- Uncomment to run ---------------------------------------- #
# from dataclasses import dataclass, field
#
# @dataclass(frozen=True)
# class Point:
#     x: int
#     y: int
#
# print(Point(1, 2) == Point(1, 2))

# ------------------------------------------------------------------------------------ #
# Output: True
# The dataclass supplies __init__, __repr__, and __eq__ based on x and y.
# The generated __eq__ compares field values; frozen blocks reassignment of fields.


# 2. field(default_factory=list) creates a new list for each Incident instance.
# Type hints document intended types; Python does not enforce them at runtime.

# -------------------------- Uncomment to run ---------------------------------------- #
# from dataclasses import dataclass, field
#
# @dataclass
# class Incident:
#     title: str
#     tags: list[str] = field(default_factory=list)
#     note: str | None = None
#
# print(Incident("db"))

# ------------------------------------------------------------------------------------ #
# Output: Incident(title='db', tags=[], note=None)
# default_factory avoids sharing one mutable default list between instances.
# str | None means note may contain a string or None; this hint is not runtime validation.


# Concept Card: SOLID and dependency injection

# SOLID principles, one line each:
# S: Single Responsibility — a class has one reason to change.
# O: Open/Closed — extend behavior without editing existing code.
# L: Liskov Substitution — a subclass should work wherever its parent is expected.
# I: Interface Segregation — prefer small, focused interfaces over one large one.
# D: Dependency Inversion — depend on abstractions, not concrete implementations.

# 1. Dependency injection: Service receives its repo instead of creating it itself.

# -------------------------- Uncomment to run ---------------------------------------- #
# class Service:
#     def __init__(self, repo):
#         self.repo = repo
#
# class FakeRepo:
#     def all(self):
#         return ["fake"]
#
# class RealRepo:
#     def all(self):
#         return ["real data"]  # Example result; a real repo might read from storage.
#
# print(Service(FakeRepo()).repo.all())
# print(Service(RealRepo()).repo.all())

# ------------------------------------------------------------------------------------ #
# Output: ['fake']
# Output: ['real data']
# FakeRepo() and RealRepo() create instances that are passed into Service.
# Service stores the provided instance as self.repo, then calls its all() method.
# Both repo types work because each supplies the behavior Service expects.
# This demonstrates DI and duck typing; there is no formal base class or interface here.

