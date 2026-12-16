"""Search and sorting foundations.

Linear search needs no ordering. Binary search needs sorted input.
Insertion sort maintains a sorted prefix; useful for learning, not usually
a replacement for Python's stable built-in Timsort.
Worst-case insertion sort O(n²), best case O(n), auxiliary space O(1)
when sorting an existing list in place.
"""


def insertion_sort(values):
    for i in range(1, len(values)):
        item = values[i]
        j = i - 1
        while j >= 0 and values[j] > item:
            values[j + 1] = values[j]
            j -= 1
        values[j + 1] = item
    return values


def lower_bound(values, target):
    """First index whose value is >= target, or len(values)."""
    left, right = 0, len(values)
    while left < right:
        mid = (left + right) // 2
        if values[mid] < target:
            left = mid + 1
        else:
            right = mid
    return left


if __name__ == "__main__":
    for case in ([], [1], [4, 1, 2, 1], [3, 2, 1], [-1, -5, 0]):
        assert insertion_sort(case.copy()) == sorted(case)
    assert lower_bound([1, 2, 2, 5], 2) == 1
    assert lower_bound([1, 2, 2, 5], 6) == 4
    assert lower_bound([], 2) == 0
    print("Search and sorting: checks passed")
