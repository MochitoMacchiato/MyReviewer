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
#
#     while lo <= hi:
#         mid = (lo + hi) // 2
#
#         if items[mid] == target:
#             return mid
#         elif items[mid] < target:
#             lo = mid + 1
#         else:
#             hi = mid - 1
#
#     return -1
#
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

def reverse_list(head):
    prev = None
    cur = head
    while cur:
        nxt = cur.next
        cur.next = prev
        prev = cur
        cur = nxt
    return prev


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
