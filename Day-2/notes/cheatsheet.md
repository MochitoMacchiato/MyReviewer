# Big-O: time and space

Big-O describes how an algorithm's work (time) or extra memory (space) grows as the input gets larger. It does not predict exact seconds or bytes. In interviews, explain what `n` measures and whether you mean the worst case.

## Common growth rates

- **O(1), constant:** work stays roughly the same as input grows, such as reading one item by index.
- **O(log n), logarithmic:** each step shrinks the remaining input by a fixed factor, such as halving it.
- **O(n), linear:** work grows in proportion to the number of items, such as scanning a list once.
- **O(n²), quadratic:** work can grow with the product of input size by itself, such as comparing every pair.
- **O(2ⁿ), exponential:** work can roughly double for every added input unit, as in a simple recursive Fibonacci implementation.

When simplifying, keep the fastest-growing term and drop constants: `3n² + 5n + 2` is `O(n²)`. The exact number of operations can still matter for small inputs, but Big-O focuses on growth as input becomes large.

## Loops and input sizes

A loop over `n` items is usually `O(n)`. Two separate loops over inputs of sizes `a` and `b` take `O(a + b)`. If a loop over `b` runs inside a loop over `a`, the work is `O(a · b)`. With one input size `n`, this is often written `O(n²)`.

For nested loops, count the work in the worst case. An early `return` may make some runs faster, but it does not lower the worst-case bound if the algorithm can still inspect every pair.

## Time and extra space examples

```python
def first_item(items):
    return items[0]

def total(items):
    s = 0
    for x in items:
        s += x
    return s

def has_same_pair(items):
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            if items[i] == items[j]:
                return True
    return False

print(first_item([7, 8, 9]), total([1, 2, 3]))
print(has_same_pair([4, 2, 4]), has_same_pair([1, 2, 3]))
```

Output:

```text
7 6
True False
```

`first_item` takes **O(1) time** and **O(1) extra space**: it reads one item, no matter how long the list is. It requires a nonempty list. `total` takes **O(n) time** because it visits every item, and **O(1) extra space** because it only keeps a running sum. `has_same_pair` takes **O(n²) worst-case time** and **O(1) extra space**. It checks `n(n - 1) / 2` distinct pairs; Big-O drops the constant and lower-order terms.

### Faster duplicate check with a `seen` set

```python
def has_same_pair_fast(items):
    seen = set()
    for item in items:
        if item in seen:
            return True
        seen.add(item)
    return False

print(has_same_pair_fast([4, 2, 4]), has_same_pair_fast([1, 2, 3]))
```

Output:

```text
True False
```

`seen` stores the values already visited. For each item, `item in seen` asks whether it appeared earlier. If so, the function has found a duplicate and returns `True`; otherwise, `seen.add(item)` records it. If the loop ends, there is no duplicate and it returns `False`.

This changes the original nested-loop approach from **O(n²) time** to **O(n) average time**, because it visits each item once and set membership is O(1) on average. It is **not O(1) time overall**: the function still needs to inspect the input. The tradeoff is **O(n) extra space** for `seen`. Set operations can be O(n) in the worst case because of hash collisions, and values must be hashable (integers and strings work; lists do not).

Space complexity usually counts memory the algorithm adds beyond the input. A fixed number of variables is `O(1)`; a list or cache that grows with the input can be `O(n)`. For recursive functions, count the call stack too: each unfinished call needs memory until it returns.

## Repeatedly halving an input

```python
def halvings(n):
    steps = 0
    while n > 1:
        n //= 2
        steps += 1
    return steps

print(halvings(1024))
```

Output:

```text
10
```

`//` is floor division: with positive integers, `n //= 2` replaces `n` with half its value rounded down. Starting at 1024, the loop reaches 1 after 10 passes. Since each pass halves the remaining value, the time is **O(log n)**; only `n` and `steps` are stored, so extra space is **O(1)**. This example assumes `n` is a positive integer; with `n <= 1`, it returns zero without looping.

## Recursion and call-stack space

```python
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)

print(fib(20))
```

Output:

```text
6765
```

The conditional expression `value_if_true if condition else value_if_false` returns `n` when `n < 2`; otherwise it makes two recursive calls. This is the Fibonacci definition with base values 0 and 1. The basic version recalculates the same values many times, so it takes exponential time (commonly described by the upper bound **O(2ⁿ)**). Its deepest chain of unfinished calls is about `n` calls, so call-stack space is **O(n)**. The input should be a nonnegative integer.

## Memoization with `functools.cache`

```python
import functools

@functools.cache
def fib_fast(n):
    return n if n < 2 else fib_fast(n - 1) + fib_fast(n - 2)

print(fib_fast(80))
```

Output:

```text
23416728348467685
```

`functools` is part of Python's standard library. `@functools.cache` is a **decorator** that stores a function's result for each argument. Remembering previously computed values is called **memoization**. Each Fibonacci value from 0 through `n` is calculated once, giving **O(n) time**. The cache stores O(n) results, and recursive calls can also use O(n) stack space, so total extra space is **O(n)**. `functools.cache` is available in Python 3.9 and later.

## Reading the combined example

```python
import functools

def first_item(items):
    return items[0]

def total(items):
    s = 0
    for x in items:
        s += x
    return s

def has_same_pair(items):
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            if items[i] == items[j]:
                return True
    return False

def halvings(n):
    steps = 0
    while n > 1:
        n //= 2
        steps += 1
    return steps

def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)

@functools.cache
def fib_fast(n):
    return n if n < 2 else fib_fast(n - 1) + fib_fast(n - 2)

print(total([1, 2, 3]), halvings(1024), fib(20), fib_fast(80))
```

Output:

```text
6 10 6765 23416728348467685
```

`def` defines a function; its indented lines are the function body. `return` sends a value back to the caller. `range(start, stop)` produces integer indexes from `start` up to, but not including, `stop`; `len(items)` gives the number of list items. In `has_same_pair`, beginning `j` at `i + 1` skips self-comparisons and avoids checking the same pair twice. `return True` exits as soon as a duplicate is found; if none is found, the function returns `False` after both loops finish. `print` displays the four returned results separated by spaces.

The comments often say “space” as shorthand for **extra space**. The input list itself is not counted in these examples. For `fib_fast`, cached results are extra memory and the recursive call stack is also extra memory; both grow linearly, so the combined bound stays O(n).

# Python lists, dictionaries, sets, and hashmaps

## Hash tables and hashable keys

Python's `dict` and `set` are hash-table data structures. A hash table computes a **hash** (an integer derived from a key) to find where the key's value is stored. This lets it avoid scanning every entry for the key. A **collision** happens when different keys map to the same location; the table has to handle that collision.

Dictionary and set lookup, insertion, and deletion are **O(1) average time**. If many keys collide, an operation can take **O(n) worst-case time**. A key must be **hashable**: its hash must remain stable while it's used as a key, and equality must be consistent with that hash. Common hashable values include integers, strings, and tuples whose elements are all hashable. Lists and dictionaries are mutable and unhashable, so they cannot be dictionary keys or set elements. A tuple containing a list is also unhashable.

## Choosing a list, set, or dictionary

- Use a **list** when order matters, you need index-based access, or you will append items. Index access is O(1); appending is O(1) amortized (most appends are constant time, though some resizing operations take longer). Searching with `value in items` and inserting at the front take O(n), because items may need to be checked or shifted.
- Use a **set** for unique values and fast average membership checks: `value in seen` is O(1) average, O(n) worst case.
- Use a **dictionary** to associate keys with values, such as `user_id -> user`. Key lookup, insertion, and deletion are O(1) average and O(n) worst case.

Using a set or dictionary to avoid repeated list scans is a common interview optimization. It often trades O(n) extra space to build the lookup structure for faster average lookups.

## Benchmark list versus set membership

```python
import timeit

data_list = list(range(100_000))
data_set = set(data_list)
print(timeit.timeit(lambda: 99_999 in data_list, number=200))
print(timeit.timeit(lambda: 99_999 in data_set, number=200))
```

Output: two elapsed-time numbers in seconds. Exact values vary by computer, Python version, and system load; the set measurement is usually much smaller for this input.

`timeit` is a Python standard-library module for measuring short snippets. `range(100_000)` represents integers from 0 through 99,999; `list(...)` and `set(...)` build the two containers from those values. The underscores in `100_000` improve readability and do not change the number. A `lambda` creates a small anonymous function. Here it lets `timeit` repeat the membership check. `number=200` means each check is run 200 times, and `timeit` returns the total duration in seconds. The list check looks for the last item, so it scans all 100,000 values on each run: O(n). The set check is O(1) average per run. The setup itself uses O(n) time and O(n) space; those costs are outside the timed calls.

## Counting values with `Counter`

```python
from collections import Counter

print(Counter("error warn error info error".split()))
```

Output:

```text
Counter({'error': 3, 'warn': 1, 'info': 1})
```

`collections` is a Python standard-library module with useful container types. `Counter` is a dictionary-like type for counting values. `.split()` with no argument breaks a string at whitespace and returns a list of words. `Counter(...)` counts how many times each word occurs, so `error` has count 3 while `warn` and `info` each have count 1.

## Grouping with `defaultdict`

```python
from collections import defaultdict

groups = defaultdict(list)
groups["api"].append("timeout")
print(groups)
```

Output:

```text
defaultdict(<class 'list'>, {'api': ['timeout']})
```

`defaultdict(list)` creates a dictionary whose missing keys get a new empty list automatically. The first access to `groups["api"]` creates and stores `[]`; `.append("timeout")` adds the string to it. This pattern is useful for collecting multiple values under each key. In the supplied example, the final `print` is absent, so it displays no group output unless you add `print(groups)`.

## Queue operations with `deque`

```python
from collections import deque

q = deque([1, 2, 3])
first = q.popleft()
print(first, q)
```

Output:

```text
1 deque([2, 3])
```

`deque` (pronounced “deck”) means double-ended queue. It supports efficient operations at either end. `popleft()` removes and returns the leftmost item in O(1) time; the example stores the returned `1` in `first`. This is a good queue operation. By comparison, `list.pop(0)` removes the first list item in O(n) time because the remaining items must shift. In the supplied one-line statement `q = deque([1, 2, 3]); q.popleft()`, the semicolon separates two statements on one line and the returned `1` is discarded.

## Imports and the supplied combined example

```python
import timeit
from collections import Counter, defaultdict, deque

data_list = list(range(100_000))
data_set = set(data_list)
print(timeit.timeit(lambda: 99_999 in data_list, number=200))
print(timeit.timeit(lambda: 99_999 in data_set, number=200))

print(Counter("error warn error info error".split()))
groups = defaultdict(list)
groups["api"].append("timeout")
q = deque([1, 2, 3]); q.popleft()
```

The first two output lines are variable timing values (seconds), with the set check usually much faster. The next line is:

```text
Counter({'error': 3, 'warn': 1, 'info': 1})
```

`import timeit` makes the timing module available by its name. `from collections import ...` imports the three named tools directly, so the code can write `Counter`, `defaultdict`, and `deque` without prefixing them with `collections.`. The `groups` and `q` statements change those containers but do not print them. `q.popleft()` returns `1`, then discards it because the result is not assigned or printed; afterwards `q` contains `deque([2, 3])`.

# Two-pointer and sliding-window patterns

These patterns use indexes to avoid repeatedly checking the same data. When each index moves only forward or inward and never resets, the total number of moves is at most proportional to the input length: **O(n)** time.

## Two pointers on sorted data

```python
def pair_sum_sorted(nums, target):
    left, right = 0, len(nums) - 1
    while left < right:
        s = nums[left] + nums[right]
        if s == target:
            return [left, right]
        if s < target:
            left += 1
        else:
            right -= 1
    return []

print(pair_sum_sorted([1, 3, 4, 6, 9], 10))
```

Output:

```text
[0, 4]
```

`left` starts at the first index; `right` starts at the last. `while left < right` stops when the pointers meet, so an item is never paired with itself. `s` stores the values at the current indexes added together. If `s` matches `target`, the function returns the two indexes. If `s` is too small, moving `left` rightward chooses a larger value; if too large, moving `right` leftward chooses a smaller value. These decisions rely on `nums` being sorted ascending. If no pair adds to the target, `[]` means “no pair found.”

Each step moves one pointer inward, so the time is **O(n)** and extra space is **O(1)**. This method finds a pair of distinct positions; duplicate values can still be used if they occur at different indexes.

## Fixed-size sliding window

A **window** is a contiguous range of items. A fixed window keeps the same length `k` while moving across the input. Instead of summing each range from scratch, carry the previous sum forward: add the new item on the right and subtract the item that left on the left.

```python
def max_sum_window(nums, k):
    window = sum(nums[:k])
    best = window
    for i in range(k, len(nums)):
        window += nums[i] - nums[i - k]
        best = max(best, window)
    return best

print(max_sum_window([2, 1, 5, 1, 3, 2], 3))
```

Output:

```text
9
```

`nums[:k]` is a slice containing the first `k` values. `sum(...)` calculates the first window's total, which is stored in both `window` and `best`. The `for` loop starts at index `k`, the first value not in that initial window. On each pass, `nums[i]` enters the window and `nums[i - k]` leaves it. `max(window, best)` keeps the largest total seen so far. The maximum is 9, from the contiguous values `[5, 1, 3]`.

The rolling loop is **O(n)** time. One Python detail: `nums[:k]` constructs a temporary list, so this exact implementation uses **O(k) extra space** during initialization. To keep auxiliary space O(1), initialize without making a slice:

```python
window = sum(nums[i] for i in range(k))
```

The generator expression produces values for `sum` one at a time. Require `1 <= k <= len(nums)`; otherwise there is no valid fixed window (and `best` may not represent an actual window).

## Variable-size sliding window

A variable window expands by moving its right edge and shrinks by moving its left edge until a condition is met. A common example is finding the shortest contiguous range whose sum reaches a target. This approach is usually O(n) when both pointers only advance. For sum-based conditions, the simple expand/shrink reasoning generally relies on nonnegative values; negative numbers can make a sum increase or decrease unpredictably, so a different technique may be needed.

## When to use these patterns

Look for words such as **contiguous**, **substring**, or **subarray** for sliding windows. Consider two pointers for pairs in sorted or ordered data, or when scanning from both ends. A fixed window has a specified length `k`; a variable window changes its length to satisfy a condition. The O(n) benefit comes from moving pointers without restarting a scan at each position.

## Combined example from the card

```python
def pair_sum_sorted(nums, target):
    left, right = 0, len(nums) - 1
    while left < right:
        s = nums[left] + nums[right]
        if s == target:
            return [left, right]
        if s < target:
            left += 1
        else:
            right -= 1
    return []

def max_sum_window(nums, k):
    window = sum(nums[:k])
    best = window
    for i in range(k, len(nums)):
        window += nums[i] - nums[i - k]
        best = max(best, window)
    return best

print(pair_sum_sorted([1, 3, 4, 6, 9], 10))
print(max_sum_window([2, 1, 5, 1, 3, 2], 3))
```

Output:

```text
[0, 4]
9
```
