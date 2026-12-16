"""Complexity describes growth, not exact execution time.

n = input length; m = another independent input length.
O(1): constant work; O(log n): repeated halving;
O(n): one traversal; O(n log n): efficient comparison sorting;
O(n*m): every pair from two independent inputs.
Nested loops are not always quadratic: a shared pointer may move only n times.
Auxiliary space excludes input and usually excludes required output.
"""

def linear_search(values, target):
    for index, value in enumerate(values):
        if value == target:
            return index
    return -1  # O(n) time, O(1) auxiliary space


def binary_search(values, target):
    """Sorted input required. O(log n) time, O(1) extra space."""
    left, right = 0, len(values)
    while left < right:
        mid = (left + right) // 2
        if values[mid] < target:
            left = mid + 1
        else:
            right = mid
    return left if left < len(values) and values[left] == target else -1


def frequencies(values):
    counts = {}
    for value in values:
        counts[value] = counts.get(value, 0) + 1
    return counts  # average O(n) time, O(k) space for k distinct values


def pair_count(a, b):
    count = 0
    for x in a:
        for y in b:
            if x == y:
                count += 1
    return count  # O(n*m), not automatically O(n**2)


assert linear_search([3, 1, 2], 1) == 1
assert linear_search([], 1) == -1
assert binary_search([1, 2, 2, 4], 2) == 1
assert binary_search([], 2) == -1
assert binary_search([1, 4], 2) == -1
assert frequencies("banana") == {"b": 1, "a": 3, "n": 2}
assert pair_count([1, 1, 2], [1, 2]) == 3
# Loop else executes only when no break occurs, including zero iterations.
for value in [1, 3, 5]:
    if value % 2 == 0:
        break
else:
    print("No even number")
print("Complexity and patterns: checks passed")
