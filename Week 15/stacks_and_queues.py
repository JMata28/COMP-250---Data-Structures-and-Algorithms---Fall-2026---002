# Week 15 - Example 1: Same abstract data type (ADT), different implementations
# A stack and a queue behave the same no matter how we build them,
# but the implementation decides how fast each operation is.

import time
from collections import deque   # deque = double-ended queue


# ---------- STACK #1: Python list ----------
# Push = append() to the end, pop = pop() from the end. Both O(1).
class ListStack:
    def __init__(self):
        self.items = []

    def push(self, value):
        self.items.append(value)

    def pop(self):
        return self.items.pop()


# ---------- STACK #2: Linked list ----------
# The top of the stack is the head of the list.
# Push = add a new head, pop = remove the head. Both O(1).
class Node:
    def __init__(self, value):
        self.value = value
        self.next_node = None


class LinkedStack:
    def __init__(self):
        self.head = None

    def push(self, value):
        new_node = Node(value)
        new_node.next_node = self.head
        self.head = new_node

    def pop(self):
        value = self.head.value
        self.head = self.head.next_node
        return value


# ---------- Both stacks give the same answer: last in, first out ----------
print("Same behavior:")
for stack in [ListStack(), LinkedStack()]:
    for x in [1, 2, 3]:
        stack.push(x)
    print(f"  {type(stack).__name__:<12} pops: {stack.pop()}, {stack.pop()}, {stack.pop()}")


# ---------- Both queues give the same answer: first in, first out ----------
list_queue = [1, 2, 3]
deque_queue = deque([1, 2, 3])
print(f"  list queue   dequeues: {list_queue.pop(0)}, {list_queue.pop(0)}, {list_queue.pop(0)}")
print(f"  deque queue  dequeues: {deque_queue.popleft()}, {deque_queue.popleft()}, {deque_queue.popleft()}")


# ---------- Timing: add n items, then remove all n ----------
def time_stack(stack_class, n):
    stack = stack_class()
    start = time.perf_counter()
    for i in range(n):
        stack.push(i)
    for i in range(n):
        stack.pop()
    return time.perf_counter() - start


def time_list_queue(n):
    queue = []
    start = time.perf_counter()
    for i in range(n):
        queue.append(i)          # enqueue at the back: O(1)
    for i in range(n):
        queue.pop(0)             # dequeue from the front: O(n), everything shifts
    return time.perf_counter() - start


def time_deque_queue(n):
    queue = deque()
    start = time.perf_counter()
    for i in range(n):
        queue.append(i)          # enqueue at the back: O(1)
    for i in range(n):
        queue.popleft()          # dequeue from the front: O(1)
    return time.perf_counter() - start


print("\nSeconds to add and then remove n items:")
print(f"{'n':>8} | {'ListStack':>10} {'LinkedStack':>12} | {'list queue':>11} {'deque queue':>12}")
for n in [10_000, 50_000, 200_000]:
    print(f"{n:>8} | {time_stack(ListStack, n):>10.4f} {time_stack(LinkedStack, n):>12.4f} | "
          f"{time_list_queue(n):>11.4f} {time_deque_queue(n):>12.4f}")

# What to notice:
# - Both stacks grow in a straight line: every push and pop is O(1).
#   The list stack is a bit faster in practice (no Node objects to create).
# - The list queue blows up as n grows: each pop(0) is O(n), so n of them is O(n^2).
# - The deque queue stays fast: popleft() is O(1).
