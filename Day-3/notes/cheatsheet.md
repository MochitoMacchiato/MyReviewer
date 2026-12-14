# Binary search and its loop invariant

Binary search finds a value in a **sorted** sequence by checking the middle item and discarding the half that cannot contain the target. It needs **random access**: jumping directly to index `i` in O(1), as with a Python list. A linked list does not provide that fast indexed access, so binary search does not give the same performance there.

## Iterative binary search

```python
def binary_search(items, target):
    lo = 0
    hi = len(items) - 1

    while lo <= hi:
        mid = (lo + hi) // 2

        if items[mid] == target:
            return mid
        elif items[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1

    return -1

numbers = [2, 5, 8, 12, 19]
print(binary_search(numbers, 12), binary_search(numbers, 7))
```

Output:

```text
3 -1
```

`def` defines a function with the name `binary_search`. It accepts `items`, the sorted sequence, and `target`, the value to find. `lo` and `hi` mean the low and high ends of the current search interval. They are **inclusive** bounds: both endpoint indexes are still candidates. `lo = 0` starts at the first index. `len(items)` gives the number of items, and because indexing starts at zero, `len(items) - 1` is the final index.

The **loop invariant** is: if the target is present, it remains somewhere between `lo` and `hi`, inclusive. An invariant is a statement that remains true before and after every loop iteration. It helps justify the updates and catch mistakes.

`while lo <= hi` means continue as long as at least one candidate index remains. When `lo == hi`, there is exactly one candidate, so it still needs checking. `mid = (lo + hi) // 2` chooses an integer midpoint; `//` is Python's floor-division operator. `items[mid]` reads the middle value.

If the middle value matches, `return mid` gives its index and exits the function. If it is smaller than the target, sorted order means the target can only be to the right, so `lo = mid + 1`. If it is larger, the target can only be to the left, so `hi = mid - 1`. The `+ 1` and `- 1` skip `mid`, since it was already checked. Moving strictly past it also ensures the interval shrinks, preventing an infinite loop.

If the interval becomes empty (`lo > hi`), the target is absent and `return -1` reports that. `-1` is a common convention for a failed index search; it is not a special Python search result. An empty input has `hi == -1`, so it safely skips the loop and returns `-1`.

Each pass roughly halves the number of candidates, so time is **O(log n)**. The iterative function stores only a few indexes, so its extra space is **O(1)**. It requires ascending sorted input and efficient index access. If data is not sorted, the left/right discard decisions are invalid.

## Boundary cases and variants

```python
def binary_search(items, target):
    lo, hi = 0, len(items) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if items[mid] == target:
            return mid
        if items[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1

print(binary_search([1, 3, 5, 7, 9, 11], 1))
print(binary_search([1, 3, 5, 7, 9, 11], 12))
```

Output:

```text
0
-1
```

The first call finds a value at the left edge. The second searches beyond the largest item; eventually `lo` moves past `hi`, leaving no candidate indexes. `print` displays each call's returned value on its own line.

The usual binary search returns a matching index, but with duplicate values it may return any matching occurrence. A **lower bound** commonly finds the first position whose value is at least the target; an **upper bound** commonly finds the first position whose value is greater than the target. Other variants search a rotated sorted sequence or an ordered range of possible answers. For answer-range search, the condition must change monotonically—once answers become feasible, they stay feasible (or vice versa)—so halving remains valid.

## Interview checks

- State the interval meaning: here, `[lo, hi]` includes both endpoints.
- Match the loop condition to that meaning: `lo <= hi` checks a one-item interval.
- After checking `mid`, exclude it with `mid + 1` or `mid - 1`.
- Confirm the input is sorted and supports efficient indexed access.
- Clarify duplicate behavior if the question asks for the first or last occurrence.

# Stack and queue with `collections.deque`

A **stack** is **LIFO**: last in, first out. Add and remove items at the same end, like a pile where the newest item comes off first. A **queue** is **FIFO**: first in, first out. Add items at the back and remove them from the front, like a waiting line.

## Basic stack and queue operations

```python
from collections import deque

stack = []
stack.append("a")
stack.append("b")
print(stack.pop())
print(stack[-1])

q = deque()
q.append("a")
q.append("b")
print(q.popleft())
```

Output:

```text
b
a
a
```

`from collections import deque` imports `deque` from Python's standard-library `collections` module. A Python `list` is a good stack: `append()` adds at the right end, and `pop()` removes and returns the rightmost item. The last pushed value, `"b"`, is therefore popped first. `stack[-1]` uses index `-1` to read the last item without removing it; this is called **peeking**. After the pop, the top is `"a"`.

The queue `q` is a `deque` (pronounced “deck”), a double-ended queue. `append()` adds at the right end, while `popleft()` removes and returns the leftmost item. Since `"a"` was added before `"b"`, it leaves first, preserving FIFO order.

List `append()` and `pop()` at the end take **O(1) amortized time**. “Amortized” means most operations are constant time; an occasional internal resize may take longer, but the average over many operations remains O(1). `deque.append()` and `deque.popleft()` take **O(1)**. Avoid using `list.pop(0)` for a queue: it takes **O(n)** because all remaining list items shift left.

An empty container has no item to remove or peek at. `stack.pop()`, `q.popleft()`, and `stack[-1]` raise `IndexError` when the container is empty. If empty is a normal possibility, check first:

```python
if stack:
    top = stack.pop()
else:
    top = None
```

An empty list is false in a condition and a nonempty list is true. Use `try`/`except IndexError` instead when you want to handle failure at the operation, or when the empty case is exceptional. A `deque` can be checked with `if q:` in the same way.

## Bracket matching with a stack

Stacks are useful when the most recent unmatched item must be handled first. Matching brackets is a classic example: each closing bracket must pair with the latest opening bracket that has not already been matched.

```python
def is_valid(s):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for c in s:
        if c in pairs:
            if not stack or stack.pop() != pairs[c]:
                return False
        else:
            stack.append(c)
    return not stack

print(is_valid("()[]{}"))
print(is_valid("([{}])"))
print(is_valid("([)]"))
print(is_valid("("))
print(is_valid(""))
```

Output:

```text
True
True
False
False
True
```

Line by line:

- `def is_valid(s):` defines a function that accepts a string `s` and returns whether its brackets are correctly matched and nested.
- `pairs = ...` creates a dictionary mapping each closing bracket to the opening bracket it requires. For example, `pairs[")"]` is `"("`.
- `stack = []` creates an empty list to store opening brackets that have not been matched yet.
- `for c in s:` visits the string one character at a time. Each character is assigned to `c` in turn.
- `if c in pairs:` checks whether `c` is a dictionary key, meaning it is a closing bracket.
- `if not stack or stack.pop() != pairs[c]:` catches two failure cases: there is no opening bracket available, or the most recent opening bracket is the wrong kind.
- `or` **short-circuits**: when `not stack` is true, Python does not evaluate the expression after `or`. That matters because it avoids calling `pop()` on an empty list.
- `stack.pop()` removes and returns the most recent unmatched opener. The function compares it with the opener required by the current closer, `pairs[c]`.
- `return False` exits as soon as a closer has no matching opener or closes the wrong type.
- `else: stack.append(c)` handles every character that is not a key in `pairs`; it pushes that character onto the stack as an opener.
- `return not stack` returns `True` if the stack is empty after the scan, meaning every opener was matched. If openers remain, it returns `False`.

The examples show balanced brackets (`"()[]{}"`), properly nested brackets (`"([{}])"`), incorrect nesting (`"([)]"`), an unmatched opener (`"("`), and the empty string. The empty string is valid because it has no unmatched brackets.

This exact implementation assumes the input contains only `(`, `)`, `[`, `]`, `{`, and `}`. Every character not recognized as a closer is treated as an opener, so ordinary letters or spaces would be incorrectly pushed. If the input may contain other characters, explicitly recognize opening brackets and decide how to handle other characters. The algorithm takes **O(n) time** for a string of length `n` and **O(n) extra space** in the worst case, when all characters are opening brackets.

## Recognizing stack and queue problems

Look for **most recent unmatched**, nested structures, or undo/backtracking behavior as clues for a stack. Examples include bracket matching and depth-first traversal. Look for **order of arrival** or **level-by-level processing** as clues for a queue. Breadth-first search (BFS) commonly uses a queue so it visits nearby nodes before more distant nodes.

# Singly linked list vs array

A **singly linked list** is a chain of **nodes**. Each node stores a value and a reference (often called a pointer) to the next node. The first node is the **head**; the last node's `next` is `None`. You must follow links from the head to reach later nodes.

A Python `list` is a dynamic array, so index access such as `items[3]` is O(1). A linked list has no direct indexing; finding an item requires walking the chain and takes O(n) time in the worst case. Inserting after a node you already have takes O(1) pointer work. Deleting takes O(1) if you already have the node before the one to remove; finding that predecessor can take O(n). Python programmers usually use built-in lists, while linked lists are common interview exercises about reference updates.

## Node class and traversal

```python
class Node:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next

head = Node(1, Node(2, Node(3)))
cur = head
while cur:
    print(cur.val)
    cur = cur.next
```

Output:

```text
1
2
3
```

`class Node:` defines a type for making node objects. `__init__` is the initializer Python calls when `Node(...)` creates an object. `self` refers to that new object. `val` is the stored value; `next=None` gives `next` a default of `None`, the marker for “no next node.” The assignments `self.val = val` and `self.next = next` store those attributes on the object.

The nested expression `Node(1, Node(2, Node(3)))` is evaluated from the inside out: create node 3 (whose next is `None`), create node 2 pointing to node 3, then node 1 pointing to node 2. `head` refers to node 1:

```text
head → [1 | next] → [2 | next] → [3 | None]
```

`cur = head` makes another reference to the first node. `while cur:` repeats while `cur` is not `None`. The body prints the current node's value, then `cur = cur.next` advances to the next node. When `cur` advances past node 3, it becomes `None` and the loop stops. Moving `cur` does not move `head`. Traversal takes **O(n) time** and **O(1) extra space**.

## Iterative reversal

Reversing a linked list changes the direction of every `next` reference. The iterative method walks through the nodes and rewires each link as it goes.

```python
def reverse_iterative(head):
    prev = None
    cur = head

    while cur:
        next_node = cur.next
        cur.next = prev
        prev = cur
        cur = next_node

    return prev

def values(head):
    result = []
    while head:
        result.append(head.val)
        head = head.next
    return result

head = Node(1, Node(2, Node(3)))
head = reverse_iterative(head)
print(values(head))
```

Output:

```text
[3, 2, 1]
```

`prev` marks the already-reversed part and starts as `None`, because the original head will become the new tail. `cur` marks the next original node to process. Each iteration does four things:

1. `next_node = cur.next` saves the rest of the original chain. This must happen before changing the link, or the remaining nodes would no longer be reachable from `cur`.
2. `cur.next = prev` reverses the current node's link.
3. `prev = cur` moves the start of the reversed part forward.
4. `cur = next_node` advances through the saved original chain.

When `cur` reaches `None`, `prev` is the new head. Return it and assign it back with `head = reverse_iterative(head)`, because the original head is now the tail. `values` is a helper that walks the list and collects values for display. The reversal mutates the nodes in place, takes **O(n) time**, and uses **O(1) extra space**. `None` is the correct end marker; `0` is not a node reference.

## Recursive reversal

```python
def reverse_recursive(head):
    if head is None or head.next is None:
        return head

    new_head = reverse_recursive(head.next)
    head.next.next = head
    head.next = None
    return new_head

head = Node(1, Node(2, Node(3)))
head = reverse_recursive(head)
print(values(head))
```

Output:

```text
[3, 2, 1]
```

The **base case** returns an empty list (`head is None`) or a one-node list (`head.next is None`), both already reversed. Otherwise, `reverse_recursive(head.next)` reverses the suffix and returns its new head, saved as `new_head`. As the calls return, `head.next.next = head` points the next node back to `head`. Then `head.next = None` removes the old forward link, making the original `head` the tail. `return new_head` keeps the new head from the base case.

For `1 → 2 → 3`, recursion reaches node 3 first. As calls return, node 3 points to 2, and node 2 points to 1; node 1's next becomes `None`. The result is `3 → 2 → 1 → None`. This takes **O(n) time** and **O(n) call-stack space**. A long list can exceed Python's recursion limit; iterative reversal uses constant extra space and avoids that recursion-depth risk.

## Dummy (sentinel) node

A **dummy** or **sentinel** node is a helper node placed before the actual head. It can simplify insertions or deletions near the front because the real head always has a predecessor: the dummy. It is not part of the list's actual values. When using one, the real head is usually `dummy.next`.
