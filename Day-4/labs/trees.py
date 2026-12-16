from collections import deque
from dataclasses import dataclass
from typing import Optional


@dataclass
class TreeNode:
    val: int
    left: Optional["TreeNode"] = None
    right: Optional["TreeNode"] = None


def max_depth(root):
    if root is None:
        return 0
    return 1 + max(max_depth(root.left), max_depth(root.right))


def level_order(root):
    if root is None:
        return []
    out = []
    q = deque([root])
    while q:
        level = []
        for _ in range(len(q)):          
            node = q.popleft()
            level.append(node.val)
            if node.left is not None:
                q.append(node.left)
            if node.right is not None:
                q.append(node.right)
        out.append(level)
    return out


# ---------- test trees ----------
card2  = TreeNode(4, TreeNode(2, TreeNode(1), TreeNode(3)), TreeNode(6, None, TreeNode(7)))
lc102  = TreeNode(3, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))
right5 = TreeNode(1, None, TreeNode(2, None, TreeNode(3, None, TreeNode(4, None, TreeNode(5)))))
left3  = TreeNode(1, TreeNode(2, TreeNode(3)))
right3 = TreeNode(1, None, TreeNode(2, None, TreeNode(3)))


def run(name, func, cases):
    passed = 0
    for arg, expected in cases:
        got = func(arg)
        if got == expected:
            passed += 1
        else:
            print(f"  FAIL {name}: expected {expected}, got {got}")
    print(f"{name}: {passed}/{len(cases)} passed")


if __name__ == "__main__":
    run("max_depth", max_depth, [
        (None, 0), (TreeNode(5), 1), (card2, 3), (right5, 5), (left3, 3),
    ])
    run("level_order", level_order, [
        (None, []), (TreeNode(1), [[1]]), (card2, [[4], [2, 6], [1, 3, 7]]),
        (lc102, [[3], [9, 20], [15, 7]]), (right3, [[1], [2], [3]]),
    ])