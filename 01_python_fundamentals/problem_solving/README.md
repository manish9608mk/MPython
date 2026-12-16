# Problem-solving patterns

1. [Frequency maps and two pointers](01_frequency_and_two_pointers.py)
2. [Sliding window and prefix sums](02_sliding_window_and_prefix_sum.py)
3. [Search and sorting](03_search_and_sorting.py)

For each problem, write down: input, output, constraints, simple approach, optimized approach, invariant, complexity, edge cases.

| Pattern | Recognition clue | Important limitation |
| --- | --- | --- |
| Frequency map | Counts or duplicates | Keys must be hashable |
| Two pointers | Ordered pair search | Sorting changes indices unless preserved |
| Fixed sliding window | Consecutive k elements | Validate k |
| Prefix sum | Many range-sum queries | Updates invalidate subsequent sums |
| Binary search | Monotonic condition | Sorted data or another monotonic predicate |

Do not memorize code. Trace it with a small example, close the lesson, implement it again, then test empty, duplicate and boundary inputs.

Trees, graphs, dynamic programming and full DSA curriculum are later extensions; this module covers foundational patterns only.
