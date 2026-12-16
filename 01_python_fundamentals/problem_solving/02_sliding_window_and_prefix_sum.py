"""Sliding window and prefix sums.

Fixed window: remove the element leaving, add the element entering.
Example [2, 1, 5, 1, 3], k=3:
    [2,1,5] -> 8; [1,5,1] -> 7; [5,1,3] -> 9.
Prefix sums: prefix[i] stores the sum of the first i elements.
Sum of half-open range [left, right) = prefix[right] - prefix[left].
"""


def max_window_sum(values, k):
    """O(n) time, O(1) extra space; works with negative values."""
    if not 1 <= k <= len(values):
        raise ValueError("Invalid window size")
    current = sum(values[i] for i in range(k))
    best = current
    for right in range(k, len(values)):
        current += values[right] - values[right - k]
        best = max(best, current)
    return best


def prefix_sums(values):
    """O(n) preprocessing and storage."""
    prefix = [0]
    for value in values:
        prefix.append(prefix[-1] + value)
    return prefix


def range_sum(prefix, left, right):
    """O(1) per query. right is exclusive."""
    if not 0 <= left <= right < len(prefix):
        raise ValueError("Invalid range")
    return prefix[right] - prefix[left]


if __name__ == "__main__":
    assert max_window_sum([2, 1, 5, 1, 3], 3) == 9
    assert max_window_sum([-5, -2, -4], 2) == -6
    assert max_window_sum([7], 1) == 7
    p = prefix_sums([2, -1, 4])
    assert p == [0, 2, 1, 5]
    assert range_sum(p, 1, 3) == 3
    assert range_sum(p, 1, 1) == 0
    print("Sliding window and prefix sums: checks passed")
