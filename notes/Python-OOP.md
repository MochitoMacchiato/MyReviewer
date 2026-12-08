# Python and OOP, 2026-12-08

## Summary

This review covers Python syntax and the core ideas used in the cards and log parser lab:

- Names refer to objects. Assignment can create aliases; mutability determines whether changes affect a shared object.
- Functions can accept flexible arguments, close over enclosing variables, yield values, and be wrapped by decorators.
- Iterables provide iterators; generators produce values lazily and are consumed as you iterate.
- Exceptions, `with`, and context managers make failures and cleanup explicit.
- Classes bundle data and behavior. Composition, properties, dunder methods, dataclasses, and type hints make objects easier to use.
- SOLID is a set of design principles. Dependency injection is a practical way to pass collaborators into an object.

## Analogy

- **Names and objects:** a variable name is like a label pointing to an object. Assigning `b = a` puts a second label on the same object; it does not copy it.
- **Shallow copy:** like copying a folder's list of shortcuts but leaving the shortcuts pointing to the same nested folders.
- **Generator:** like a faucet that provides the next item only when requested. Once it has run dry, that generator object is exhausted.
- **Closure:** like a function carrying a small saved environment with it after its outer function has returned.
- **Decorator:** like a wrapper around a tool that adds timing or logging while still calling the original tool.
- **Context manager:** like borrowing a resource with an automatic return/cleanup step when leaving a block.
- **Dependency injection:** like handing a worker the tool it needs instead of making the worker build a particular tool itself.

## Problem it solves and where it's used

- **Fundamental syntax:** assignments bind names; expressions calculate values; indentation and colons form blocks. Use `if / elif / else` to branch, `for` to iterate, `while` to repeat while a condition holds, and `def` to define a function.
- **Mutability and aliases:** explains why changing a list through one name can be seen through another. This matters for function defaults, nested collections, class attributes, and APIs that share data.
- **Functions, scope, and closures:** `*args` and `**kwargs` support flexible call signatures; keyword-only parameters make calls clearer. Closures support counters and callbacks that keep state.
- **Iterators and generators:** stream large files or computed sequences without building a full list. The log parser's `stream_lines` yields one line at a time.
- **Comprehensions:** make small transforms and filters concise. Use a regular loop when nested steps become hard to read.
- **Decorators:** add reusable behavior such as timing, logging, or access checks around function calls.
- **Exceptions and context managers:** handle expected failures and reliably release resources such as files, including when an error occurs.
- **OOP:** organize state and behavior. Use composition for “has-a” relationships; inheritance models “is-a” relationships. Properties expose computed or validated values.
- **Dunders, dataclasses, and hints:** let custom objects work naturally with Python operations, reduce boilerplate for data containers, and document intended types.
- **SOLID and dependency injection:** help keep responsibilities focused and collaborators replaceable. DI is useful for swapping real and fake repositories, especially in tests.

## Gotchas

### Mutability, identity, and defaults

- A default expression is evaluated once when the `def` statement runs. For a per-call list, use `None` and create `[]` inside the function.
- `b = a` aliases the same object. `a == b` checks value equality; `a is b` checks identity. Use `is None` for the `None` singleton; use `==` for ordinary value comparisons.
- `list.copy()` and `a[:]` are shallow copies. Nested mutable objects remain shared; use `copy.deepcopy` when nested objects also need independent copies.
- `[[0] * 2] * 2` repeats a reference to one inner row. Prefer `[[0] * 2 for _ in range(2)]` for independent rows.
- `+=` mutates a list in place, but for a tuple it creates a new tuple and rebinds the name.
- A tuple cannot have its elements reassigned, but a mutable object inside it, such as a list, can still change.
- A mutable class attribute such as `items = []` is shared via the class. Put per-instance mutable state in `__init__`.

### Functions, scope, and comprehensions

- A closure refers to enclosing variables (cells), not a frozen snapshot of their values. Thus `[lambda: i for i in range(3)]` returns `[2, 2, 2]` when called after the loop. Capture each value with `lambda i=i: i`.
- Assigning to a name anywhere in a function makes it local throughout that function unless declared `global` or `nonlocal`; reading it before assignment can raise `UnboundLocalError`.
- Typical parameter ordering is positional/normal parameters, then `*args`, then keyword-only parameters, then `**kwargs`. Parameters after `*args` are keyword-only.
- In a comprehension, a trailing `if condition` filters items. An expression like `x if condition else y` before `for` chooses a value for every item.
- Prefer a loop when comprehension nesting or conditions become difficult to follow.

### Iterators and generators

- An iterable can provide an iterator. `iter(obj)` gets an iterator; `next(it)` requests an item. Exhaustion is signaled by `StopIteration`, which a `for` loop handles automatically.
- A generator function does not run its body when called; it starts when iteration requests a value. In `stream_lines(path)`, opening the file happens when the generator is first advanced.
- A generator object is single-use. Once exhausted, it stays exhausted; call the generator function again to get a fresh generator.
- Generators do not support `len()` or indexing. Convert to a list only if you need stored values, repeated access, or a length.
- A file object is already an iterable that reads lines as you iterate; you usually do not need to call `readlines()`.
- `sum(x * x for x in data)` accepts a generator expression directly, without another pair of parentheses.

### Decorators

- `@deco` applies `deco` to the function; `@deco()` calls a decorator factory first. They are different forms.
- A decorator is applied when the decorated `def` executes; afterwards the function name refers to the returned wrapper.
- Use `functools.wraps` to preserve metadata such as `__name__` and the docstring.
- Return the wrapped function's result. Otherwise the decorated function may silently return `None`.
- For work after a successful call, save `result = fn(...)`, do the after-step, then `return result`. Use `try/finally` if cleanup or timing must happen even when the wrapped function raises. Do not call the function twice.
- A parameterized decorator needs three layers: a factory for decorator arguments, a decorator that accepts the function, and a wrapper.
- Stacked decorators apply bottom-up: `@first` over `@second` means `work = first(second(work))`.

### Exceptions and context managers

- Catch specific exceptions. A bare `except:` catches even `KeyboardInterrupt` and `SystemExit`; a broad handler can hide errors.
- Put specific handlers before broader handlers, or the broad one can make later specific handlers unreachable.
- `else` runs only when the `try` block has no exception. `finally` runs on normal exit, exceptions, and returns from `try`; use it for cleanup.
- If adding context to an error, use `raise NewError(...) from err` to preserve its cause, or bare `raise` to re-raise the same error.
- `with` calls a context manager's `__enter__`, binds its result after `as`, then calls `__exit__` on exit. If `__exit__` returns truthy, it suppresses the exception; otherwise the exception continues.
- A `@contextmanager` generator must yield exactly once. The yielded object is the value bound by `as`. Common shape: setup, `try: yield value`, `finally: cleanup`.
- Put setup that can fail before the cleanup `try`, so cleanup does not refer to a resource that was never assigned. Keep `except` blocks away from the yielded body unless you intend to catch errors raised by the caller's `with` block.
- `closed` is a property; `close()` is a method. `try/finally` without `except` is valid and common.

### OOP, dataclasses, and types

- Python does not enforce private attributes. `_x` is a convention; `__x` triggers name mangling to reduce accidental clashes, not to provide security.
- Call `super().__init__()` when a subclass needs its parent's initializer. In multiple inheritance, lookup follows the MRO; inspect it with `Class.__mro__`.
- Use composition when an object has another object and delegates work; use inheritance for a true “is-a” relationship.
- A read-only property can omit a setter. A frozen dataclass blocks ordinary field assignment, but it does not deeply freeze mutable objects held in fields.
- Use `field(default_factory=list)` for a dataclass list field. Dataclasses reject a direct mutable default such as `tags: list = []`.
- Dataclass fields with defaults must follow fields without defaults.
- Defining `__eq__` without a compatible `__hash__` usually makes instances unhashable. Do not assume an object can be used as a dict key.
- Type hints document intent for readers and tools; Python does not enforce them at runtime. A validation library such as Pydantic can perform runtime validation when configured to do so.

### SOLID and dependency injection

- Avoid injecting dependencies through globals or hidden singletons; that makes dependencies harder to see and replace.
- SOLID is guidance, not a requirement to create an abstraction for every class. Needless layers can make simple code harder to understand.
- DI is a technique: pass a dependency in. Dependency Inversion is a design principle: high-level code should depend on stable abstractions. They are related, but not the same thing.

### Strings, parsing, syntax, and testing from the log parser lab

- `strip()` and `rstrip()` remove characters at string ends; they do not split words in the middle. Splitting is a separate operation.
- `split()` without arguments splits on runs of whitespace. `split(" ", maxsplit=3)` splits on literal spaces at most three times, leaving the message remainder together. Choose based on the input format.
- Dictionary keys must match exactly, including case: `"ERROR"` and `"error"` differ.
- In a multi-line dictionary literal, put a comma after each entry except that the final comma is optional. Missing a required comma is a `SyntaxError`.
- A function call that returns a value displays nothing in a script unless you print, log, or assert on that value.
- To test that an operation raises, call it inside `try/except`, set a flag in the handler, and assert the flag (or use a testing framework's exception assertion).
- The lab's `parse_line` returns `None` for malformed input or unsupported levels; `summarize` counts those lines as skipped.
- The lab's `timed` decorator returns the wrapped result and uses `wraps`, so `summarize.__name__` remains `"summarize"`.
- `stream_lines` is lazy and single-use. Its context manager closes the file after exhaustion or an error; tests check both normal and exceptional exits.

### PowerShell reference

See `powershell-cheatsheet.md` for PowerShell-specific notes. In particular, `curl` may be an alias for `Invoke-WebRequest` (use `curl.exe` for curl), Windows PowerShell 5.1's `>` may write UTF-16, and `Remove-Item` should be previewed with `-WhatIf` when unsure.

## Complexity or trade-offs

- **Lists vs generators:** a list stores all results and supports `len()`, indexing, and repeated passes; it uses memory proportional to the result count. A generator produces values on demand and often uses much less memory, but it is one-pass and has no index or length.
- **Streaming files:** the lab's `stream_lines` keeps memory roughly proportional to the current line and summary counts, rather than the whole file. A very long single line still takes memory proportional to that line.
- **Copies:** shallow copies are fast and copy only the outer container; nested objects remain shared. Deep copies traverse nested objects, use more time and memory, and may not suit every custom object.
- **Comprehensions:** concise for straightforward transforms and filters; loops are clearer for nested or multi-step logic.
- **Decorators:** centralize reusable behavior but add a wrapper layer and can complicate debugging if metadata is not preserved.
- **Inheritance:** supports reuse but creates coupling between parent and child classes; composition often makes swapping behavior easier.
- **Type hints:** document intent and help editors/static checkers, but do not enforce types automatically; explicit runtime validation adds work but can catch bad external data.

## Interview questions with my answers

### Mutability, slicing, and default arguments

1. **What does an aliasing or repeated-row snippet print?**  
   If `b = a`, both names refer to the same list. With `x = [[0] * 2] * 2`, both rows refer to the same inner list; after `x[0][0] = 9`, output is `[[9, 0], [9, 0]]`. A comprehension creates separate rows.

2. **Why is `def f(x=[])` risky, and what is the fix?**  
   The default list is created once when the function is defined and reused by calls that omit `x`. Use `def f(x=None):`, then create `x = []` inside when `x is None`.

3. **Shallow copy vs deep copy?**  
   A shallow copy creates a new outer container but shares nested objects. `copy.deepcopy` recursively copies nested data (subject to custom object behavior).

4. **`is` vs `==`?**  
   `is` tests whether two names refer to the same object; `==` tests value equality. Use `is None` for the `None` singleton.

### Functions, scope, and closures

5. **Write a counter without a class.**  
   Define `make_counter()` with `n = 0`, define inner `inc()` using `nonlocal n` and `n += 1`, then return `inc`. Each call to the returned function increments the remembered value.

6. **What does `nonlocal` do?**  
   It makes assignment in an inner function rebind a variable from the nearest enclosing function scope. `global` targets a module-level name.

7. **Why do these lambdas all return 2?**  
   `[lambda: i for i in range(3)]` closures look up the shared loop variable when called, after it has reached 2. Use `lambda i=i: i` to save each iteration's value as a default.

### Iterators, generators, and comprehensions

8. **Iterable vs iterator?**  
   An iterable can produce an iterator via `iter(obj)`. An iterator returns successive values via `next(it)` and signals exhaustion with `StopIteration`.

9. **When would you use a generator instead of a list?**  
   Use a generator for lazy, one-at-a-time processing, especially for large or streaming data when you do not need indexing or repeated passes.

10. **Why is my generator empty the second time?**  
    Iteration consumed the generator object. It stays exhausted; call the generator function again to create a fresh generator, or store results in a list if reuse is required.

### Decorators

11. **Write a timing decorator.**  
    Define `timed(fn)`; return a `wrapper(*args, **kwargs)` that records `time.perf_counter()`, calls `fn` once, returns its result, and prints elapsed time in `finally`.

12. **Why `functools.wraps`?**  
    It copies metadata such as `__name__` and the docstring to the wrapper, improving introspection, logs, and tracebacks.

13. **Write a decorator that takes arguments.**  
    Use three nested functions: outer receives decorator settings (such as `times`), middle receives the function, inner wrapper receives call arguments and invokes the function.

### Exceptions and context managers

14. **What does `with` do under the hood?**  
    It calls `__enter__`, binds its returned value after `as`, executes the body, and calls `__exit__` on leaving the block. `__exit__` can suppress an exception by returning truthy.

15. **What does `finally` guarantee?**  
    It runs when control leaves the `try` through success, an exception, or a return. Use it for cleanup; avoid returning from `finally`, since that can override a prior return or exception.

16. **Why is a bare `except:` bad?**  
    It catches far more than normal application errors, including `KeyboardInterrupt` and `SystemExit`, and can hide bugs. Catch the specific expected exception.

### OOP

17. **Composition vs inheritance: which would you pick and why?**  
    Use composition for “has-a” relationships and when behavior should be replaceable (such as `Tracker` holding a `Notifier`). Use inheritance for a genuine “is-a” relationship with a sound substitution contract.

18. **What is the MRO?**  
    The method resolution order is the ordered path Python follows to find attributes and methods, especially with multiple inheritance. Inspect it with `Class.__mro__`; `super()` follows that order.

19. **How do you make an attribute read-only?**  
    Expose it with `@property` and do not define a setter. A frozen dataclass also blocks ordinary field reassignment, but neither approach deeply freezes mutable objects stored inside.

### Dunders, dataclasses, and type hints

20. **`__repr__` vs `__str__`?**  
    `__repr__` is a developer-oriented representation useful for debugging; `__str__` is a friendlier display. `print(obj)` uses `__str__` when defined and otherwise falls back to `__repr__`.

21. **What does `@dataclass` generate?**  
    By default it generates methods such as `__init__`, `__repr__`, and `__eq__` from annotated fields. Options include `frozen=True`, `order=True`, and per-instance mutable defaults via `field(default_factory=list)`.

22. **Do type hints enforce types?**  
    No. They document intent and support tools; plain Python does not enforce them at runtime. A separate validator or explicit checks are needed.

### SOLID and dependency injection

23. **Explain SOLID.**  
    Single Responsibility: one reason to change. Open/Closed: extend without modifying stable code. Liskov Substitution: subtypes honor the parent contract. Interface Segregation: prefer focused interfaces. Dependency Inversion: high-level code depends on abstractions.

24. **Give a dependency injection example from the cards.**  
    `Service(repo)` receives a repository in its constructor and stores it. Pass `FakeRepo()` for fake data or `RealRepo()` for another implementation; both provide `all()`. This is the card's example, not a claim about a separate application project.

25. **Dependency injection vs Dependency Inversion?**  
    DI is a technique for supplying dependencies from outside an object. DIP is a design principle that high-level policy should depend on stable abstractions rather than concrete details. DI can help implement DIP, but they are not synonyms.

## Still unsure / revisit

- Practice writing the `timed` decorator and a parameterized decorator from memory.
- Draw object-reference diagrams for nested shallow copies and repeated rows.
- Revisit MRO with a small diamond-inheritance example and inspect `Class.__mro__`.
- Run the parser checks and explain why each assertion passes, including generator exhaustion and file closure.

