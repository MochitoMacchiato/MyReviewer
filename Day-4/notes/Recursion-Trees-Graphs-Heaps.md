# Recursion, trees, graphs, heaps, memoization, backtracking

Topics marked **(skipped)** were not covered by today's concept cards; their notes come from the interview list and are kept for later review. Items marked **[today]** came up during today's practice.

## Summary

- **Recursion:** a function calls itself on a smaller input. It needs a **base case** (stop) and a **recursive case** (move toward the base case). Each call holds a stack frame until it returns, so space is O(max depth). Python stops at about 1000 frames with `RecursionError` and has no tail-call optimization.
- **Binary trees:** each node has at most two children. **DFS** (pre-, in-, postorder) goes deep first, usually with recursion; **BFS** (level order) goes level by level with a queue. Any traversal is O(n) time; recursive DFS is O(h) space, where h is O(log n) when balanced and O(n) when skewed. Inorder on a BST gives sorted order.
- **Graphs:** nodes joined by directed or undirected edges, usually stored as an adjacency list (`dict: node -> list of neighbors`). BFS (queue) explores by distance and finds fewest hops in an unweighted graph; DFS (recursion or stack) goes deep first. Both are O(V + E) and both need a visited set because graphs can have cycles.
- **Heaps (skipped):** a binary heap keeps the smallest item at `heap[0]`. Python's `heapq` is a min-heap: push/pop O(log n), peek O(1), heapify O(n). Common use: top-K in O(n log k).
- **Memoization and DP (skipped):** cache the answers to repeated subproblems. Naive Fibonacci is exponential; memoized or bottom-up Fibonacci is O(n).
- **Backtracking (skipped):** build a solution step by step with choose → explore → unchoose, recording copies of complete paths.

## Analogy

- **Call stack:** a stack of sticky notes. Each call writes a note ("I'm waiting on this answer, then I'll resume here") and puts it on top. The newest note must be finished and removed before the one below it can continue.
- **Base case:** the last Russian nesting doll, the one that doesn't open. Without it you'd keep opening forever.
- **Tree DFS:** exploring a cave system by always taking the next unexplored tunnel to its end before backing up to the last fork.
- **Tree / graph BFS:** ripples in a pond. Everything one ring out is reached before anything two rings out.
- **Visited set:** dropping breadcrumbs so you notice when you've walked in a circle.
- **Adjacency list:** each person's contact list. To find someone's friends, open their list; you don't scan a table of everyone versus everyone (that's the matrix).
- **Heap (skipped):** a hospital triage line. The most urgent patient is always at the front, but the rest of the line isn't fully sorted.
- **Memoization (skipped):** writing an answer on a sticky note the first time you work it out, so the next time you just read the note.
- **Backtracking (skipped):** trying outfits: put a piece on, see whether the rest works out, then take it off before trying the next piece.

## Problem it solves and where it's used

- **Recursion:** problems defined in terms of smaller copies of themselves: nested folders and JSON, divide-and-conquer sorts (merge sort, quicksort), tree and graph traversal, parsers and compilers. In Python, prefer a loop for deep linear recursion.
- **Trees:** hierarchies (file systems, the HTML DOM, org charts), syntax trees in compilers, sorted maps (BSTs; Java `TreeMap`, C++ `std::map`), database indexes (B-trees), and decision trees in ML. Preorder copies/serializes, inorder gives sorted BST output, postorder computes bottom-up or deletes, level order answers per-level questions.
- **Graphs:** social networks (BFS for "friends of friends"), maps and routing (BFS for hops, Dijkstra for weights), package and build dependencies (DFS for cycle detection and ordering), web crawlers, garbage collection (reachability from roots), and grid problems such as flood fill and number of islands (connected components).
- **Heaps (skipped):** priority queues: task schedulers, Dijkstra's shortest path, merging sorted streams, and top-K / "k largest" queries.
- **Memoization and DP (skipped):** problems with overlapping subproblems: Fibonacci, climbing stairs, coin change, edit distance, and route counting.
- **Backtracking (skipped):** generating subsets, permutations, and combinations, and solving constraint problems such as N-Queens and Sudoku.

## Gotchas

### Recursion

- A missing `return` before the recursive call: the value is computed, thrown away, and the function returns `None`. Write `return helper(n - 1)`, not `helper(n - 1)`.
- Recursing on `nums[1:]` copies the list at every call, which makes the whole thing O(n²). Pass an index instead (`helper(nums, i + 1)`).
- A mutable default (`out=[]`) is created once and shared across calls. Pass the list in, or default to `None` and create the list inside the function.
- Deep input (a long chain) raises `RecursionError` at about 1000 frames. `sys.setrecursionlimit` is a band-aid (too high can crash the interpreter); switching to iteration is the real fix.
- In the countdown example, each "pop" line prints before its frame returns, so the frame is still on the stack when it prints.

### Trees

- **[today]** `max(x)` with ONE argument expects an iterable and raises `TypeError: 'int' object is not iterable`. `max(a, b)` compares two values. Check where `max(`'s closing paren lands: `1 + max(depth(left)), depth(right)` closes too early; `1 + max(depth(left), depth(right))` is correct.
- **[today]** A stray comma in `return` silently returns a tuple: `return 1 + max(a, b),` returns `(3,)`, not `3`.
- **[today]** Plain BFS gives the right order but no level boundaries, so you get a flat list. Snapshot `len(q)` at the start of each level.
- `range(len(q))` is evaluated once. Re-reading the length live (for example `while` on the current queue size) merges the levels together.
- LC 104 counts depth in nodes, not edges: an empty tree is 0 and a single node is 1.
- The base case is the `None` child, not the leaf. Handling `None` means leaves need no special code.
- Building results with list concatenation (`inorder(left) + [val] + ...`) copies lists at every level. An accumulator is cheaper.
- Min depth: a node with only one child is not a leaf, so a missing side can't count as depth 0.

### Graphs

- With no visited check, an undirected graph bounces A → B → A forever.
- Mark visited when enqueuing, or the same node gets queued twice (E would be added from both B and C).
- `list.pop(0)` is O(n). Use `deque.popleft()`, which is O(1).
- `pop()` from the back turns your queue into a stack, which gives DFS order instead of BFS.
- Recursive DFS on a large grid (90,000 cells, e.g. 300 × 300) can hit `RecursionError`.
- A traversal from one start node never reaches other components (F). To cover everything, loop over all nodes.
- The seen set is one shared object that every frame mutates. The inner call's return value doesn't matter.

### Heaps (skipped)

- A heap is not sorted. Only `heap[0]` is guaranteed to be the smallest.
- For a max-heap you push `-x` and must negate back when you pop.
- When priorities tie, tuples compare their next element, and a dict raises `TypeError`. Add a counter as a tiebreaker: `(priority, counter, item)`.

### Memoization and DP (skipped)

- The base cases differ: `fib(0) = 0` but `ways(0) = 1`.
- `lru_cache` with a list argument raises `TypeError: unhashable type: 'list'`. Convert to a tuple first.
- Top-down memo still hits `RecursionError` on very large n.
- A memo dict as a default argument persists between calls and skews your measurements. Reset it before timing or counting.
- To change a module-level counter inside a function you need `global`, or you get `UnboundLocalError`.

### Backtracking (skipped)

- `result.append(path)` instead of `path[:]` gives a list of empty lists.
- If you forget to unchoose (`pop`), the next branch starts dirty.
- A `used` set of values breaks when the input has duplicates. Track used indexes instead.

### Test harness

- Getting `NotImplementedError` after you "fixed" a function usually means a second stub with the same name further down the file is overriding it. The last `def` with a given name wins.

## Complexity or trade-offs

| Structure or operation | Typical complexity | Notes |
| --- | --- | --- |
| Recursion (any) | O(max depth) stack space | No tail-call optimization in Python; ~1000-frame limit. |
| Recursing on `nums[1:]` | O(n²) total | Each slice copies; pass an index for O(n). |
| Tree traversal (pre/in/post/level) | O(n) time | Each node visited once. |
| Recursive tree DFS | O(h) space | h ≈ log n balanced, h = n skewed. |
| Tree BFS (level order, LC 102) | O(n) time, O(w) space | w = widest level, up to about n/2. |
| Max depth (LC 104) | O(n) time, O(h) space | `0` for `None`, else `1 + max(left, right)`. |
| Inorder with list `+` | O(n log n) balanced, O(n²) skewed | Copies at each level; an accumulator is O(n). |
| Graph BFS / DFS | O(V + E) time, O(V) space | Each node once, each adjacency list once. |
| Adjacency list | O(V + E) space | Best for sparse graphs; edge check O(degree). |
| Adjacency matrix | O(V²) space | Best for dense graphs; O(1) edge check. |
| `deque.popleft()` vs `list.pop(0)` | O(1) vs O(n) | Always use `deque` for queues. |
| Heap push / pop / peek / heapify (skipped) | O(log n) / O(log n) / O(1) / O(n) | `heapq` is a min-heap. |
| Top-K with a size-k heap (skipped) | O(n log k) time, O(k) space | Min-heap to keep the k largest. |
| Naive recursive Fibonacci (skipped) | Exponential, about O(2ⁿ) | Recomputes the same subproblems. |
| Memoized / bottom-up Fibonacci (skipped) | O(n) time | Memo O(n) space; bottom-up can be O(1) space. |
| Subsets / permutations (skipped) | O(n · 2ⁿ) / O(n · n!) | Output size dominates; copying each path costs O(n). |

Recursive vs iterative: recursion is shorter and mirrors the structure, but in Python it is limited to about 1000 frames. An explicit stack or queue has no depth limit but takes more code. For BFS vs DFS memory: BFS holds a whole frontier (width), DFS holds one path (depth); which is smaller depends on the shape of the input.

## Interview questions with my answers

Use these short answers as a starting point. State assumptions out loud, especially directed vs undirected, weighted vs unweighted, and whether depth counts nodes or edges.

### Recursion and the call stack

| Question | Key points |
| --- | --- |
| What is a base case, and what happens if a recursive function doesn't have one? | The case that returns without recursing. Without one, the function recurses until `RecursionError`. |
| Why does a recursive function use memory even when it creates no lists or dicts? What's its space complexity? | Each call keeps a stack frame (locals + return address) alive until it returns. Space is O(max depth). |
| What is Python's default recursion limit, and what error do you get when you exceed it? | About 1000 frames. `RecursionError: maximum recursion depth exceeded`. |
| How would you handle input too deep for recursion? | Rewrite it iteratively with an explicit stack or queue. Raising the limit with `sys.setrecursionlimit` is a band-aid. |
| Does Python have tail-call optimization? Why does that matter? | No. Even a call in the last position keeps its frame, so depth always costs memory. |
| In a recursive function, why do prints before the recursive call come out in a different order from prints after it? | Prints before the call run on the way down. Prints after it run on the way back up, in reverse order (LIFO). |
| How do you turn a recursive function into an iterative one? | Replace the call stack with your own stack, a list of pending work, and loop while it isn't empty. |

### Binary trees and traversals

| Question | Key points |
| --- | --- |
| Define preorder, inorder, postorder and level order, and give one use for each. | Pre (node, L, R): copy or serialize. In (L, node, R): sorted BST output. Post (L, R, node): delete, or compute from children up. Level: per-level answers. |
| Which traversal gives a BST's values in sorted order? | Inorder. |
| What are the time and space complexity of DFS on a tree? How does the answer change for a balanced tree vs a skewed one? | O(n) time. O(h) space: about O(log n) balanced, O(n) skewed. |
| **[today]** Walk me through max depth (LC 104) and its complexity. | 0 for `None`; otherwise `1 + max(left, right)`. O(n) time, O(h) space. |
| **[today]** In level order (LC 102), how do you separate one level from the next? | Snapshot `len(q)` at the start of each level and pop exactly that many. |
| Recursive vs iterative traversal: what's the trade-off? | Recursive code is shorter but limited by recursion depth. Iterative code has no limit but more code. |
| Why can't you solve min depth (LC 111) by swapping `max` for `min` in max depth? | A node with one child isn't a leaf, so the missing side mustn't win as "depth 0". Use the existing side. |

### Graphs, BFS vs DFS

| Question | Key points |
| --- | --- |
| Adjacency list vs adjacency matrix: when would you use each? | A list for sparse graphs (O(V + E) space). A matrix for dense graphs or O(1) edge lookups (O(V²) space). |
| Compare BFS and DFS: the data structure each uses, the visit order, memory use and typical problems. | BFS: queue, level by level, memory O(width), fewest hops. DFS: stack or recursion, deep first, memory O(depth), reachability, components, cycles. |
| Why does BFS find the shortest path in an unweighted graph? Why doesn't DFS? | BFS reaches nodes in order of distance, so the first visit is the shortest. DFS can find a long path first. (Weighted edges need Dijkstra.) |
| Why do you need a visited set, and why mark a node when it's enqueued rather than when it's dequeued? | It prevents infinite loops on cycles. Marking on enqueue stops one node being queued several times. |
| Why is BFS/DFS O(V + E)? | Each node is processed once (V), and each edge is checked once (directed) or twice (undirected), which is O(E). |
| Why use `collections.deque` instead of a list for the queue? | `popleft()` is O(1). `list.pop(0)` shifts every element, O(n). |
| How would you count connected components (the idea behind number of islands)? | Loop over every node. Each unvisited node starts a new traversal; count how many traversals you start. |
| In recursive DFS, the return value of the inner call is ignored. Why does it still work? | `seen` is one shared set that gets mutated in place, so the caller already sees every change. |

### Heaps (skipped)

| Question | Key points |
| --- | --- |
| What are the costs of push, pop, peek and heapify? | Push and pop O(log n), peek O(1), heapify O(n). |
| Why does top-K with a heap cost O(n log k), and why use a min-heap to keep the k largest? | Each of the n items costs a push or pop on a heap of size k. The min-heap's top is the smallest of the k kept, which is the one to evict. |
| How do you get a max-heap from Python's `heapq`? | Push `-x`, and negate again when you pop. |
| Why can pushing `(priority, dict)` tuples crash, and how do you fix it? | On a tie, Python compares the dicts, and dicts don't support `<`. Use `(priority, counter, item)`. |

### Memoization and DP (skipped)

| Question | Key points |
| --- | --- |
| Why is naive recursive Fibonacci exponential, and what does memoization reduce it to? | Each call branches twice, giving about 2ⁿ calls. Memo computes each n once: O(n). |
| Top-down (memo) vs bottom-up (tabulation): what are the trade-offs? | Top-down is close to the recurrence but limited by recursion depth. Bottom-up has no recursion and often needs only O(1) space. |
| What's the climbing-stairs recurrence, and why is `ways(0) = 1`? | `ways(n) = ways(n-1) + ways(n-2)`. There's exactly one way to climb zero steps: do nothing. |
| What does `functools.lru_cache` require of a function's arguments? | The arguments must be hashable (no lists, dicts or sets). |

### Backtracking (skipped)

| Question | Key points |
| --- | --- |
| Explain the choose → explore → unchoose pattern. | Add an option, recurse, then undo it before trying the next option. |
| Why must you append a copy of `path` instead of `path` itself? | `path` is one list that keeps changing. Without a copy, every result points to it, and it ends up empty. |
| What's the time complexity of generating subsets? Of permutations? | Subsets O(n · 2ⁿ). Permutations O(n · n!). |
