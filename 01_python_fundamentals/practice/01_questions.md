# Phase 01 — Independent practice

Use Python 3.10+ and the standard library only. Solve without reading the solutions first. For each coding question, predict output for a normal, boundary and invalid input where relevant. Then compare with [reference solutions](02_solutions.py).

## A. Predict the output (concepts)

1. What are the types of 10, 10.0, True, None and "10"?
2. What does bool("False") return? Why?
3. Evaluate -7 // 3, -7 % 3, 2 ** 3 ** 2 and -2 ** 2.
4. Explain why 0.1 + 0.2 may not equal 0.3 exactly.
5. What is "python"[1:5:2]? What is "python"[::-1]?
6. Why does input() + input() concatenate rather than add numbers?
7. Given a = [1,2]; b = a; b.append(3), what is a? Are a and b identical?
8. Given a = [[1],[2]]; b = a.copy(); b[0].append(3), what is a?
9. What is wrong with grid = [[0]*2]*3?
10. Why is (1,) a tuple but (1) an integer?
11. Can (1, [2]) be a dictionary key? Explain.
12. Why does print(items.sort()) display None?
13. What are the union, intersection and symmetric difference of {1,2} and {2,3}?
14. Is set.pop() guaranteed to remove a random element?
15. What happens to d.keys() after a new key is inserted?
16. Explain the pitfall of dict.fromkeys(["a","b"], []).
17. Does 0 or 9 evaluate to True or 9?
18. Does False and (1/0) raise an exception?
19. What happens when a loop with else exits using break?
20. What is list(range(5,0,-2))?
21. What happens when zip pairs a list of length 3 and one of length 2?
22. What are all([]) and any([])?
23. Why is a consumed map iterator empty on a second traversal?
24. Explain list membership vs set membership typical complexity.
25. What are the costs of deque.popleft(), heapq.heappush() and bisect.insort()?

## B. Coding tasks

| # | Task | Example |
| --- | --- | --- |
| 1 | Normalize a sentence: collapse whitespace and lowercase | "  HELLO   World " → "hello world" |
| 2 | Parse integer mark in range 0–100, invalid → ValueError | " 90 " → 90 |
| 3 | Count vowels case-insensitively | "Python is fun" → 3 |
| 4 | Palindrome ignoring non-alphanumeric characters and case | "A man, a plan, a canal: Panama" → True |
| 5 | Remove duplicates preserving first occurrence | [3,1,3,2] → [3,1,2] |
| 6 | Second distinct largest or None | [4,4,2,1] → 2 |
| 7 | Flatten one level of nested lists | [[1,2],[],[3]] → [1,2,3] |
| 8 | Group words by length | ["a","to","be"] → {1:["a"],2:["to","be"]} |
| 9 | Word frequency, case-insensitive, whitespace-separated | "a B a" → {"a":2,"b":1} |
| 10 | Common distinct values, sorted | [1,2,2], [2,3] → [2] |
| 11 | Find first unique character or None | "swiss" → "w" |
| 12 | Check leap year | 1900 → False; 2000 → True |
| 13 | Prime checker | 29 → True; 1 → False |
| 14 | Pair-sum indices in unsorted list or None | [3,3], 6 → (0,1) |
| 15 | Maximum sum of exactly k consecutive values | [2,1,5,1,3], 3 → 9 |
| 16 | Prefix-sum range queries [left,right) | [2,-1,4], 1,3 → 3 |
| 17 | First index of target in sorted sequence or -1 | [1,2,2,4], 2 → 1 |
| 18 | Balanced brackets, ignore other characters | "a[()]" → True |
| 19 | Top k values in descending order (duplicates count) | [5,1,9,9,2], 3 → [9,9,5] |
| 20 | Group transaction amounts by category | [("food",10),("food",20)] → {"food":30} |

## C. Challenge tasks

- Compare naive pair search O(n²) with a hash map. Write both and compare results.
- Implement a FIFO task queue with deque and explain why list.pop(0) is slower.
- Implement sorted insertion using bisect and explain why insertion is still O(n).
- Extend the student manager with subject-wise averages and a search menu.
- Write three tests that would expose accidental mutation or aliasing.
- For every solution, explain time and auxiliary space complexity aloud.

## D. Self-assessment

Mark a topic learned only after you can explain it, predict a tricky example, solve a fresh task and test your code without the reference.
