# Week 15 - Example 2: Searching in a list vs a set (hash table) vs a binary search tree (BST)
# Same question ("is x in my data?"), three different structures.

import math
import random
import time


# ---------- A simple binary search tree ----------
class TreeNode:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    def insert(self, key):
        if self.root is None:
            self.root = TreeNode(key)
            return
        current = self.root
        while True:
            if key < current.key:
                if current.left is None:
                    current.left = TreeNode(key)
                    return
                current = current.left
            else:
                if current.right is None:
                    current.right = TreeNode(key)
                    return
                current = current.right

    def contains(self, key):
        # Each loop step goes down ONE level, and we stop as soon as we find the key.
        # So a search visits at most one node per level: worst case O(height).
        current = self.root
        while current is not None:
            if key == current.key:
                return True
            current = current.left if key < current.key else current.right
        return False

    def height(self):
        # Number of levels, counted level by level (breadth-first search, BFS)
        # so a very tall tree doesn't hit Python's recursion limit
        level, count = [self.root] if self.root else [], 0
        while level:
            count += 1
            level = [c for node in level for c in (node.left, node.right) if c]
        return count

    def in_order(self, node="start"):
        if node == "start":
            node = self.root
        if node is None:
            return []
        return self.in_order(node.left) + [node.key] + self.in_order(node.right)


# ---------- Part 1: BSTs keep data in sorted order ----------
small = BST()
for key in [50, 30, 70, 20, 40, 60, 80]:
    small.insert(key)
print("In-order traversal of the BST:", small.in_order())   # sorted!


# ---------- Part 2: time 10,000 searches in each structure ----------
n = 20_000
data = random.sample(range(10 * n), n)
targets = [random.randrange(10 * n) for _ in range(10_000)]

as_list = list(data)
as_set = set(data)
as_bst = BST()
for key in data:
    as_bst.insert(key)

def time_searches(contains):
    start = time.perf_counter()
    for t in targets:
        contains(t)
    return time.perf_counter() - start

print(f"\nTime for 10,000 searches among n = {n:,} items:")
print(f"  list (x in list)  O(n):        {time_searches(lambda t: t in as_list):.4f} s")
print(f"  BST  (random keys) O(log n):   {time_searches(as_bst.contains):.4f} s")
print(f"  set  (x in set)   O(1) avg:    {time_searches(lambda t: t in as_set):.4f} s")


# ---------- Part 3: the BST worst case ----------
random_bst = BST()
sorted_bst = BST()
m = 2_000
keys = list(range(m))
random.shuffle(keys)
for key in keys:
    random_bst.insert(key)
for key in range(m):            # inserting in SORTED order
    sorted_bst.insert(key)
# Why log2(n)? In a bushy tree each level holds twice as many nodes as the one above
# (1, 2, 4, 8, ...), so h full levels hold 2^h - 1 nodes. If n is about 2^h,
# then h is about log2(n). No binary tree with m nodes can be shorter than that.
shortest = math.ceil(math.log2(m + 1))
print(f"\nBST with {m:,} keys:")
print(f"  shortest possible height  -> {shortest}  (log2 of {m:,}, rounded up)")
print(f"  inserted in random order -> height {random_bst.height()}  (not perfectly bushy, but still O(log n))")
print(f"  inserted in sorted order -> height {sorted_bst.height()}  (a 'linked list'!)")

# What to notice:
# - The set wins searches by a lot: hashing jumps straight to the right slot.
# - The BST is much faster than the list, and it is the only one that keeps order.
# - Search time is O(height). Height is at least about log2(n) (best case, bushy tree)
#   and at most n (worst case, a chain from sorted inserts), so search is between
#   O(log n) and O(n).
