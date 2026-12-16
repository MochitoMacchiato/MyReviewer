# Recursion and the call stack

A **recursive function** solves a problem by calling itself on a smaller version of the same problem. Every recursive function needs two parts:

- a **base case**, where it returns an answer directly without calling itself
- a **recursive case**, which calls itself on an input that moves toward the base case

Each function call, recursive or not, gets a **stack frame**: a record holding that call's local variables and the **return address** (where to resume once the call finishes). Frames go onto the **call stack**, a LIFO stack. A call **pushes** a frame, and a return **pops** it. Python allows about **1000 frames** (CPython's default limit) and raises `RecursionError` past that. Python has **no tail-call optimization**, so recursion depth `d` always costs **O(d) space**.

The concept card has no code of its own. Every example below is an **added example**, and each says why it helps.

## Base case and recursive case

*Added example: shows the two required parts in the smallest possible function.*

```python
def factorial(n):
    if n <= 1:                    # base case
        return 1
    return n * factorial(n - 1)   # recursive case

print(factorial(4), factorial(1), factorial(0))
```

Output:

```text
24 1 1
```

`factorial(4)` cannot compute `4 * ...` until `factorial(3)` returns. That call waits on `factorial(2)`, which waits on `factorial(1)`. `factorial(1)` reaches the base case and returns `1` without calling itself. The waiting calls then finish in reverse order:

```text
PUSH (going down)                     POP (coming back up)
factorial(4) waits on 4 * f(3)        f(1) returns 1
  factorial(3) waits on 3 * f(2)      f(2) returns 2 * 1 = 2
    factorial(2) waits on 2 * f(1)    f(3) returns 3 * 2 = 6
      factorial(1) base case          f(4) returns 4 * 6 = 24
```

Each frame has its **own** `n`. They don't overwrite each other. At the deepest point, `factorial(n)` has `n` frames on the stack, so it takes **O(n) time** and **O(n) stack space**.

Write the base case as `n <= 1`, not `n == 1`. With `== 1`, `factorial(0)` would call `factorial(-1)`, `factorial(-2)`, and so on. It would never reach the base case and would end in `RecursionError`. This version returns `1` for negative inputs, which is mathematically undefined, so real code should validate `n`.

## Watching frames push and pop

*Added example: the call stack is invisible, so this prints on entry and exit to show its LIFO order.*

```python
def countdown(n, depth=0):
    print("  " * depth + f"push countdown({n})")
    if n == 0:
        print("  " * depth + "base case hit")
    else:
        countdown(n - 1, depth + 1)
    print("  " * depth + f"pop  countdown({n})")

countdown(3)
```

Output:

```text
push countdown(3)
  push countdown(2)
    push countdown(1)
      push countdown(0)
      base case hit
      pop  countdown(0)
    pop  countdown(1)
  pop  countdown(2)
pop  countdown(3)
```

- `depth=0` is a **default parameter**. The first call can leave it out, and each recursive call passes `depth + 1`. It's used only for indentation.
- `"  " * depth` repeats a two-space string `depth` times. `f"push countdown({n})"` is an **f-string**, which inserts the value of `n` into the text.
- The `pop` line prints just before its frame returns. `countdown(0)` was pushed last and popped first, which shows the call stack is LIFO.
- Code **before** the recursive call runs on the way down. Code **after** it runs on the way back up, in reverse order. Recursive linked-list reversal (Day 3) depends on this: it rewires links after the recursive call returns.

## Missing base case and the recursion limit

*Added example: shows what Python does when recursion never stops.*

```python
import sys

print(sys.getrecursionlimit())

def no_base_case(n):
    return no_base_case(n + 1)

try:
    no_base_case(0)
except RecursionError as e:
    print("RecursionError:", e)
```

Output:

```text
1000
RecursionError: maximum recursion depth exceeded
```

`sys` is a standard-library module for interpreter settings. `sys.getrecursionlimit()` returns the maximum frame depth, which is 1000 by default in CPython. `no_base_case` has no stopping condition, so it keeps pushing frames until Python stops it. `try`/`except RecursionError as e` catches the error and binds it to `e`, and printing `e` shows the message. The exact wording can vary slightly between Python versions. `RecursionError` is a subclass of `RuntimeError`.

If you don't catch it, the program stops with a long traceback of repeated lines. That pattern usually means recursion that never ends: a missing base case, or a recursive case that doesn't move toward it.

## Tail calls are not optimized in Python

*Added example: shows that correct recursion can still fail if it goes too deep, even when written as a tail call.*

```python
def sum_to(n, total=0):
    if n == 0:
        return total
    return sum_to(n - 1, total + n)   # tail call

def sum_to_iter(n):
    total = 0
    while n > 0:
        total += n
        n -= 1
    return total

print(sum_to(100))
try:
    print(sum_to(5000))
except RecursionError:
    print("RecursionError at depth 5000")
print(sum_to_iter(5000))
```

Output:

```text
5050
RecursionError at depth 5000
12502500
```

A **tail call** is a call that is the very last action of a function: nothing is left to do after it returns. `sum_to` carries the running total in a parameter so the recursive call can be a tail call. Some languages apply **tail-call optimization (TCO)** and reuse the current frame for a tail call, which makes the recursion use O(1) space. Python never does this. Each call keeps its frame until it returns, so `sum_to(5000)` needs about 5000 frames and fails, even though its logic is correct.

The loop version `sum_to_iter` takes **O(n) time** and **O(1) extra space**, with no depth limit. `sys.setrecursionlimit(n)` can raise the limit, but setting it very high can crash the interpreter with a real stack overflow instead of a catchable `RecursionError`. For deep **linear** recursion, where each call makes one smaller call, a loop is usually the better choice in Python.

## Where recursion fits: nested data

*Added example: shows the case where recursion is clearer than a loop, a structure that branches and nests.*

```python
def total_size(item):
    if isinstance(item, int):                        # base case: a file
        return item
    return sum(total_size(child) for child in item)  # recursive case: a folder

folder = [10, [20, 30], [5, [1, 2]]]
print(total_size(folder))
```

Output:

```text
68
```

An `int` stands for a file size, and a `list` stands for a folder holding files and folders. `isinstance(item, int)` checks whether `item` is an integer. `(total_size(child) for child in item)` is a **generator expression**: it yields each child's size one at a time, and `sum()` adds them up. The result is `10 + (20 + 30) + (5 + (1 + 2)) = 68`.

The code matches the definition: "a folder's size is the sum of its children's sizes." Time is **O(total items)**. Stack depth matches the **nesting depth**, not the item count. Here it's 4 frames: the outer folder, `[5, [1, 2]]`, `[1, 2]`, then `1`.

The function assumes every item is an `int` or a `list`. A `str` or `float` would go to the recursive case and fail. The generator expression also adds its own frame at each level, so very deep nesting reaches the limit sooner than the nesting depth alone suggests. An iterative version would need an explicit stack list. Recursion uses the call stack to do that bookkeeping for you.

## Recursion vs iteration at a glance

| Situation | Better choice in Python | Why |
|---|---|---|
| Repeat a step n times in a line (sum, factorial, walk a list) | Loop | O(1) space, no depth limit, no TCO to help recursion |
| Trees, nested data, divide and conquer (merge sort, DFS) | Recursion | Code mirrors the structure; depth is usually small (e.g. O(log n) for balanced trees) |
| Branching structure that may be very deep | Loop with an explicit stack | Same logic as recursion without hitting the 1000-frame limit |

## Interview checks

- Name the base case first, then show how each call moves toward it.
- Check small inputs: 0, 1, empty list, negative numbers.
- Give space as **O(max depth)** for the call stack, separate from any data structures you build.
- In Python, mention the ~1000-frame limit and the lack of TCO when the input could be large.
- Be ready to convert recursion to iteration by replacing the call stack with your own `stack = []`.

# Binary trees and traversals

A **binary tree** is a set of nodes where each node holds a value and has **at most two** children, `left` and `right`. A missing child is `None`. A **traversal** visits every node exactly once. The two traversal families differ only in the **order** of the visits.

```text
        4          <- root
      /   \
     2     6
    / \     \
   1   3     7     <- leaves: 1, 3, 7
```

| Term | Meaning | In this tree |
|---|---|---|
| **Root** | The top node; it has no parent | `4` |
| **Leaf** | A node with no children | `1`, `3`, `7` |
| **Subtree** | A node plus everything below it | `2`'s subtree is `{2, 1, 3}` |
| **Height** | Number of **nodes** on the longest root-to-leaf path | 3 (e.g. `4 → 2 → 1`) |
| **BST** | For every node: all left-subtree values are smaller, all right-subtree values are larger | This tree is a BST |

Height has two common definitions. The card counts **nodes**, so a single node has height 1. Many textbooks and LeetCode count **edges**, which gives a single node height 0 and this tree height 2. In an interview, say which one you're using.

The concept card provided the preorder/inorder example. All other examples here are **added** to explain its syntax or to cover the rest of the card.

## Tree node with `@dataclass`

*Added example: explains the syntax the provided example depends on. Later sections reuse this `TreeNode` and `root`.*

```python
from dataclasses import dataclass
from typing import Optional

@dataclass
class TreeNode:
    val: int
    left: Optional["TreeNode"] = None
    right: Optional["TreeNode"] = None

root = TreeNode(4, TreeNode(2, TreeNode(1), TreeNode(3)),
                   TreeNode(6, None, TreeNode(7)))

print(root.val, root.left.val, root.right.right.val)
print(root.left.left)
print(root.right.left)
print(TreeNode(1) == TreeNode(1))
```

Output:

```text
4 2 7
TreeNode(val=1, left=None, right=None)
None
True
```

- `@dataclass` is a **decorator**: the `@` line modifies the class defined right below it. `dataclass`, from the standard-library `dataclasses` module, reads the annotated fields and generates `__init__`, `__repr__` (readable printing) and `__eq__` (`==` compares field values). Without it, `TreeNode(1) == TreeNode(1)` would be `False`, because plain objects compare by identity. It's equivalent to writing the Day-3 `Node` style by hand:

  ```python
  class TreeNode:
      def __init__(self, val, left=None, right=None):
          self.val = val
          self.left = left
          self.right = right
  ```

- `val: int` is a **type annotation**. It documents the expected type, but Python doesn't enforce it at runtime.
- `Optional["TreeNode"]` means "a `TreeNode` or `None`." The quotes make it a **forward reference**: while the class body is running, the name `TreeNode` doesn't exist yet. Without the quotes, Python raises `NameError`.
- `= None` makes both children optional, so `TreeNode(1)` is a leaf.
- The constructor arguments are positional: `(val, left, right)`. In `TreeNode(6, None, TreeNode(7))` the `None` is required, otherwise `7` would become the **left** child. `TreeNode(6, right=TreeNode(7))` is the keyword equivalent.
- The nested expression builds the tree inside out: leaves first, parents next, root last.

The generated `__repr__` and `__eq__` walk the whole tree recursively. Printing or comparing a very deep tree can therefore raise `RecursionError`.

## Preorder and inorder (DFS)

*Provided example.*

```python
def preorder(node, out):
    if node is None:            # base case: empty subtree
        return out
    out.append(node.val)
    preorder(node.left, out)
    preorder(node.right, out)
    return out

def inorder(node):
    if node is None:
        return []
    return inorder(node.left) + [node.val] + inorder(node.right)

print(preorder(root, []))   # [4, 2, 1, 3, 6, 7]
print(inorder(root))        # [1, 2, 3, 4, 6, 7]
```

Output:

```text
[4, 2, 1, 3, 6, 7]
[1, 2, 3, 4, 6, 7]
```

**Depth-first search (DFS)** follows one branch all the way down before backing up. Recursion handles the backing up: the call stack remembers which node to return to.

`preorder` visits in the order **node, left, right**. The base case `node is None` means an empty subtree with nothing to visit. Leaves need no special handling, because their children are `None` and those calls return immediately. Trace of the appends:

```text
visit 4 → go left
    visit 2 → go left
        visit 1 → both children None → back up
    2 goes right
        visit 3 → back up
4 goes right
    visit 6 → left None, go right
        visit 7
out = [4, 2, 1, 3, 6, 7]
```

`preorder` uses an **accumulator**: every call appends to the **same** list `out`. The return values of the two recursive calls are ignored, and only the top-level `return out` reaches the caller. Pass a fresh `[]` each time. Don't write `def preorder(node, out=[])`. A mutable default is created once, when the function is defined, and shared by every call, so a second `preorder(root)` would return 12 values.

`inorder` visits in the order **left, node, right**, and it builds a **new list** in each call. `+` concatenates the left result, a one-item list holding this node, and the right result. It reads like the definition, but every `+` copies list items. That makes about **O(n log n)** total work on a balanced tree and **O(n²)** on a skewed one. The accumulator style is a true **O(n)**.

**Inorder on a BST returns the values sorted.** At every node, everything smaller (the left subtree) is listed before the node and everything larger (the right subtree) after it.

Both functions use **O(h)** call-stack space, one frame for each level along the current path.

## Postorder (DFS)

*Added example: completes the three DFS variants.*

```python
def postorder(node, out):
    if node is None:
        return out
    postorder(node.left, out)
    postorder(node.right, out)
    out.append(node.val)        # node visited last
    return out

print(postorder(root, []))
```

Output:

```text
[1, 3, 2, 7, 6, 4]
```

Postorder visits in the order **left, right, node**. Compared with `preorder`, only the `append` line moved. A node is recorded after both of its subtrees finish, so children always come before their parent and the root comes last. Use it for **bottom-up** work: computing sizes or heights, evaluating expression trees, and deleting or freeing nodes.

| Traversal | Order | Result here | Typical use |
|---|---|---|---|
| Preorder | node, left, right | `[4, 2, 1, 3, 6, 7]` | Copy or serialize a tree, print a hierarchy |
| Inorder | left, node, right | `[1, 2, 3, 4, 6, 7]` | Sorted output from a BST |
| Postorder | left, right, node | `[1, 3, 2, 7, 6, 4]` | Bottom-up computation, deletion |
| Level order (BFS) | level by level, left to right | `[4, 2, 6, 1, 3, 7]` | "By level" or "nearest first" problems |

The names say where the **node** goes relative to its children: **pre** = before, **in** = between, **post** = after.

## Count and height: the tree-recursion template

*Added simpler examples: most tree problems follow this pattern.*

```python
def count(node):
    if node is None:
        return 0
    return 1 + count(node.left) + count(node.right)

def height(node):
    if node is None:
        return 0
    return 1 + max(height(node.left), height(node.right))

print(count(root), height(root), height(TreeNode(9)), height(None))
```

Output:

```text
6 3 1 0
```

The template is: give the answer for `None` (the base case), recurse on `left` and `right`, then **combine** the two results with the current node. `count` adds both sides plus 1 for the current node. `height` takes the `max` of the two sides plus 1, because only the taller side determines the longest path. The longest path here has 3 nodes (`4 → 2 → 1`, `4 → 2 → 3`, or `4 → 6 → 7`).

This `height` counts nodes, matching the card. To count edges instead, return `-1` for `None`. Both functions are **O(n) time** and **O(h) space**.

## Level order (BFS) with a queue

*Added example: covers the BFS family from the card.*

```python
from collections import deque

def level_order(root):
    if root is None:
        return []
    out = []
    q = deque([root])
    while q:
        node = q.popleft()          # take from the front (FIFO)
        out.append(node.val)
        if node.left is not None:
            q.append(node.left)     # add children to the back
        if node.right is not None:
            q.append(node.right)
    return out

print(level_order(root))
```

Output:

```text
[4, 2, 6, 1, 3, 7]
```

**Breadth-first search (BFS)** visits nodes level by level, using a **queue** instead of recursion. `deque([root])` starts the queue with the root. Each pass removes the front node, records it, and adds its children to the back:

```text
queue [4]        → pop 4, add 2, 6
queue [2, 6]     → pop 2, add 1, 3
queue [6, 1, 3]  → pop 6, add 7
queue [1, 3, 7]  → pop 1, 3, 7 (no children)
queue []         → loop ends
```

Because the queue is FIFO, every node on one level leaves the queue before any node on the next level. If you swap in a stack (LIFO), the same loop goes deep first and becomes an iterative DFS. `popleft()` is O(1). Using `list.pop(0)` would be O(n) (Day 3). The `root is None` check handles an empty tree.

Time is **O(n)**. Space is **O(w)**, where `w` is the widest level. In a full tree the bottom level holds about half the nodes, so the worst case is O(n).

## BFS grouped by level

*Added example: a very common interview variant.*

```python
def levels(root):
    if root is None:
        return []
    result = []
    q = deque([root])
    while q:
        level = []
        for _ in range(len(q)):     # exactly the nodes on the current level
            node = q.popleft()
            level.append(node.val)
            if node.left is not None:
                q.append(node.left)
            if node.right is not None:
                q.append(node.right)
        result.append(level)
    return result

print(levels(root))
```

Output:

```text
[[4], [2, 6], [1, 3, 7]]
```

At the start of each `while` pass, the queue holds exactly one full level. `range(len(q))` is evaluated **once**, before the `for` loop starts. Children appended during the loop don't change how many times it runs, so they wait until the next pass. `_` is the conventional name for a loop variable you don't use. The same structure solves right-side view (last value of each level), zigzag order, maximum depth (the number of levels), and per-level averages.

## Checking the BST rule

*Added example: shows that the BST rule covers the whole subtree, not just a node's direct children.*

```python
def is_bst(node, low=float("-inf"), high=float("inf")):
    if node is None:
        return True
    if not (low < node.val < high):
        return False
    return (is_bst(node.left, low, node.val)
            and is_bst(node.right, node.val, high))

bad = TreeNode(5, TreeNode(3, None, TreeNode(6)))
print(is_bst(root), is_bst(bad))
```

Output:

```text
True False
```

```text
      5
     /
    3
     \
      6      <- greater than its parent 3 (fine), but inside 5's LEFT subtree (must be < 5)
```

A check that only compares each node with its direct children would accept `bad`. Instead, `low` and `high` carry the allowed range down the tree. Going left, the current value becomes the new **upper** bound. Going right, it becomes the new **lower** bound.

- `float("-inf")` and `float("inf")` are negative and positive infinity, so the root starts with no limits.
- `low < node.val < high` is a **chained comparison**, the same as `low < node.val and node.val < high`.
- Strict `<` rejects duplicates, which matches the card's "smaller" and "larger." Some BSTs allow duplicates on one side, so ask the interviewer.
- `and` short-circuits: if the left subtree is invalid, the right subtree isn't checked.

**O(n) time, O(h) space.** Another approach: a valid BST's inorder traversal is strictly increasing.

## Skewed trees: when O(h) becomes O(n)

*Added example: connects the card's O(h) space claim to Card 1's recursion limit.*

```python
chain = None
for v in range(2000):
    chain = TreeNode(v, None, chain)   # each new node's right child is the old chain

try:
    print(height(chain))
except RecursionError:
    print("RecursionError: recursive DFS on a 2000-deep tree")
print(len(level_order(chain)))
```

Output:

```text
RecursionError: recursive DFS on a 2000-deep tree
2000
```

The loop builds a right-leaning chain, `1999 → 1998 → … → 0`, without using recursion. Each node has one child, so the "tree" is really a linked list and **h = n = 2000**. Recursive `height` needs about one frame per level, which is beyond Python's ~1000-frame limit. Iterative `level_order` keeps nodes in a deque instead of on the call stack, so it works. Here the queue never holds more than one node.

| Tree shape | Height h | Recursive DFS space |
|---|---|---|
| Balanced (n = 2000) | about log₂ n ≈ 11 | Tiny; recursion is fine |
| Skewed (n = 2000) | n = 2000 | Exceeds Python's limit |

Fixes for deep trees: use an iterative DFS with an explicit stack list, or keep the tree balanced (self-balancing trees such as AVL and red-black trees do this automatically). Don't `print(chain)` either, because the dataclass `__repr__` is recursive too.

## Complexity at a glance

| Operation | Time | Space |
|---|---|---|
| Any traversal (pre/in/post/level) | O(n) | — |
| Recursive DFS | O(n) | O(h): log n balanced, n skewed |
| BFS with a deque | O(n) | O(w): widest level, up to about n/2 |
| `inorder` with list `+` | O(n log n) balanced, O(n²) skewed | O(n) output plus copies |
| `is_bst` with bounds | O(n) | O(h) |

## Interview checks

- Clarify the definitions: height in nodes or edges? Are duplicates allowed in the BST?
- Handle `None` first: the empty tree is the base case, so leaves need no special code.
- Choose DFS or BFS deliberately. "By level," "nearest," or "shortest in steps" points to BFS. Bottom-up answers (height, size, validity) point to postorder-style DFS.
- For BST validation, pass bounds down. Don't only compare a node with its direct children.
- Give space in terms of h, and mention that skewed trees make h = n (and hit Python's recursion limit).
- Use `deque.popleft()` for BFS, not `list.pop(0)`.

# Graphs as adjacency lists, BFS vs DFS

A **graph** is a set of **nodes** (also called **vertices**) connected by **edges**. A tree is a restricted graph: one root, no cycles, and one parent per node. A general graph drops all of those rules. Nodes can connect in any pattern, paths can loop back on themselves, and some nodes may not be connected to anything.

```text
      A
     / \
    B   C
   / \ /
  D   E          F      <- F has no edges
```

| Term | Meaning | In this graph |
|---|---|---|
| **Vertex / node** | One item in the graph | A–F, so V = 6 |
| **Edge** | A connection between two nodes | A–B, A–C, B–D, B–E, C–E, so E = 5 |
| **Neighbor** | A node one edge away | B's neighbors: A, D, E |
| **Directed edge** | One-way connection (like a follow) | none here |
| **Undirected edge** | Two-way connection (like a friendship) | all edges here |
| **Cycle** | A path that returns to its start | A → B → E → C → A |
| **Connected component** | A group of nodes that can all reach each other | `{A, B, C, D, E}` and `{F}` |

An **adjacency list** stores a graph as a dictionary that maps each node to a list of its neighbors. Each undirected edge is stored **twice**, once in each endpoint's list. A node with no edges still needs a key with an empty list.

The alternative is an **adjacency matrix**: a V × V table of True/False values. It answers "is there an edge between u and v?" in O(1) but always uses O(V²) memory. Most real graphs are **sparse** (few edges per node), so adjacency lists, at O(V + E) memory, are the usual choice.

The concept card provided the BFS/DFS example. All other examples here are **added** to build up to it or to cover the rest of the card.

## Building an adjacency list from edges

*Added example: graphs usually arrive as pairs of nodes. Building the dictionary yourself makes the structure concrete.*

```python
edges = [("A", "B"), ("A", "C"), ("B", "D")]

graph = {}
for u, v in edges:
    graph.setdefault(u, []).append(v)
    graph.setdefault(v, []).append(u)   # reverse edge -> undirected

directed = {}
for u, v in edges:
    directed.setdefault(u, []).append(v)

print(graph)
print(directed)
print(graph.get("E", []))
```

Output:

```text
{'A': ['B', 'C'], 'B': ['A', 'D'], 'C': ['A'], 'D': ['B']}
{'A': ['B', 'C'], 'B': ['D']}
[]
```

- `for u, v in edges` **unpacks** each tuple into two names.
- `graph.setdefault(u, [])` returns `graph[u]` if the key exists. Otherwise it stores a new empty list under `u` and returns that list. Either way, `.append(v)` has a list to add to. `collections.defaultdict(list)` does the same job automatically.
- The undirected version stores both directions. The directed version stores each edge once.
- In the directed version, `C` and `D` get **no keys**, because no edge starts at them. A traversal that reaches `D` and runs `directed["D"]` raises `KeyError`. Fix it by also calling `directed.setdefault(v, [])` for every edge, or by reading neighbors with `.get(node, [])`.
- Isolated nodes, like `F` in the card's graph, appear in no edge at all, so you have to add them explicitly.
- `graph.get("E", [])` returns the default `[]` instead of raising `KeyError`.
- Dictionaries keep insertion order (Python 3.7+), so keys print in the order they were first seen.

## BFS distances and recursive DFS

*Provided example.*

```python
from collections import deque

graph = {"A": ["B", "C"], "B": ["A", "D", "E"], "C": ["A", "E"],
         "D": ["B"], "E": ["B", "C"], "F": []}

def bfs_hops(start):
    dist = {start: 0}
    q = deque([start])
    while q:
        node = q.popleft()
        for nb in graph[node]:
            if nb not in dist:              # mark when ENQUEUING
                dist[nb] = dist[node] + 1
                q.append(nb)
    return dist

def dfs(node, seen):
    seen.add(node)
    for nb in graph[node]:
        if nb not in seen:
            dfs(nb, seen)
    return seen

print(bfs_hops("A"))             # {'A': 0, 'B': 1, 'C': 1, 'D': 2, 'E': 2}
print(sorted(dfs("A", set())))   # ['A', 'B', 'C', 'D', 'E']  (F unreachable)
```

Output:

```text
{'A': 0, 'B': 1, 'C': 1, 'D': 2, 'E': 2}
['A', 'B', 'C', 'D', 'E']
```

The card's graph is undirected: every edge appears in both endpoints' lists. `F` has an empty list, so it's a node with no edges.

### `bfs_hops`

**Breadth-first search (BFS)** explores outward in rings: first every node 1 hop away, then 2 hops, and so on. `dist` does two jobs. Its values are hop counts from `start`, and its keys act as the **visited set**. `nb` is short for *neighbor*. A newly found neighbor is one hop farther than the node that found it: `dist[nb] = dist[node] + 1`.

```text
dist={A:0}                                   queue [A]
pop A → B new (1), C new (1)                 queue [B, C]
pop B → A seen; D new (2), E new (2)         queue [C, D, E]
pop C → A seen; E seen (keeps 2)             queue [D, E]
pop D → B seen                               queue [E]
pop E → B, C seen                            queue []
```

**Mark when enqueuing.** E is a neighbor of both B and C. B sets `dist["E"]` first, so when C is processed, E is skipped. If nodes were marked only when popped, E would be queued twice, and on graphs with many paths a node could be queued many times. Marking at enqueue time keeps each node in the queue at most once.

**Why the first distance is the shortest:** BFS finishes every distance-1 node before any distance-2 node. A node's first discovery therefore comes along a shortest path. That only holds when **every edge costs the same**. Weighted graphs need **Dijkstra's algorithm**, which swaps the queue for a heap (a priority queue).

`F` doesn't appear in `dist` because it can't be reached from A. A node missing from the result means it's unreachable. The dictionary prints in insertion order, which here is BFS discovery order.

### `dfs`

**Depth-first search (DFS)** follows one path as far as it can before backtracking. `seen` is a **set**: an unordered collection with O(1) average `add` and `in` (hashing). Every call shares the **same** set object, the same accumulator idea as Card 2's `preorder(node, out)`. The function marks the current node **before** recursing, and that's what stops the A → B → A cycle.

```text
dfs(A) → mark A, go to B
  dfs(B) → mark B; A seen; go to D
    dfs(D) → mark D; B seen → return
  back in B → go to E
    dfs(E) → mark E; B seen; go to C
      dfs(C) → mark C; A, E seen → return
visit order: A, B, D, E, C
```

DFS reached C last, after going deep through B and E. BFS reached C in its first ring.

`set()` creates an empty set; `{}` creates an empty **dict**. Sets have no reliable order, so `sorted(...)` makes the printed output predictable. As a side effect, it hides the real visit order.

### Complexity and edge cases

- Both functions run in **O(V + E) time**. Each reachable node is processed once (V), and each neighbor list is scanned once. The total length of all lists is E (directed) or 2E (undirected), which is O(E) either way. The costs add instead of multiplying because no list is scanned more than once.
- Extra space is **O(V)** for `dist`/`seen` and the queue. Recursive DFS can also be up to V frames deep, so a long path of about 1000+ nodes raises `RecursionError`. Use the iterative version below.
- A start node that isn't a key in `graph` raises `KeyError`.

## Why the visited set is required

*Added example: shows what the card's warning about cycles means.*

```python
def dfs_no_seen(node):
    for nb in graph[node]:
        dfs_no_seen(nb)             # no check: revisits nodes forever

try:
    dfs_no_seen("A")
except RecursionError:
    print("RecursionError: A -> B -> A -> B -> ... never ends")
```

Output:

```text
RecursionError: A -> B -> A -> B -> ... never ends
```

A's first neighbor is B, and B's first neighbor is A, so the calls bounce back and forth until Python's frame limit stops them. Any undirected edge leads straight back to where it came from, so undirected graphs always need a visited set. Directed graphs need one whenever they can contain a cycle. Trees didn't need one because they have no cycles. A BFS without a visited set wouldn't crash with `RecursionError`. It would keep refilling the queue forever.

## Directed means one-way

*Added example: reachability depends on edge direction. Uses the provided `dfs` unchanged.*

```python
graph = {"A": ["B"], "B": ["C"], "C": []}    # A -> B -> C

print(sorted(dfs("A", set())))
print(sorted(dfs("C", set())))
```

Output:

```text
['A', 'B', 'C']
['C']
```

Each edge appears in only one list, so it can be followed in only one direction. From `A` you can follow `A → B → C`. `C` has no outgoing edges, so starting there reaches only itself. `C` still needs its key with `[]`, or `graph["C"]` would raise `KeyError`. Real directed graphs include follows, web links and task dependencies.

## Counting connected components

*Added example: puts the card's "connected component" definition into code. Uses the card's graph and the provided `dfs`.*

```python
graph = {"A": ["B", "C"], "B": ["A", "D", "E"], "C": ["A", "E"],
         "D": ["B"], "E": ["B", "C"], "F": []}   # card's graph again (previous block replaced it)

def count_components(graph):
    seen = set()
    count = 0
    for node in graph:              # loops over the dict's keys
        if node not in seen:
            dfs(node, seen)         # marks this node's whole component
            count += 1
    return count

print(count_components(graph))
```

Output:

```text
2
```

The loop starts at `A`, and one `dfs` call marks `A, B, C, D, E` (count = 1). Those nodes are skipped in later passes because they're already in `seen`. `F` is still unseen, so it starts a new component (count = 2). A node that is unseen at the start of a pass must belong to a new component. The total is still **O(V + E)** because the shared `seen` set means no node is explored twice. Isolated nodes count as their own component, which is another reason they need keys.

"Connected component" is defined for undirected graphs. Directed graphs have related ideas (weakly and strongly connected components). The interview version is "number of islands," where each land cell in a grid is a node and its up, down, left and right neighbors are its edges.

## Iterative DFS with an explicit stack

*Added example: avoids the recursion limit and shows that BFS and DFS differ by one line.*

```python
def dfs_iter(start):
    seen = set()
    order = []
    stack = [start]
    while stack:
        node = stack.pop()              # LIFO: newest first
        if node in seen:
            continue                    # duplicate copy already handled
        seen.add(node)
        order.append(node)
        for nb in reversed(graph[node]):
            if nb not in seen:
                stack.append(nb)
    return order

print(dfs_iter("A"))
```

Output:

```text
['A', 'B', 'D', 'E', 'C']
```

The loop has the same shape as BFS, but `stack.pop()` (newest first) replaces `q.popleft()` (oldest first). **That one change turns BFS into DFS.** `reversed(...)` pushes neighbors back to front so the **first** neighbor is popped first, matching the recursive visit order.

```text
stack [A]     → pop A, push C, B
stack [C, B]  → pop B, push E, D
stack [C, E, D] → pop D (no new neighbors)
stack [C, E]  → pop E, push C
stack [C, C]  → pop C
stack [C]     → pop C: already seen, continue
```

Here nodes are marked when **popped**, not when pushed, so a node can sit on the stack more than once (C does here). `continue` skips the extra copy and jumps to the next loop pass. Marking at push time would still reach every node, but not always in true depth-first order. `order` is a list, so it keeps the visit order that a set would lose. Time is **O(V + E)**, and there's no recursion limit because the stack is an ordinary list.

## BFS vs DFS at a glance

| | BFS | DFS |
|---|---|---|
| Container | Queue (`deque`, `popleft`) | Recursion or a list used as a stack (`pop`) |
| Exploration | Outward by distance, ring by ring | One path deep first, then backtrack |
| Marks visited | When enqueuing | Before recursing (recursive) or when popping (iterative above) |
| Best for | Fewest hops in an unweighted graph, "nearest first," by-level questions | Reachability, components, cycle detection, dependency ordering |
| Time | O(V + E) | O(V + E) |
| Extra space | O(V) | O(V); recursive depth can reach V |

Weighted shortest paths need Dijkstra's algorithm (BFS with a heap), not plain BFS. To return the actual shortest **path** and not just its length, store a `parent[nb] = node` entry when enqueuing, then walk backward from the target.

## Interview checks

- Ask: directed or undirected? Weighted or unweighted? Can the graph have cycles, or be disconnected?
- Build or confirm the adjacency list first, including keys for nodes with no outgoing edges.
- Always keep a visited set (or dict) unless the input is guaranteed to be a tree.
- "Shortest" or "fewest steps" with equal-cost edges points to BFS, marking on enqueue.
- For deep or large graphs in Python, use an iterative DFS with a stack to avoid `RecursionError`.
- State complexity as O(V + E) time and O(V) space, and explain why it's V + E, not V × E.
