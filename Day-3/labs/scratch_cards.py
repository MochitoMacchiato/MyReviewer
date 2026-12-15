# Concept Card: Binary search and its loop invariant
# Binary search finds a target in sorted data by repeatedly discarding half of the
# remaining index range. It needs random access (such as Python list indexing).

# 1. Iterative binary search over a sorted list.
# lo and hi are inclusive bounds. If target exists, the loop invariant says it is
# somewhere in items[lo:hi + 1]. Each comparison removes only impossible indexes.

# -------------------------- Uncomment to run ---------------------------------------- #
# def binary_search(items, target):
#     lo = 0
#     hi = len(items) - 1

#     while lo <= hi:
#         mid = (lo + hi) // 2

#         if items[mid] == target:
#             return mid
#         elif items[mid] < target:
#             lo = mid + 1
#         else:
#             hi = mid - 1

#     return -1

# numbers = [2, 5, 8, 12, 19]
# print(binary_search(numbers, 12), binary_search(numbers, 7))

# ------------------------------------------------------------------------------------ #
# Output: 3 -1
# The target 12 is at index 3; -1 means the target was not found (a common convention).
# len(items) is the count, so the final valid index is len(items) - 1. // is floor
# division, producing an integer midpoint. The loop uses <= because lo == hi is a
# one-item window that still must be checked. Once mid is checked, use mid + 1 or
# mid - 1 to discard it and ensure the window gets smaller.
# Time is O(log n), since each pass roughly halves the remaining range. The iterative
# version uses O(1) extra space. The input must be sorted ascending and support O(1)
# indexed access; otherwise the comparison decisions or performance guarantee fail.
# An empty list starts with hi == -1, skips the loop, and returns -1.

# 2. Run the same function on a found value at the edge and on a missing value.

# -------------------------- Uncomment to run ---------------------------------------- #
# def binary_search(items, target):
#     lo, hi = 0, len(items) - 1
#     while lo <= hi:
#         mid = (lo + hi) // 2
#         if items[mid] == target:
#             return mid
#         if items[mid] < target:
#             lo = mid + 1
#         else:
#             hi = mid - 1
#     return -1
#
# print(binary_search([1, 3, 5, 7, 9, 11], 1))
# print(binary_search([1, 3, 5, 7, 9, 11], 12))

# ------------------------------------------------------------------------------------ #
# Output: 0, then -1 (each on its own line).
# The first case finds the first item. In the second case, repeated narrowing eventually
# makes lo greater than hi; the empty window proves no matching index remains.
# This ordinary version returns an index of a matching item, but does not promise the
# first or last index when duplicates exist. Lower/upper-bound variants find those edges.
# Related interview variants include searching a rotated sorted array and binary
# searching an ordered range of possible answers when a feasibility check is monotonic.


# Concept Card: Stack and queue with collections.deque
# A stack is LIFO (last in, first out); a queue is FIFO (first in, first out).
# Use a list for a stack and collections.deque for a queue.

# 1. Push/pop a stack and enqueue/dequeue a queue.
# append adds at the right end. list.pop removes from that end; deque.popleft removes
# from the left end, preserving arrival order for a queue.

# -------------------------- Uncomment to run ---------------------------------------- #
# from collections import deque
#
# stack = []
# stack.append("a")
# stack.append("b")
# print(stack.pop())
# print(stack[-1])
#
# q = deque()
# q.append("a")
# q.append("b")
# print(q.popleft())

# ------------------------------------------------------------------------------------ #
# Output: b, a, a (each on its own line).
# The stack removes the most recently added value "b" (LIFO); stack[-1] peeks at "a"
# without removing it. The queue removes the earliest added value "a" (FIFO).
# List append/pop at the end are O(1) amortized. deque append/popleft are O(1).
# Avoid list.pop(0) for queues: it is O(n) because remaining items shift left.
# Check a stack or deque before removing/peeking if it may be empty; otherwise pop,
# popleft, or stack[-1] raises IndexError.

# 2. Use a stack to validate matching brackets.
# The stack holds opening brackets that have not yet been matched. A closing bracket
# must match the most recent unmatched opening bracket, so this is a LIFO problem.

# -------------------------- Uncomment to run ---------------------------------------- #
# def is_valid(s):
#     pairs = {")": "(", "]": "[", "}": "{"}
#     stack = []
#     for c in s:
#         if c in pairs:
#             if not stack or stack.pop() != pairs[c]:
#                 return False
#         else:
#             stack.append(c)
#     return not stack
#
# print(is_valid("()[]{}"))
# print(is_valid("([{}])"))
# print(is_valid("([)]"))
# print(is_valid("("))
# print(is_valid(""))

# ------------------------------------------------------------------------------------ #
# Output: True, True, False, False, True (each on its own line).
# pairs maps each closing bracket to its required opening bracket. For a closer, the
# condition first checks whether stack is empty. `or` short-circuits: if empty, pop()
# is not called. Otherwise pop() removes the most recent opener and it is compared to
# the required one. A mismatch or a closer with no opener returns False immediately.
# Any non-closer is treated as an opener, so this implementation assumes s contains
# only the six bracket characters. At the end, an empty stack means all openers matched.
# Time is O(n); the stack uses O(n) extra space in the worst case.

# def reverse_list(head):
#     prev = None
#     cur = head
#     while cur:
#         nxt = cur.next
#         cur.next = prev
#         prev = cur
#         cur = nxt
#     return prev


# Concept Card: Singly linked list vs array
# A singly linked list is a chain of nodes. Each node stores a value and a reference
# to the next node; head refers to the first node and the tail points to None.

# 1. Define nodes and traverse a linked list.
# cur is a moving reference. Advancing cur does not change head, which keeps the start.

# -------------------------- Uncomment to run ---------------------------------------- #
# class Node:
#     def __init__(self, val, next=None):
#         self.val = val
#         self.next = next
#
# head = Node(1, Node(2, Node(3)))
# cur = head
# while cur:
#     print(cur.val)
#     cur = cur.next

# ------------------------------------------------------------------------------------ #
# Output: 1, 2, 3 (each on its own line).
# Node is a class; __init__ runs when Node(...) creates an object. self refers to the
# new object. val stores its value and next stores a reference to another Node. The
# default next=None marks the end of a chain. cur is truthy while it refers to a node;
# after the last node, cur becomes None and the loop stops. Traversal is O(n) time,
# O(1) extra space. Unlike a Python list, a linked list has no O(1) indexing.

# 2. Reverse links iteratively.
# Save cur.next before rewiring it, or the rest of the original chain becomes unreachable.

# -------------------------- Uncomment to run ---------------------------------------- #
# class Node:
#     def __init__(self, val, next=None):
#         self.val = val
#         self.next = next
#
# def reverse_iterative(head):
#     prev = None
#     cur = head
#     while cur:
#         next_node = cur.next
#         cur.next = prev
#         prev = cur
#         cur = next_node
#     return prev
#
# def values(head):
#     result = []
#     while head:
#         result.append(head.val)
#         head = head.next
#     return result
#
# head = Node(1, Node(2, Node(3)))
# head = reverse_iterative(head)
# print(values(head))

# ------------------------------------------------------------------------------------ #
# Output: [3, 2, 1]
# next_node saves the unreversed part. cur.next = prev reverses one link; then prev and
# cur advance. When cur is None, prev is the new head. Assign the returned node to head.
# The links are changed in place: O(n) time and O(1) extra space. None is the proper
# end marker; 0 is not a node reference and should not be used for prev.

# 3. Reverse links recursively.

# -------------------------- Uncomment to run ---------------------------------------- #
# class Node:
#     def __init__(self, val, next=None):
#         self.val = val
#         self.next = next
#
# def reverse_recursive(head):
#     if head is None or head.next is None:
#         return head
#     new_head = reverse_recursive(head.next)
#     head.next.next = head
#     head.next = None
#     return new_head
#
# def values(head):
#     result = []
#     while head:
#         result.append(head.val)
#         head = head.next
#     return result
#
# head = Node(1, Node(2, Node(3)))
# head = reverse_recursive(head)
# print(values(head))

# ------------------------------------------------------------------------------------ #
# Output: [3, 2, 1]
# The base case returns an empty or one-node list unchanged. Otherwise recursion reverses
# the suffix; while calls return, head.next.next = head points backward and head.next =
# None terminates the new tail. Return new_head, then assign it back to head. Time O(n);
# call-stack space O(n). A long list may exceed Python's recursion limit; iterative
# reversal uses O(1) extra space and avoids that limit.


# Concept Card: Merge sort and quicksort
# Both use divide and conquer: divide data into smaller parts, solve them, then combine.

# 1. Merge sort divides in half, recursively sorts both halves, then merges them.
# The merge step takes the smaller next value from the two already-sorted halves.

# -------------------------- Uncomment to run ---------------------------------------- #
# def mergesort(a):
#     if len(a) <= 1:
#         return a
#
#     mid = len(a) // 2
#     left = mergesort(a[:mid])
#     right = mergesort(a[mid:])
#
#     result = []
#     i = j = 0
#     while i < len(left) and j < len(right):
#         if left[i] <= right[j]:
#             result.append(left[i])
#             i += 1
#         else:
#             result.append(right[j])
#             j += 1
#
#     result.extend(left[i:])
#     result.extend(right[j:])
#     return result
#
# print(mergesort([5, 2, 4, 1, 4]))

# ------------------------------------------------------------------------------------ #
# Output: [1, 2, 4, 4, 5]
# The base case is an empty or one-item list, which is already sorted. Slices make
# left/right sublists. i and j track the next unused values. The loop appends the
# smaller next value; once one side runs out, extend appends the remaining sorted tail.
# Choosing left first on ties (<=) preserves equal-item order: merge sort is stable.
# Time is O(n log n) in all cases; this implementation uses O(n) extra list space.

# 2. Quicksort chooses a pivot, partitions values around it, and recursively sorts sides.
# This list-comprehension version returns new lists; it is not the in-place variant.

# -------------------------- Uncomment to run ---------------------------------------- #
# def quicksort(a):
#     if len(a) <= 1:
#         return a
#     pivot = a[len(a) // 2]
#     left  = [x for x in a if x < pivot]
#     mid   = [x for x in a if x == pivot]
#     right = [x for x in a if x > pivot]
#     return quicksort(left) + mid + quicksort(right)
#
# print(quicksort([5, 2, 4, 1, 4]))

# ------------------------------------------------------------------------------------ #
# Output: [1, 2, 4, 4, 5]
# The pivot is the value at the middle index (4 here). Each comprehension filters a
# into values less than, equal to, or greater than that pivot. Including every pivot-
# equal value in mid keeps duplicates. + concatenates the sorted left side, middle
# values, and sorted right side. Average time is O(n log n); worst case is O(n^2) for
# very unbalanced partitions. This version allocates partition lists, so it is not
# in-place. Random or median-of-three pivot selection makes poor splits less likely.
# Python's sorted() or list.sort() is usually preferred in real code.


# Concept Card: sorted with key and stability
# sorted() returns a new list; list.sort() changes a list in place and returns None.
# key is a function that extracts the comparison value from each item.

# 1. Sort dictionaries by a key, and compare sorted() with list.sort().

# -------------------------- Uncomment to run ---------------------------------------- #
# incidents = [
#     {"title": "A", "sev": 2},
#     {"title": "B", "sev": 1},
#     {"title": "C", "sev": 2},
#     {"title": "D", "sev": 1},
# ]
# by_sev = sorted(incidents, key=lambda i: i["sev"])
# print([i["title"] for i in by_sev])
# print([i["title"] for i in incidents])
#
# in_place = incidents.copy()
# result = in_place.sort(key=lambda i: i["sev"])
# print([i["title"] for i in in_place], result)

# ------------------------------------------------------------------------------------ #
# Output:
# ['B', 'D', 'A', 'C']
# ['A', 'B', 'C', 'D']
# ['B', 'D', 'A', 'C'] None
# sorted() creates a new list, leaving incidents in original order. list.sort() mutates
# in_place and returns None. lambda i: i["sev"] is a one-expression function that reads
# each dictionary's severity; key functions are called once per item.

# 2. Stability keeps same-severity incidents in their original relative order.

# -------------------------- Uncomment to run ---------------------------------------- #
# incidents = [
#     {"title": "A", "sev": 2},
#     {"title": "B", "sev": 1},
#     {"title": "C", "sev": 2},
#     {"title": "D", "sev": 1},
# ]
# by_sev = sorted(incidents, key=lambda i: i["sev"])
# print([i["title"] for i in by_sev])

# ------------------------------------------------------------------------------------ #
# Output: ['B', 'D', 'A', 'C']
# Sort is stable: for equal keys, original order is retained (B before D; A before C).
# Stable sorting lets you sort by a secondary field first, then a primary field.

# 3. Tuple key sorts by severity then title; reverse=True reverses both fields.

# -------------------------- Uncomment to run ---------------------------------------- #
# incidents = [
#     {"title": "A", "sev": 2},
#     {"title": "B", "sev": 1},
#     {"title": "C", "sev": 2},
#     {"title": "D", "sev": 1},
# ]
# two_keys = sorted(
#     incidents,
#     key=lambda i: (i["sev"], i["title"]),
#     reverse=True,
# )
# print([i["title"] for i in two_keys])

# ------------------------------------------------------------------------------------ #
# Output: ['C', 'A', 'D', 'B']
# Tuple keys compare left to right: severity is primary, title breaks ties. reverse=True
# makes both severity and title descending. This print is added to show the result; the
# supplied snippet created two_keys but did not print it. Reverse sorting remains stable
# when complete keys are equal.
