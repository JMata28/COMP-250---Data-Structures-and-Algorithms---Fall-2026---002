# Merge Sort - Example 1: Step-by-step walkthrough
# Prints every split and every merge so you can follow the recursion.
# Lines are indented by how deep we are in the recursion.

def merge_sort(arr, depth=0):
    indent = "    " * depth
    if len(arr) > 1:
        left_arr = arr[:len(arr)//2]
        right_arr = arr[len(arr)//2:]
        print(f"{indent}Split {arr} -> {left_arr} {right_arr}")

        # recursion: sort each half
        merge_sort(left_arr, depth + 1)
        merge_sort(right_arr, depth + 1)

        # merge
        i = 0  # left_arr idx
        j = 0  # right_arr idx
        k = 0  # merged array idx
        while i < len(left_arr) and j < len(right_arr):
            # <= (not <) keeps the sort STABLE: on a tie, the value
            # from the left half goes first, so equal values keep
            # their original order.
            if left_arr[i] <= right_arr[j]:
                arr[k] = left_arr[i]
                i += 1
            else:
                arr[k] = right_arr[j]
                j += 1
            k += 1

        # Copy whatever is left in left_arr (no comparisons needed)
        while i < len(left_arr):
            arr[k] = left_arr[i]
            i += 1
            k += 1

        # Copy whatever is left in right_arr (no comparisons needed)
        while j < len(right_arr):
            arr[k] = right_arr[j]
            j += 1
            k += 1

        print(f"{indent}Merge {left_arr} + {right_arr} -> {arr}")


# ---------- TEST LISTS: add your own! ----------
test_lists = [
    [2, 6, 5, 1, 7, 4, 3],      # the example from class
    [38, 27, 43, 3, 9, 82, 10],
    [1, 2, 3, 4, 5],            # already sorted
    [5, 4, 3, 2, 1],            # reverse order
    [4, 1, 4, 2, 1],            # duplicates
    [42],                       # one element (base case, nothing to do)
    [],                         # empty list (base case, nothing to do)
]

for numbers in test_lists:
    print(f"\n===== Sorting {numbers} =====")
    merge_sort(numbers)
    print(f"Result: {numbers}")

# Try it yourself:
# 1. In the class example, which half gets fully sorted first: left or right? Why?
# 2. Count the "Split" lines for a list of 7 elements. Is it always n - 1?
# 3. Change <= to < and sort [4, 1, 4, 2, 1]. Does the result change?
#    (Hint: the numbers look the same, but which 4 ends up first?)
