# Stacks, queues, linked lists, searching, sorting

## Summary

- **Binary search** repeatedly halves a sorted, indexable range. Its loop invariant and window boundaries must agree.
- **Stack:** LIFO, last in first out. **Queue:** FIFO, first in first out.
- **Array/Python list:** fast indexing. **Linked list:** follow references from the head; rewiring known links is cheap.
- **Merge sort:** reliably O(n log n), stable, and uses O(n) extra space.
- **Quicksort:** O(n log n) on average and O(n²) in the worst case; partition details and pivot choice matter.
- Python's built-in `sorted()` and `list.sort()` use stable Timsort and are usually the right choice in application code.

## Analogy

- **Binary search:** finding a word in a dictionary by opening near the middle and discarding the half that cannot contain it.
- **Stack:** a pile of plates; the last plate placed on top is the first one removed.
- **Queue:** a line of people; the first person to join is served first.
- **Linked list:** a treasure hunt where each clue tells you where the next clue is. You cannot jump directly to clue number 10.
- **Merge sort:** sort two smaller piles, then merge them by repeatedly taking the smaller top item.
- **Quicksort:** choose a divider (pivot), group smaller and larger items around it, then sort each group.

## Problem it solves and where it's used

- **Binary search:** efficient lookup in sorted arrays and finding a boundary in a monotonic range. It needs sorted data and O(1) index access.
- **Stacks:** matching nested brackets, undo, backtracking, function calls, and depth-first search.
- **Queues:** processing in arrival order and breadth-first search. Use `collections.deque` for efficient operations at both ends.
- **Linked lists:** interview practice for reference and pointer reasoning; a hash map plus doubly linked list is a common basis for an LRU cache. Python's built-in `list` is a dynamic array, and `deque` usually covers efficient end operations.
- **Sorting:** organize data and prepare it for later operations. In production Python, prefer `sorted()` or `.sort()` unless a specialized algorithm is needed.

## Gotchas

### Binary search

- `<` with a closed window can skip the last candidate: searching `[5]` for `5` would return `-1` if the loop never runs.
- `<=` with `hi = mid` can repeat forever: searching `[1]` for `0` can keep the same window.
- `lo = mid` instead of `mid + 1` can leave `lo` unchanged and loop forever.
- Never mix window styles. State what the interval means before choosing the loop condition or updates.
- For a closed interval `[lo, hi]`, `while lo <= hi` pairs with `hi = mid - 1` and `lo = mid + 1`. For a half-open interval `[lo, hi)`, `while lo < hi` commonly pairs with `hi = mid` and `lo = mid + 1`.
- A linked list is not a good binary-search input: walking to each midpoint costs O(n), removing the random-access advantage.

### Stacks and queues

- `pop()` on an empty list raises `IndexError`. Check emptiness first or catch that specific exception.
- In `if not stack or stack.pop() != expected:`, put the empty check on the left: `or` short-circuits, so `pop()` is not called when the stack is empty.
- `stack[-1]` is the top of a list used as a stack; `stack[0]` is the bottom. Peeking with `stack[-1]` also requires a nonempty stack.
- `list.pop(0)` is O(n), because the remaining items shift. Use `deque.popleft()` for a queue.
- “Amortized O(1)” means the average cost per operation over a sequence is O(1), even if an occasional operation takes longer.
- `list.sort()` mutates the list and returns `None`; do not assign its result back to the list variable.

### Valid parentheses, classes, and min stack

- The dictionary direction determines how membership works. With closer-to-opener mapping, `ch in pairs` detects closers; with opener-to-closer mapping, it detects openers. Keep the push and comparison logic consistent with the chosen direction.
- In the common closer-to-opener version, push openers. For a closer, fail if the stack is empty or if the popped opener differs from `pairs[ch]`. After the loop, `return not stack` catches leftover openers.
- The `else` in a valid-parentheses loop should belong to the outer `if` that distinguishes closers from openers.
- Return `False` on a mismatch, not on a match. There are two failure cases: an unmatched or wrong opener when a closer arrives, and openers left over at the end.
- Python syntax gotchas: no colon after `return`; every `if __name__ == "__main__":` line needs an indented body.
- Initialize persistent instance data on `self` inside `__init__`. Parameters only exist for that call.
- Do not assign to `self.<method_name>`; that hides the method with an instance attribute.
- For an O(1) min stack, save `(value, min_so_far)` with every push. On pop, remove that saved minimum too; the entry below already has the right minimum. Do not recompute by scanning.
- For `self.items[-1] == (value, min_so_far)`, index `[0]` is the value and `[1]` is the minimum so far. `self.items.pop()[0]` indexes the pair returned by `pop()`.
- Pass a method such as `s.get_min` without parentheses when a helper should call it later; `s.get_min()` calls it immediately.

### Queue implemented with two stacks

- `in_stack` receives enqueue/push operations. When `out_stack` is empty, move every item from `in_stack` to `out_stack`; reversing the order puts the oldest item on top.
- Pour only when `out_stack` is empty. Pouring while it still has older items can put new items ahead of them.
- Check whether the queue is empty after refilling, since the refill may provide an item.
- `empty()` must check both stacks.
- Each item moves from `in_stack` to `out_stack` at most once, so n queue operations take O(n) total transfer work and operations are amortized O(1).
- A one-`deque` stack variation can rotate the older items after each push, putting the newest item at the front. This variation is listed for recognition; it is not covered by the current lab examples.

### Linked lists

- Save `next` before overwriting a node's link, or the rest of the list becomes unreachable.
- `cur = cur.next` moves your traversal reference; `cur.next = x` rewires the list.
- Handle empty and single-node lists. In reversal, the returned node is the new head, so assign it back to `head`.
- `while cur:` processes each node and stops when `cur` becomes `None`. `while cur.next:` stops while `cur` is the last node; it does not process that last node in the loop body.
- Recursive reversal needs both `head.next.next = head` and `head.next = None`. Leaving out the latter keeps the old forward link and creates a cycle.
- In recursive reversal, `new_head` is returned unchanged at every stack level. The base case returns the last node, which becomes the new head.
- A dummy/sentinel node sits before the real head and helps avoid special cases when inserting or deleting at the front.

### Sorting

- Quicksort needs a base case for zero or one item and must place equal values in a handled partition. Three-way partitioning helps when there are many duplicates.
- In Lomuto partition, `j` scans each item. `i` marks the end of the `<= pivot` zone and advances when `j` finds a value in that zone.
- `a[j] <= pivot` sends equal values to the left partition; using `<` sends them to the right. Either can be correct, but two-way partition schemes can perform poorly when many items equal the pivot. Three-way partitioning groups `<`, `==`, and `>` separately.
- In Lomuto partition, a swap when `i == j` is a harmless self-swap. The final pivot swap, often `a[i + 1], a[hi] = a[hi], a[i + 1]`, puts the pivot in its final position.
- The recursive caller passes the new bounds: `quicksort(lo, p - 1)` and `quicksort(p + 1, hi)`. The pivot at `p` is already final and excluded.
- A bad pivot can produce O(n²) quicksort time. Random or median-of-three pivots make poor splits less likely; they do not remove the theoretical worst case.
- Merge sort's comparisons and ordering happen in `merge`; splitting only divides the input. Append/extend the leftover elements after one half runs out.
- In a stable merge, use `<=` so ties are taken from the left half first. Using `<` takes from the right on ties and can break stability.
- Merge sort needs O(n) extra space because it writes merged results into additional lists.
- A `key=` argument takes a function, such as `lambda i: i["sev"]`, not a precomputed value. `reverse=True` reverses the sort order while preserving stability among equal keys; it is not a way to reverse just one field inside a compound key.
- Sorting incomparable mixed key types, such as `None` and `int`, raises `TypeError` in Python 3. Convert keys to a consistent comparable form or handle missing values explicitly.

## Complexity or trade-offs

| Structure or operation | Typical complexity | Notes |
| --- | --- | --- |
| Binary search | O(log n) time, O(1) iterative space | Requires sorted data and O(1) indexing. |
| List index access | O(1) | Python list is a dynamic array. |
| List search (`x in items`) | O(n) | Scans items until a match or end. |
| Set membership / dict lookup | O(1) average | Hashing; worst case can be O(n). |
| Stack with list `append` / `pop` at end | O(1) amortized | Empty `pop` raises `IndexError`. |
| Queue with `deque.append` / `popleft` | O(1) | Avoid `list.pop(0)`, which is O(n). |
| Array/list insert at front | O(n) | Existing elements shift. |
| Linked-list search | O(n) | Must follow links from head. |
| Insert after a held linked-list node | O(1) | Finding the node may still cost O(n). |
| Iterative linked-list reversal | O(n) time, O(1) space | Rewire each link once. |
| Recursive linked-list reversal | O(n) time, O(n) stack space | Long inputs can hit Python's recursion limit. |
| Merge sort | O(n log n) time, O(n) extra space | Stable when ties take from the left. |
| Quicksort | O(n log n) average; O(n²) worst | In-place versions use O(log n) average stack, O(n) worst stack. |
| Python `sorted` / `.sort()` | O(n log n) worst | Stable Timsort; close to O(n) on nearly sorted data. |

For a queue built from two stacks, each individual transfer can be O(n), but each item is transferred at most once. Over n operations the total transfer cost is O(n), giving amortized O(1) per operation.

## Interview questions with my answers

Use these short answers as a starting point. State assumptions out loud, especially input order, boundary meaning, and whether a complexity is average or worst case.

### Binary search

| Question | Key points |
| --- | --- |
| What is the loop invariant? | If the target exists, it is inside the current search window `[lo, hi]`. Every update shrinks the window without breaking that statement. |
| What does binary search require? | Sorted input and O(1) index access. |
| Why not binary search a linked list? | Reaching a midpoint costs O(n), so repeated midpoint access removes the speed advantage. |
| `<=` or `<` in the loop condition? | Match the interval definition. Closed `[lo, hi]`: `while lo <= hi`, update with `mid + 1` or `mid - 1`. Half-open `[lo, hi)`: commonly `while lo < hi`, with `hi = mid`. |
| How do you handle duplicates? | Use lower bound for the first matching position or upper bound for the position after the last. Python's `bisect_left` and `bisect_right` implement these insertion-point searches. |
| What is the complexity? | O(log n) time and O(1) extra space for an iterative implementation. |

### Stacks and queues

| Question | Key points |
| --- | --- |
| Why is `list.pop(0)` a poor queue operation? | It shifts every remaining item, so it takes O(n). Use `collections.deque.popleft()`, which is O(1). |
| Which structure fits “match the most recent unclosed opener”? | A stack (LIFO). Undo histories, call stacks, and browser back behavior also fit stacks. |
| How does valid parentheses work? | Push openers. For a closer, check that the stack is nonempty, pop and compare with the required opener; return `False` on mismatch. At the end, `return not stack`. O(n) time and O(n) space. |
| What are the two failure moments? | A closer arrives with nothing open or with the wrong opener on top; or opening brackets remain after the scan. |
| How do you make a min stack O(1)? | Store `(value, min_so_far)` for every entry. Popping removes that saved minimum, and the entry below already records the right minimum. |
| What does amortized O(1) mean? | Average cost per operation across a long sequence is O(1), even if one operation is expensive. |
| How do you implement a queue with two stacks? | `in_stack` receives new items. When `out_stack` is empty, pour all items from `in_stack` into it; reversing order puts the oldest on top. |
| Why is the two-stack queue amortized O(1)? | Each item is poured at most once, so n operations require O(n) total transfer work. |
| When do you pour? | Only when `out_stack` is empty. |
| How can one `deque` implement a stack? | After a push, rotate the older items behind the new one so the newest is at the front. This is a variation, not covered in the current examples. |

### Arrays and linked lists

| Question | Key points |
| --- | --- |
| Array vs linked list? | Array/list: O(1) indexing and O(n) front insertion. Linked list: O(1) insertion after a node you already hold, O(n) to find a node. Searching is O(n) for both. |
| What is the memory trick? | Array = Access is fast. Linked list = Locate by walking. |
| What is a dummy node for? | It removes special cases for an empty list and changes to the head by giving the real head a predecessor. |
| Why are linked lists rare in Python? | `list` is a dynamic array, while `deque` covers efficient operations at both ends. Linked lists remain useful in interview questions and structures such as LRU caches (hash map plus doubly linked list). |
| How do you reverse iteratively? | `nxt = cur.next`, `cur.next = prev`, `prev = cur`, `cur = nxt`. O(n) time, O(1) extra space. |
| How do you reverse recursively, and what is the trade-off? | Recurse on `head.next`, then set `head.next.next = head` and `head.next = None`. O(n) time and O(n) call-stack space; long lists risk Python's recursion limit. |
| In recursive reversal, what does `new_head` do? | It is returned unchanged. The base case returns the last node, and each recursive level passes it up. |

### Sorting and Python sort

| Question | Key points |
| --- | --- |
| Why is merge sort O(n log n), and what space does it use? | About log n split levels, with O(n) merge work per level. It uses O(n) extra space. |
| What is quicksort's complexity? | O(n log n) average and O(n²) worst case. |
| When does quicksort reach O(n²)? | Repeatedly poor pivots create one large and one tiny partition. For example, sorted or reversed data with a last-item pivot. Random or median-of-three pivots make this less likely. |
| Which is stable? | Merge sort can be stable; classic in-place quicksort is not. Python's built-in sort is stable. |
| What is stability, and why does it matter? | Equal-key items retain original relative order. This supports multi-pass sorting: secondary key first, primary key second. |
| What makes merge sort stable? | On equal values, `<=` selects from the left half first. |
| Why does merge sort use O(n) extra space? | It writes the merged output into separate temporary lists. |
| What space does quicksort use? | Classic in-place quicksort uses O(log n) call-stack space on average and O(n) in the worst case. List-building quicksort variants allocate additional lists. |
| Where does sorting work happen in merge sort? | In the merge step. Splitting only divides the input. |
| What do `i` and `j` do in Lomuto partition? | `j` scans the range; `i` marks the end of the `<= pivot` zone and advances when `j` finds a value for that zone. |
| Why use `a[j] <= pivot`? | It assigns values to a partition. `<=` sends equals left; `<` sends them right. Either can be correct, though two-way partitioning can be slow with many duplicates; three-way partitioning handles them together. |
| How does quicksort know its next `hi`? | The caller passes it: `quicksort(lo, p - 1)` and `quicksort(p + 1, hi)`. The pivot at `p` is final and excluded. |
| `sorted` vs `list.sort()`? | `sorted` returns a new list. `.sort()` changes a list in place and returns `None`. Both use stable Timsort, with O(n log n) worst-case time. |
| What is the complexity of `x in list` vs `x in set`? | List membership is O(n). Set membership and `d[key]` lookup are O(1) on average (hash-table worst case can be O(n)). |
