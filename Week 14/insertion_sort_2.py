# Insertion Sort - Example 2: Best, average, and worst case
# Counts the comparisons and swaps insertion sort makes on three kinds of input:
#   - Already sorted   -> best case
#   - Random order     -> average case
#   - Reverse order    -> worst case
# Watch how the counts grow as n gets bigger.

import random


def insertion_sort_counted(arr):
    comparisons = 0
    swaps = 0
    for i in range(1, len(arr)):
        j = i
        while j > 0:
            comparisons += 1           # We compare arr[j - 1] and arr[j]
            if arr[j - 1] > arr[j]:
                arr[j - 1], arr[j] = arr[j], arr[j - 1]
                swaps += 1
                j -= 1
            else:
                break                  # Element is in place, stop this pass
    return comparisons, swaps


for n in [10, 100, 1000]:
    already_sorted = list(range(n))
    random_order = random.sample(range(n), n)
    reverse_order = list(range(n, 0, -1))

    print(f"\nn = {n}  (n - 1 = {n - 1},  n(n - 1)/2 = {n * (n - 1) // 2})")
    for name, data in [("Already sorted", already_sorted),
                       ("Random order", random_order),
                       ("Reverse order", reverse_order)]:
        comparisons, swaps = insertion_sort_counted(data)
        print(f"  {name:<15} comparisons: {comparisons:>7}   swaps: {swaps:>7}")

# What to notice:
# - Already sorted: n - 1 comparisons and 0 swaps. That's O(n).
# - Reverse order: exactly n(n - 1)/2 swaps. That's O(n^2).
# - Random order: roughly half the reverse-order count. Still O(n^2).
# - When n goes up 10 times, the reverse-order count goes up about 100 times.
