# Insertion Sort - Example 1: Step-by-step walkthrough
# Shows the list after every pass of the outer loop, so you can watch
# the sorted part at the front grow by one element each time.

def insertion_sort(arr):
    # Index 0 is already "sorted" on its own, so we start at index 1
    for i in range(1, len(arr)):
        j = i
        value = arr[i]  # Only used for printing, the algorithm doesn't need it

        # Swap the element with its left neighbor while the neighbor is greater.
        # Note the order of the condition: we check j > 0 FIRST. If j is 0,
        # Python stops there and never reads arr[j - 1] (which would be arr[-1],
        # the LAST element of the list).
        while j > 0 and arr[j - 1] > arr[j]:
            arr[j - 1], arr[j] = arr[j], arr[j - 1]
            j -= 1

        print(f"Pass {i} (inserting {value}): {arr}")


numbers = [23, 12, 18, 42, 29, 37, 15, 10]
print(f"Start:                 {numbers}")
insertion_sort(numbers)
print(f"Sorted:                {numbers}")

# Try it yourself:
# 1. What happens on a pass where nothing moves? (Look at pass 3.)
# 2. Change numbers to [1, 2, 3, 4, 5]. How many swaps happen in total?
# 3. Change numbers to [5, 4, 3, 2, 1]. How many swaps happen now?
