# Merge Sort - Example 2: Best, average, and worst case
# Counts the comparisons merge sort makes on three kinds of input
# and compares them with insertion sort's worst case.
#   - Already sorted
#   - Random order
#   - Reverse order
# Watch how little the input order matters for merge sort.

import math
import random


def merge_sort_counted(arr):
    # Returns the number of comparisons used to sort arr
    comparisons = 0
    if len(arr) > 1:
        left_arr = arr[:len(arr)//2]
        right_arr = arr[len(arr)//2:]
        comparisons += merge_sort_counted(left_arr)
        comparisons += merge_sort_counted(right_arr)

        i = j = k = 0
        while i < len(left_arr) and j < len(right_arr):
            comparisons += 1           # We compare left_arr[i] and right_arr[j]
            if left_arr[i] <= right_arr[j]:
                arr[k] = left_arr[i]
                i += 1
            else:
                arr[k] = right_arr[j]
                j += 1
            k += 1
        while i < len(left_arr):
            arr[k] = left_arr[i]
            i += 1
            k += 1
        while j < len(right_arr):
            arr[k] = right_arr[j]
            j += 1
            k += 1
    return comparisons


for n in [10, 100, 1000, 10000]:
    already_sorted = list(range(n))
    random_order = random.sample(range(n), n)
    reverse_order = list(range(n, 0, -1))

    print(f"\nn = {n}   n log2(n) = {round(n * math.log2(n))}   "
          f"insertion sort worst case n(n - 1)/2 = {n * (n - 1) // 2}")
    for name, data in [("Already sorted", already_sorted),
                       ("Random order", random_order),
                       ("Reverse order", reverse_order)]:
        comparisons = merge_sort_counted(data)
        print(f"  {name:<15} comparisons: {comparisons:>8}")

# What to notice:
# - All three inputs stay at or below n log2(n). That's O(n log n) in every case.
# - Sorted and reversed input use the fewest comparisons: one half runs out
#   early, and the rest is copied with no comparisons. It's still O(n log n).
# - At n = 10000, insertion sort's worst case is about 50 million comparisons.
#   Merge sort needs less than 140 thousand.
