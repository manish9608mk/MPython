"""Two reusable patterns: frequency maps and two pointers.

Frequency maps trade O(k) extra space for average O(n) counting.
Two pointers on sorted data avoid checking every pair.
Always state the precondition before using a pattern.
"""

def first_unique(text):
    counts = {}
    for char in text:
        counts[char] = counts.get(char, 0) + 1
    for char in text:
        if counts[char] == 1:
            return char
    return None


def pair_sum_sorted(numbers, target):
    """Sorted input required; return indices or None. O(n), O(1) space."""
    left, right = 0, len(numbers) - 1
    while left < right:
        total = numbers[left] + numbers[right]
        if total == target:
            return left, right
        if total < target:
            left += 1
        else:
            right -= 1
    return None


def pair_sum_unsorted(numbers, target):
    """Average O(n) time and O(n) space; preserve original indices."""
    seen = {}
    for index, number in enumerate(numbers):
        complement = target - number
        if complement in seen:
            return seen[complement], index
        seen[number] = index
    return None


if __name__ == "__main__":
    assert first_unique("swiss") == "w"
    assert first_unique("aabb") is None
    assert pair_sum_sorted([1, 2, 4, 7], 6) == (1, 2)
    assert pair_sum_sorted([1], 2) is None
    assert pair_sum_unsorted([3, 3], 6) == (0, 1)
    assert pair_sum_unsorted([], 6) is None
    print("Frequency and two pointers: checks passed")
