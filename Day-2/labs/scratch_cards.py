# Concept Card: Big-O for time and space
# Big-O describes how an algorithm's work or extra memory grows as input size grows.
# It ignores exact seconds, constant factors, and lower-order terms.
# Assume worst-case time unless stated otherwise. Recursion also uses call-stack space.

# 1. Constant-time access and a linear scan.
# first_item reads one indexed item. total visits every item once while keeping one sum.

# -------------------------- Uncomment to run ---------------------------------------- #
# def first_item(items):
#     return items[0]

# def total(items):
#     s = 0
#     for x in items:
#         s += x
#     return s

# print(first_item([7, 8, 9]), total([1, 2, 3]))

# ------------------------------------------------------------------------------------ #
# Output: 7 6
# first_item is O(1) time and O(1) extra space; items must not be empty.
# total is O(n) time and O(1) extra space because it visits n items and stores one sum.


# 2. Nested loops compare pairs. The inner loop starts after i to avoid duplicate checks.

# -------------------------- Uncomment to run ---------------------------------------- #
# def has_same_pair(items):
#     for i in range(len(items)):
#         for j in range(i + 1, len(items)):
#             if items[i] == items[j]:
#                 return True
#     return False

# print(has_same_pair([4, 2, 4]), has_same_pair([1, 2, 3]))

# ------------------------------------------------------------------------------------ #
# Output: True False
# Worst-case time is O(n^2): there can be n(n - 1) / 2 comparisons.
# Extra space is O(1). An early match can make a particular run finish sooner.

# Use a set named seen to replace the nested scan with average O(1) membership checks.

# -------------------------- Uncomment to run ---------------------------------------- #
# def has_same_pair_fast(items):
#     seen = set()
#     for item in items:
#         if item in seen:
#             return True
#         seen.add(item)
#     return False
#
# print(has_same_pair_fast([4, 2, 4]), has_same_pair_fast([1, 2, 3]))

# ------------------------------------------------------------------------------------ #
# Output: True False
# The function is O(n) time on average, not O(1): it checks each item at most once.
# It uses O(n) extra space for seen. Set membership is O(1) on average, O(n) worst-case.
# Items must be hashable (for example, ints and strings work; lists do not).


# 3. Halving the input each pass gives logarithmic time.

# -------------------------- Uncomment to run ---------------------------------------- #
# def halvings(n):
#     steps = 0
#     while n > 1:
#         n //= 2
#         steps += 1
#     return steps

# print(halvings(1024))

# ------------------------------------------------------------------------------------ #
# Output: 10
# // is floor division; for positive integers, 1024 becomes 512, 256, ... then 1.
# The number of passes is O(log n); extra space is O(1). This assumes n is positive.


# 4. Recursion can branch into repeated work; memoization caches results by argument.

# -------------------------- Uncomment to run ---------------------------------------- #
# import functools
#
# def fib(n):
#     return n if n < 2 else fib(n - 1) + fib(n - 2)
#
# @functools.cache
# def fib_fast(n):
#     return n if n < 2 else fib_fast(n - 1) + fib_fast(n - 2)
#
# print(fib(20), fib_fast(80))

# ------------------------------------------------------------------------------------ #
# Output: 6765 23416728348467685
# fib has exponential time (O(2^n) upper bound) because calls repeat subproblems;
# its deepest call chain uses O(n) stack space.
# functools is a Python standard-library module. @functools.cache remembers each result
# by its argument (memoization), reducing fib_fast to O(n) time and O(n) space.
# Both examples assume a nonnegative integer n; functools.cache requires Python 3.9+.


# 5. Combined example: compare the time and extra-space costs side by side.
# `a` and `b` would represent separate input sizes in O(a + b) or O(a * b) examples.

# -------------------------- Uncomment to run ---------------------------------------- #
# import functools
#
# def first_item(items):
#     return items[0]
#
# def total(items):
#     s = 0
#     for x in items:
#         s += x
#     return s
#
# def has_same_pair(items):
#     for i in range(len(items)):
#         for j in range(i + 1, len(items)):
#             if items[i] == items[j]:
#                 return True
#     return False
#
# def halvings(n):
#     steps = 0
#     while n > 1:
#         n //= 2
#         steps += 1
#     return steps
#
# def fib(n):
#     return n if n < 2 else fib(n - 1) + fib(n - 2)
#
# @functools.cache
# def fib_fast(n):
#     return n if n < 2 else fib_fast(n - 1) + fib_fast(n - 2)
#
# print(total([1, 2, 3]), halvings(1024), fib(20), fib_fast(80))

# ------------------------------------------------------------------------------------ #
# Output: 6 10 6765 23416728348467685
# print displays returned values separated by spaces. The call to first_item is omitted
# here because this print demonstrates the other four functions, as in the supplied card.


# Concept Card: Python list, dict and set costs, and hashmaps
# A hash table (Python dict/set) uses a key's hash to find a likely storage location.
# Lookup, insert, and delete are O(1) on average; collisions can make a lookup O(n) worst-case.

# 1. Compare list and set membership; use Counter, defaultdict, and deque.
# `timeit` measures repeated runs, so the timing values vary by computer and load.

# -------------------------- Uncomment to run ---------------------------------------- #
# import timeit
# from collections import Counter, defaultdict, deque
#
# data_list = list(range(100_000))
# data_set = set(data_list)
# print(timeit.timeit(lambda: 99_999 in data_list, number=200))
# print(timeit.timeit(lambda: 99_999 in data_set, number=200))
#
# print(Counter("error warn error info error".split()))
# groups = defaultdict(list)
# groups["api"].append("timeout")
# q = deque([1, 2, 3]); q.popleft()

# ------------------------------------------------------------------------------------ #
# Output: first, two timing values in seconds (variable; the set timing is usually much
# smaller). Then: Counter({'error': 3, 'warn': 1, 'info': 1})
# `99_999 in data_list` scans the list; set membership uses hashing on average.
# Counter counts each word. defaultdict(list) supplies a new [] for a missing key.
# deque.popleft() removes and returns 1 in O(1); this code discards the returned value.
# Lists support O(1) indexing and amortized O(1) append, but O(n) membership/front insert.
# Keys must be hashable; list/dict values are not hashable. A tuple is hashable only when
# all its elements are hashable. Hash-table operations have O(n) worst cases on collisions.


# Concept Card: Two-pointer and sliding-window patterns
# Two pointers move through ordered data; a sliding window tracks a contiguous range.
# If each index only moves forward/inward, the loops together usually take O(n) time.

# 1. Two pointers find a pair in sorted data.

# -------------------------- Uncomment to run ---------------------------------------- #
# def pair_sum_sorted(nums, target):   # nums must be sorted
#     left, right = 0, len(nums) - 1
#     while left < right:
#         s = nums[left] + nums[right]
#         if s == target:
#             return [left, right]
#         if s < target:
#             left += 1
#         else:
#             right -= 1
#     return []
#
# print(pair_sum_sorted([1, 3, 4, 6, 9], 10))

# ------------------------------------------------------------------------------------ #
# Output: [0, 4]
# left/right are indexes. If the sum is too small, move left up for a larger value;
# if too large, move right down for a smaller value. Time O(n), extra space O(1).
# The input must be sorted ascending for those moves to be valid.


# 2. A fixed-size sliding window updates the sum by adding one item and dropping one.

# -------------------------- Uncomment to run ---------------------------------------- #
# def max_sum_window(nums, k):         # fixed window
#     window = sum(nums[:k])
#     best = window
#     for i in range(k, len(nums)):
#         window += nums[i] - nums[i - k]   # add new, drop old
#         best = max(best, window)
#     return best
#
# print(max_sum_window([2, 1, 5, 1, 3, 2], 3))

# ------------------------------------------------------------------------------------ #
# Output: 9
# The best length-3 contiguous window is [5, 1, 3], whose sum is 9.
# The loop takes O(n) time. nums[:k] creates a temporary list, so this exact version
# uses O(k) extra space during initialization (the rolling update itself uses O(1)).
# Require 1 <= k <= len(nums); otherwise the window is invalid or max() is not meaningful.


# 3. Run both examples from the card.

# -------------------------- Uncomment to run ---------------------------------------- #
# def pair_sum_sorted(nums, target):
#     left, right = 0, len(nums) - 1
#     while left < right:
#         s = nums[left] + nums[right]
#         if s == target:
#             return [left, right]
#         if s < target:
#             left += 1
#         else:
#             right -= 1
#     return []
#
# def max_sum_window(nums, k):
#     window = sum(nums[:k])
#     best = window
#     for i in range(k, len(nums)):
#         window += nums[i] - nums[i - k]
#         best = max(best, window)
#     return best
#
# print(pair_sum_sorted([1, 3, 4, 6, 9], 10))
# print(max_sum_window([2, 1, 5, 1, 3, 2], 3))

# ------------------------------------------------------------------------------------ #
# Output: [0, 4], then 9 (each on its own line).


