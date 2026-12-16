# Choosing Python collections

Read the examples in order: [Counter/defaultdict](01_counter_and_defaultdict.py), [deque](02_deque_stack_and_queue.py), [heap/bisect](03_heapq_and_bisect.py).

| Structure | Best use | Typical operation cost |
| --- | --- | --- |
| list | Ordered sequence, stack, index access | Index O(1), append amortized O(1), search O(n) |
| tuple | Fixed sequence, composite keys if hashable | Index O(1), search O(n) |
| set | Uniqueness and membership | Average lookup O(1), worst O(n) |
| dict | Key/value lookup | Average lookup O(1), worst O(n) |
| deque | FIFO queue, sliding history | End operations O(1) |
| Counter | Frequencies | Average O(n) to count n hashable values |
| defaultdict | Grouping, accumulation | Average O(1) key operation |
| heapq | Priority queue, top-k | Push/pop O(log n), peek O(1) |
| bisect | Search insertion boundary in sorted list | Search O(log n), insertion O(n) |

These are typical CPython costs for ordinary constant-cost comparisons/hashes. Actual costs depend on the values and implementation. No guarantee that hash tables are always constant time.

Practice: choose the structure before coding. Explain why a list is a poor FIFO queue, why a heap is not a sorted list, and why a set loses duplicate counts.
