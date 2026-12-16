"""Priority queues and sorted search.

heapq is a min-heap: smallest element is at index 0.
heapify O(n), push/pop O(log n), peek O(1).
A heap is not a fully sorted list.
bisect_left/right find insertion boundaries in sorted data in O(log n).
insort still costs O(n), because list insertion shifts elements.
"""

import heapq
from bisect import bisect_left, bisect_right, insort

heap = [7, 2, 9, 1]
heapq.heapify(heap)
assert heap[0] == 1
heapq.heappush(heap, 0)
assert heapq.heappop(heap) == 0
assert heapq.heappop(heap) == 1

def top_k(values, k):
    """Return k largest values in descending order, O(n log k) for k >= 2."""
    if k <= 0:
        return []
    best = []
    for value in values:
        if len(best) < k:
            heapq.heappush(best, value)
        elif value > best[0]:
            heapq.heapreplace(best, value)
    return sorted(best, reverse=True)

assert top_k([5, 1, 9, 9, 2], 3) == [9, 9, 5]
assert top_k([1], 3) == [1]
assert top_k([], 3) == []
assert top_k([1], 0) == []

ordered = [1, 2, 2, 5]
assert bisect_left(ordered, 2) == 1
assert bisect_right(ordered, 2) == 3
assert bisect_right(ordered, 2) - bisect_left(ordered, 2) == 2
insort(ordered, 3)
assert ordered == [1, 2, 2, 3, 5]
print("Heap and bisect: checks passed")
