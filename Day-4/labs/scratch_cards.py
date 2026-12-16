# Concept Card: Recursion and the call stack
# A recursive function solves a problem by calling itself on a smaller input. It needs a
# base case (stop without calling itself) and a recursive case (move toward the base case).
# Each call gets its own stack frame (local variables + where to resume). Frames are
# pushed on call and popped on return. Python stops at about 1000 frames with a
# RecursionError and has no tail-call optimization, so depth d always costs O(d) space.
# The card has no code of its own; examples 1-5 are added to illustrate each idea.

# 1. Base case and recursive case (added example: factorial).
# Shows the two required parts. n shrinks by 1 every call until it reaches the base case.

# -------------------------- Uncomment to run ---------------------------------------- #
# def factorial(n):
#     if n <= 1:                    # base case: answer known, no further call
#         return 1
#     return n * factorial(n - 1)   # recursive case: smaller input, toward base case

# print(factorial(4), factorial(1), factorial(0))

# ------------------------------------------------------------------------------------ #
# Output: 24 1 1
# factorial(4) cannot finish until factorial(3) returns, which waits on factorial(2),
# which waits on factorial(1). factorial(1) hits the base case and returns 1; then the
# waiting calls finish in reverse: 2 * 1 = 2, 3 * 2 = 6, 4 * 6 = 24.
# Peak stack depth for factorial(n) is n frames, so time is O(n) and space is O(n).
# Gotcha: write the base case as n <= 1, not n == 1. With == 1, factorial(0) calls
# factorial(-1), factorial(-2), ... and never reaches the base case -> RecursionError.
# Negative inputs return 1 here (mathematically undefined); real code would validate n.

# 2. Watching frames push and pop (added example: indented countdown trace).
# Helps because the call stack is invisible; printing on entry and exit makes it visible.
# depth is only used for indentation, so deeper frames are printed further right.

# -------------------------- Uncomment to run ---------------------------------------- #
# def countdown(n, depth=0):
#     print("  " * depth + f"push countdown({n})")
#     if n == 0:
#         print("  " * depth + "base case hit")
#     else:
#         countdown(n - 1, depth + 1)
#     print("  " * depth + f"pop  countdown({n})")

# countdown(3)

# ------------------------------------------------------------------------------------ #
# Output:
# push countdown(3)
#   push countdown(2)
#     push countdown(1)
#       push countdown(0)
#       base case hit
#       pop  countdown(0)
#     pop  countdown(1)
#   pop  countdown(2)
# pop  countdown(3)
# depth=0 is a default parameter: callers can omit it on the first call. "  " * depth
# repeats a two-space string depth times; f"...{n}" is an f-string inserting n's value.
# Each frame has its own n and depth. The "pop" line prints just before that frame
# returns. The last call pushed (countdown(0)) is the first popped: the call stack is LIFO.
# Code after the recursive call runs on the way back up, in reverse order.

# 3. Missing base case -> RecursionError (added example).
# Shows Python's safety limit. try/except catches the error so the script keeps running.

# -------------------------- Uncomment to run ---------------------------------------- #
# import sys

# print(sys.getrecursionlimit())

# def no_base_case(n):
#     return no_base_case(n + 1)    # never stops: no base case

# try:
#     no_base_case(0)
# except RecursionError as e:
#     print("RecursionError:", e)

# ------------------------------------------------------------------------------------ #
# Output:
# 1000
# RecursionError: maximum recursion depth exceeded
# sys is the standard-library module for interpreter settings; getrecursionlimit()
# returns the frame limit (1000 is CPython's default). `except RecursionError as e`
# binds the error object to e; printing it shows the message. Message wording can vary
# slightly between Python versions. RecursionError is a subclass of RuntimeError.
# Without try/except, the program stops with a long traceback full of repeated lines,
# which is the classic sign of runaway recursion.

# 4. Correct logic but too deep; tail calls are NOT optimized (added example).
# Helps show that "no TCO" is a real limit: even a tail call keeps its frame.

# -------------------------- Uncomment to run ---------------------------------------- #
# def sum_to(n, total=0):
#     if n == 0:
#         return total
#     return sum_to(n - 1, total + n)   # tail call: nothing left to do after it

# def sum_to_iter(n):
#     total = 0
#     while n > 0:
#         total += n
#         n -= 1
#     return total

# print(sum_to(100))
# try:
#     print(sum_to(5000))
# except RecursionError:
#     print("RecursionError at depth 5000")
# print(sum_to_iter(5000))

# ------------------------------------------------------------------------------------ #
# Output:
# 5050
# RecursionError at depth 5000
# 12502500
# A tail call is a recursive call that is the very last action in the function. Some
# languages reuse the frame for it (tail-call optimization). Python does not, so
# sum_to(5000) needs about 5000 frames and fails even though its logic is correct.
# The loop version is O(n) time and O(1) extra space with no depth limit.
# sys.setrecursionlimit(n) can raise the limit, but going too high can crash the
# interpreter with a real stack overflow. Prefer rewriting deep linear recursion as a loop.

# 5. Where recursion fits naturally: nested data (added example: folder sizes).
# Helps show the good use case: branching/nested structures, not simple counting.
# An int is a file size; a list is a folder containing files and/or folders.

# -------------------------- Uncomment to run ---------------------------------------- #
# def total_size(item):
#     if isinstance(item, int):                        # base case: a file
#         return item
#     return sum(total_size(child) for child in item)  # recursive case: a folder
#
# folder = [10, [20, 30], [5, [1, 2]]]
# print(total_size(folder))

# ------------------------------------------------------------------------------------ #
# Output: 68
# isinstance(item, int) checks whether item is an int. (total_size(child) for child in
# item) is a generator expression: it produces each child's size one at a time, and
# sum() adds them. 10 + (20 + 30) + (5 + (1 + 2)) = 68.
# Time is O(total items). Stack depth matches the nesting depth (here 4 frames:
# outer folder -> [5, [1, 2]] -> [1, 2] -> 1), not the number of items.
# Assumes every item is an int or a list; a str or float would fall into the recursive
# case and fail. The generator expression also adds a frame per level, so very deep
# nesting hits the limit sooner than you might expect.
# The loop version needs an explicit stack list; recursion uses the call stack for you.


# Concept Card: Binary trees and traversals
# In a binary tree each node has at most two children (left and right). The top node is
# the root; a node with no children is a leaf. Height = number of nodes on the longest
# root-to-leaf path. In a BST, every value in a node's left subtree is smaller and every
# value in its right subtree is larger. DFS (pre-, in-, postorder) goes deep first using
# recursion; BFS (level order) goes level by level using a queue. Any traversal is O(n)
# time; recursive DFS uses O(h) space, where h is the height.
# Example 2 is the card's provided example; the others are added to build up to it or
# to cover the remaining ideas on the card (postorder, BFS, BST rule, height and O(h)).
# All examples use this tree:
#         4
#       /   \
#      2     6
#     / \     \
#    1   3     7

# 1. Define a tree node with @dataclass and build the tree (added example).
# Helps because the provided example uses @dataclass and Optional without explaining them.

# -------------------------- Uncomment to run ---------------------------------------- #
# from dataclasses import dataclass
# from typing import Optional

# @dataclass
# class TreeNode:
#     val: int
#     left: Optional["TreeNode"] = None
#     right: Optional["TreeNode"] = None

# root = TreeNode(4, TreeNode(2, TreeNode(1), TreeNode(3)),
#                    TreeNode(6, None, TreeNode(7)))

# print(root.val, root.left.val, root.right.right.val)
# print(root.left.left)
# print(root.right.left)
# print(TreeNode(1) == TreeNode(1))

# ------------------------------------------------------------------------------------ #
# Output:
# 4 2 7
# TreeNode(val=1, left=None, right=None)
# None
# True
# @dataclass is a decorator: it reads the annotated fields and generates __init__,
# __repr__ (readable printing), and __eq__ (== compares field values). Without it,
# TreeNode(1) == TreeNode(1) would be False, because plain objects compare by identity.
# val: int is a type annotation; Python does not enforce it at runtime.
# Optional["TreeNode"] means "a TreeNode or None". The quotes make it a forward
# reference: the name TreeNode does not exist yet while its own class body runs.
# = None makes children optional, so TreeNode(1) is a leaf. Arguments are positional
# (val, left, right): in TreeNode(6, None, TreeNode(7)) the None is required, or 7 would
# become the LEFT child. TreeNode(6, right=TreeNode(7)) is the keyword equivalent.
# The nested expression builds inside out: leaves first, then parents, root last.
# Gotcha: the generated __repr__ and __eq__ are recursive, so printing or comparing a
# very deep tree can raise RecursionError too.

# 2. Preorder and inorder DFS (provided example).

# -------------------------- Uncomment to run ---------------------------------------- #
# from dataclasses import dataclass
# from typing import Optional

# @dataclass
# class TreeNode:
#     val: int
#     left: Optional["TreeNode"] = None
#     right: Optional["TreeNode"] = None

# root = TreeNode(4, TreeNode(2, TreeNode(1), TreeNode(3)),
#                    TreeNode(6, None, TreeNode(7)))

# def preorder(node, out):
#     if node is None:            # base case: empty subtree
#         return out
#     out.append(node.val)
#     preorder(node.left, out)
#     preorder(node.right, out)
#     return out

# def inorder(node):
#     if node is None:
#         return []
#     return inorder(node.left) + [node.val] + inorder(node.right)

# print(preorder(root, []))   # [4, 2, 1, 3, 6, 7]
# print(inorder(root))        # [1, 2, 3, 4, 6, 7]

# ------------------------------------------------------------------------------------ #
# Output:
# [4, 2, 1, 3, 6, 7]
# [1, 2, 3, 4, 6, 7]
# Preorder = node, left, right. Inorder = left, node, right. Leaves need no special
# code: their children are None, and those calls hit the base case immediately.
# preorder uses an accumulator: every call appends to the SAME list out, so the return
# values of the two recursive calls are ignored; only the top-level return matters.
# Gotcha: do not write def preorder(node, out=[]). A mutable default is created once and
# shared by every call, so a second preorder(root) would return 12 values.
# inorder builds and returns a new list each call; + concatenates lists. It reads like
# the definition, but every + copies: O(n log n) total on a balanced tree, O(n^2) on a
# skewed one. The accumulator style is a true O(n).
# Inorder of a BST is sorted, which is why the second line comes out ascending.
# Both use O(h) call-stack space (h = 3 here).

# 3. Postorder DFS (added example).
# Completes the three DFS variants. Only the position of the append line changes.

# -------------------------- Uncomment to run ---------------------------------------- #
# from dataclasses import dataclass
# from typing import Optional

# @dataclass
# class TreeNode:
#     val: int
#     left: Optional["TreeNode"] = None
#     right: Optional["TreeNode"] = None

# root = TreeNode(4, TreeNode(2, TreeNode(1), TreeNode(3)),
#                    TreeNode(6, None, TreeNode(7)))

# def postorder(node, out):
#     if node is None:
#         return out
#     postorder(node.left, out)
#     postorder(node.right, out)
#     out.append(node.val)        # node visited LAST
#     return out

# print(postorder(root, []))

# ------------------------------------------------------------------------------------ #
# Output: [1, 3, 2, 7, 6, 4]
# Postorder = left, right, node. A node is recorded only after both of its subtrees are
# finished, so children always appear before their parent and the root comes last.
# Use it for bottom-up work: computing sizes or heights, evaluating expression trees,
# or deleting/freeing nodes (children before parent).
# Pre/in/post names say where the node goes relative to its children.

# 4. Count nodes and compute height (added simpler examples).
# The basic tree-recursion template: answer for None, then combine left and right.

# -------------------------- Uncomment to run ---------------------------------------- #
# from dataclasses import dataclass
# from typing import Optional

# @dataclass
# class TreeNode:
#     val: int
#     left: Optional["TreeNode"] = None
#     right: Optional["TreeNode"] = None

# root = TreeNode(4, TreeNode(2, TreeNode(1), TreeNode(3)),
#                    TreeNode(6, None, TreeNode(7)))

# def count(node):
#     if node is None:
#         return 0
#     return 1 + count(node.left) + count(node.right)

# def height(node):
#     if node is None:
#         return 0
#     return 1 + max(height(node.left), height(node.right))

# print(count(root), height(root), height(TreeNode(9)), height(None))

# ------------------------------------------------------------------------------------ #
# Output: 6 3 1 0
# count: an empty tree has 0 nodes; otherwise 1 (this node) + left count + right count.
# height: same template, but max() keeps the taller side instead of adding both.
# The longest path is 3 nodes (4 -> 2 -> 1, 4 -> 2 -> 3, or 4 -> 6 -> 7).
# This matches the card's definition (count nodes): a single node has height 1.
# Many textbooks/LeetCode count EDGES instead (single node = 0, this tree = 2); to get
# that, return -1 for None. State which definition you use in an interview.
# Both are O(n) time and O(h) call-stack space.

# 5. BFS / level-order traversal with a queue (added example).
# Covers the BFS family from the card; it uses a deque instead of recursion.

# -------------------------- Uncomment to run ---------------------------------------- #
# from collections import deque
# from dataclasses import dataclass
# from typing import Optional

# @dataclass
# class TreeNode:
#     val: int
#     left: Optional["TreeNode"] = None
#     right: Optional["TreeNode"] = None

# root = TreeNode(4, TreeNode(2, TreeNode(1), TreeNode(3)),
#                    TreeNode(6, None, TreeNode(7)))

# def level_order(root):
#     if root is None:
#         return []
#     out = []
#     q = deque([root])
#     while q:
#         node = q.popleft()          # take from the front (FIFO)
#         out.append(node.val)
#         if node.left is not None:
#             q.append(node.left)     # add children to the back
#         if node.right is not None:
#             q.append(node.right)
#     return out

# print(level_order(root))

# ------------------------------------------------------------------------------------ #
# Output: [4, 2, 6, 1, 3, 7]
# Queue trace: [4] -> pop 4, add 2, 6 -> [2, 6] -> pop 2, add 1, 3 -> [6, 1, 3]
# -> pop 6, add 7 -> [1, 3, 7] -> pop 1, 3, 7 -> empty, loop ends.
# deque([root]) starts the queue with one item. popleft() is O(1); list.pop(0) is O(n).
# FIFO order means every node on one level leaves before any node on the next level.
# Using a stack (pop from the same end) here would turn it into a depth-first order.
# The None check at the top handles an empty tree. O(n) time; O(w) queue space, where w
# is the widest level (up to about n/2 for the bottom level of a full tree).

# 6. BFS grouped by level (added example).
# A very common interview variant: return [[level 0], [level 1], ...].

# -------------------------- Uncomment to run ---------------------------------------- #
# from collections import deque
# from dataclasses import dataclass
# from typing import Optional

# @dataclass
# class TreeNode:
#     val: int
#     left: Optional["TreeNode"] = None
#     right: Optional["TreeNode"] = None

# root = TreeNode(4, TreeNode(2, TreeNode(1), TreeNode(3)),
#                    TreeNode(6, None, TreeNode(7)))

# def levels(root):
#     if root is None:
#         return []
#     result = []
#     q = deque([root])
#     while q:
#         level = []
#         for _ in range(len(q)):     # exactly the nodes on the current level
#             node = q.popleft()
#             level.append(node.val)
#             if node.left is not None:
#                 q.append(node.left)
#             if node.right is not None:
#                 q.append(node.right)
#         result.append(level)
#     return result

# print(levels(root))

# ------------------------------------------------------------------------------------ #
# Output: [[4], [2, 6], [1, 3, 7]]
# At the start of each while pass, the queue holds exactly one full level.
# range(len(q)) is evaluated ONCE, before the for loop starts, so children appended
# during the loop are not processed until the next while pass. _ is a conventional name
# for a loop variable that is not used. Same O(n) time and O(w) space as example 5.
# Variants built on this: right-side view (last item per level), zigzag order,
# maximum depth (number of levels), and per-level averages.

# 7. Checking the BST rule with bounds (added example).
# Shows that the BST rule covers the WHOLE subtree, not only a node's direct children.

# -------------------------- Uncomment to run ---------------------------------------- #
# from dataclasses import dataclass
# from typing import Optional

# @dataclass
# class TreeNode:
#     val: int
#     left: Optional["TreeNode"] = None
#     right: Optional["TreeNode"] = None

# root = TreeNode(4, TreeNode(2, TreeNode(1), TreeNode(3)),
#                    TreeNode(6, None, TreeNode(7)))

# def is_bst(node, low=float("-inf"), high=float("inf")):
#     if node is None:
#         return True
#     if not (low < node.val < high):
#         return False
#     return (is_bst(node.left, low, node.val)
#             and is_bst(node.right, node.val, high))

# bad = TreeNode(5, TreeNode(3, None, TreeNode(6)))
# print(is_bst(root), is_bst(bad))

# ------------------------------------------------------------------------------------ #
# Output: True False
# bad looks like this:   5
#                       /
#                      3
#                       \
#                        6
# 6 > 3 is fine for its parent, but 6 sits in 5's LEFT subtree, so it must be < 5.
# Checking only node.left.val < node.val < node.right.val would wrongly say True.
# low and high are the allowed open range for a node. Going left, the current value
# becomes the new upper bound; going right, it becomes the new lower bound.
# float("-inf") and float("inf") are negative and positive infinity, so the root starts
# with no limit. low < node.val < high is a chained comparison: low < val and val < high.
# Strict < rejects duplicates, matching the card's "smaller"/"larger" rule; some BSTs
# allow duplicates on one side, so ask. and short-circuits: if the left side is invalid,
# the right side is never checked. O(n) time, O(h) space.
# Alternative: an inorder traversal of a valid BST must be strictly increasing.

# 8. Skewed tree: O(h) space becomes O(n) (added example).
# Connects the card's O(h) claim to Card 1's recursion limit.

# -------------------------- Uncomment to run ---------------------------------------- #
# from collections import deque
# from dataclasses import dataclass
# from typing import Optional

# @dataclass
# class TreeNode:
#     val: int
#     left: Optional["TreeNode"] = None
#     right: Optional["TreeNode"] = None

# def height(node):
#     if node is None:
#         return 0
#     return 1 + max(height(node.left), height(node.right))

# def level_order(root):
#     if root is None:
#         return []
#     out = []
#     q = deque([root])
#     while q:
#         node = q.popleft()
#         out.append(node.val)
#         if node.left is not None:
#             q.append(node.left)
#         if node.right is not None:
#             q.append(node.right)
#     return out

# chain = None
# for v in range(2000):
#     chain = TreeNode(v, None, chain)     # each new node's right child is the old chain

# try:
#     print(height(chain))
# except RecursionError:
#     print("RecursionError: recursive DFS on a 2000-deep tree")
# print(len(level_order(chain)))

# ------------------------------------------------------------------------------------ #
# Output:
# RecursionError: recursive DFS on a 2000-deep tree
# 2000
# The loop builds a right-leaning chain without recursion: 1999 -> 1998 -> ... -> 0.
# Every node has one child, so the tree is really a linked list and h = n = 2000.
# Recursive DFS needs one frame per level, about 2000 frames, which is over Python's
# ~1000 limit. Iterative BFS keeps nodes in a deque instead of on the call stack, so it
# works; here the queue never holds more than one node (w = 1).
# A balanced tree of 2000 nodes has height about 11 (log2 2000 is about 11), so
# recursion is fine there. Fixes for deep trees: iterative DFS with an explicit stack
# list, or keep the tree balanced (AVL / red-black trees do this automatically).
# Don't print(chain) here: the dataclass __repr__ is recursive and also fails.


# Concept Card: Graphs as adjacency lists, BFS vs DFS
# A graph is a set of nodes (vertices) joined by edges. Edges are directed (one-way) or
# undirected (both ways). An adjacency list stores it as dict: node -> list of neighbors.
# A connected component is a group of nodes that can all reach each other.
# BFS uses a queue and explores outward by distance; DFS uses recursion or a stack and
# goes deep first. Both are O(V + E) time (V = nodes, E = edges) and both need a visited
# set so a cycle does not loop forever.
# Example 2 is the card's provided example; the others are added to build up to it or
# cover the rest of the card. The card's graph (undirected; F has no edges):
#       A
#      / \
#     B   C
#    / \ /
#   D   E        F
# It has a cycle (A -> B -> E -> C -> A) and two components: {A, B, C, D, E} and {F}.

# 1. Build an adjacency list from an edge list (added example).
# Helps make the dict structure concrete and shows directed vs undirected storage.

# -------------------------- Uncomment to run ---------------------------------------- #
# edges = [("A", "B"), ("A", "C"), ("B", "D")]

# graph = {}
# for u, v in edges:
#     graph.setdefault(u, []).append(v)
#     graph.setdefault(v, []).append(u)   # reverse edge -> undirected

# directed = {}
# for u, v in edges:
#     directed.setdefault(u, []).append(v)

# print(graph)
# print(directed)
# print(graph.get("E", []))

# ------------------------------------------------------------------------------------ #
# Output:
# {'A': ['B', 'C'], 'B': ['A', 'D'], 'C': ['A'], 'D': ['B']}
# {'A': ['B', 'C'], 'B': ['D']}
# []
# for u, v in edges unpacks each tuple into two names. graph.setdefault(u, []) returns
# graph[u] if the key exists; otherwise it stores [] under u first and returns that list,
# so .append(v) always has a list to add to. collections.defaultdict(list) does the same.
# Undirected: store each edge twice (u -> v and v -> u). Directed: store it once.
# Gotcha: in the directed version C and D never get keys because no edge starts there,
# so a traversal doing directed["D"] raises KeyError. Fix: also run
# directed.setdefault(v, []) for every edge, or read with .get(node, []).
# Isolated nodes (like F in the card) appear in no edge at all, so add them explicitly.
# graph.get("E", []) returns the default [] instead of raising KeyError.
# Dicts keep insertion order (Python 3.7+), so keys print in first-seen order.

# 2. BFS distances in hops and recursive DFS (provided example).

# -------------------------- Uncomment to run ---------------------------------------- #
# from collections import deque

# graph = {"A": ["B", "C"], "B": ["A", "D", "E"], "C": ["A", "E"],
#          "D": ["B"], "E": ["B", "C"], "F": []}

# def bfs_hops(start):
#     dist = {start: 0}
#     q = deque([start])
#     while q:
#         node = q.popleft()
#         for nb in graph[node]:
#             if nb not in dist:              # mark when ENQUEUING
#                 dist[nb] = dist[node] + 1
#                 q.append(nb)
#     return dist

# def dfs(node, seen):
#     seen.add(node)
#     for nb in graph[node]:
#         if nb not in seen:
#             dfs(nb, seen)
#     return seen

# print(bfs_hops("A"))             # {'A': 0, 'B': 1, 'C': 1, 'D': 2, 'E': 2}
# print(sorted(dfs("A", set())))   # ['A', 'B', 'C', 'D', 'E']  (F unreachable)

# ------------------------------------------------------------------------------------ #
# Output:
# {'A': 0, 'B': 1, 'C': 1, 'D': 2, 'E': 2}
# ['A', 'B', 'C', 'D', 'E']
# bfs_hops: dist stores each node's hop count AND acts as the visited set (its keys).
# nb = neighbor. A newly found neighbor is one hop farther than the node that found it.
# Queue trace: [A] -> pop A, add B(1), C(1) -> [B, C] -> pop B, add D(2), E(2)
# -> [C, D, E] -> pop C: A and E already in dist -> pop D, pop E -> empty.
# Mark when ENQUEUING: E is a neighbor of both B and C, but B sets dist["E"] first, so C
# skips it. Marking only when popping would queue E twice; on dense graphs nodes could be
# queued many times. BFS finishes every distance-1 node before any distance-2 node, so
# the first discovery is the shortest hop count (only true when all edges cost the same).
# dfs: seen is one shared set (O(1) average add / in). Mark first, then recurse into
# unvisited neighbors; marking before recursing is what stops the cycle.
# Visit order is A, B, D, E, C (deep first), but sets are unordered, so sorted() is used
# to make the printed result predictable. set() is an empty set; {} is an empty dict.
# F is in neither result: it is unreachable from A. Missing = unreachable.
# Both are O(V + E) time and O(V) extra space; recursive DFS depth can reach V, so very
# long paths can raise RecursionError (use example 6 instead).
# If start is not a key in graph, graph[node] raises KeyError.

# 3. Why the visited set is required (added example).
# Shows what the card's warning means: without it, the cycle never ends.

# -------------------------- Uncomment to run ---------------------------------------- #
# graph = {"A": ["B", "C"], "B": ["A", "D", "E"], "C": ["A", "E"],
#          "D": ["B"], "E": ["B", "C"], "F": []}

# def dfs_no_seen(node):
#     for nb in graph[node]:
#         dfs_no_seen(nb)             # no check: revisits nodes forever

# try:
#     dfs_no_seen("A")
# except RecursionError:
#     print("RecursionError: A -> B -> A -> B -> ... never ends")

# ------------------------------------------------------------------------------------ #
# Output: RecursionError: A -> B -> A -> B -> ... never ends
# A's first neighbor is B, and B's first neighbor is A, so the calls bounce between them
# until Python's ~1000-frame limit stops it. Undirected graphs always have this problem
# (every edge leads straight back), and directed graphs have it whenever there is a cycle.
# Trees (Card 2) did not need a visited set because they have no cycles.
# A BFS without a visited set would not crash; it would loop forever, refilling the queue.

# 4. Directed means one-way (added example).
# Shows that reachability depends on direction. Reuses the provided dfs unchanged.

# -------------------------- Uncomment to run ---------------------------------------- #
# graph = {"A": ["B"], "B": ["C"], "C": []}    # A -> B -> C

# def dfs(node, seen):
#     seen.add(node)
#     for nb in graph[node]:
#         if nb not in seen:
#             dfs(nb, seen)
#     return seen

# print(sorted(dfs("A", set())))
# print(sorted(dfs("C", set())))

# ------------------------------------------------------------------------------------ #
# Output:
# ['A', 'B', 'C']
# ['C']
# Each edge appears in only one list, so it can be followed only one way. From A you can
# follow A -> B -> C. From C there are no outgoing edges, so only C itself is reached.
# C still has a key with an empty list; without it, graph["C"] would raise KeyError.
# Real examples: follows, web links, task dependencies (A must happen before B).

# 5. Count connected components (added example).
# Puts the card's "connected component" definition into code.

# -------------------------- Uncomment to run ---------------------------------------- #
# graph = {"A": ["B", "C"], "B": ["A", "D", "E"], "C": ["A", "E"],
#          "D": ["B"], "E": ["B", "C"], "F": []}

# def dfs(node, seen):
#     seen.add(node)
#     for nb in graph[node]:
#         if nb not in seen:
#             dfs(nb, seen)
#     return seen

# def count_components(graph):
#     seen = set()
#     count = 0
#     for node in graph:              # loops over the dict's keys
#         if node not in seen:
#             dfs(node, seen)         # marks this node's whole component
#             count += 1
#     return count

# print(count_components(graph))

# ------------------------------------------------------------------------------------ #
# Output: 2
# The loop starts at A; dfs marks A, B, C, D, E (one component, count = 1). B through E
# are skipped because they are already seen. F is unseen, so a new dfs marks just F
# (count = 2). Any unseen node at the start of a loop pass must be in a new component.
# Still O(V + E) total: the shared seen set means no node is explored twice.
# Isolated nodes count as their own component, which is why F needs a key in graph.
# "Connected component" is defined for undirected graphs; directed graphs have related
# ideas (weakly / strongly connected components).
# Interview twin: "number of islands" on a grid, where each cell is a node.

# 6. Iterative DFS with an explicit stack (added example).
# Avoids the recursion limit and shows that BFS and DFS differ by one line.

# -------------------------- Uncomment to run ---------------------------------------- #
# graph = {"A": ["B", "C"], "B": ["A", "D", "E"], "C": ["A", "E"],
#          "D": ["B"], "E": ["B", "C"], "F": []}

# def dfs_iter(start):
#     seen = set()
#     order = []
#     stack = [start]
#     while stack:
#         node = stack.pop()              # LIFO: newest first
#         if node in seen:
#             continue                    # duplicate copy already handled
#         seen.add(node)
#         order.append(node)
#         for nb in reversed(graph[node]):
#             if nb not in seen:
#                 stack.append(nb)
#     return order

# print(dfs_iter("A"))

# ------------------------------------------------------------------------------------ #
# Output: ['A', 'B', 'D', 'E', 'C']
# Same loop shape as BFS, but stack.pop() (newest first) replaces q.popleft() (oldest
# first). That single change turns breadth-first into depth-first.
# reversed(...) pushes neighbors back-to-front so the FIRST neighbor is popped first,
# matching the recursive dfs visit order (A, B, D, E, C).
# Stack trace: [A] -> pop A, push C, B -> [C, B] -> pop B, push E, D -> [C, E, D]
# -> pop D -> pop E, push C -> [C, C] -> pop C -> pop C again: already seen, continue.
# Unlike BFS, nodes are marked when POPPED, so a node can be on the stack twice (C here);
# continue skips the extra copy. Marking at push time still reaches every node, but not
# always in true depth-first order. order is a list, so it keeps the visit order a set
# would lose. O(V + E) time; no recursion limit because the stack is a normal list.
