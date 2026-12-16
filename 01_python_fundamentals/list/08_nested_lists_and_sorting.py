"""Nested lists, sorting and complexity.

CPython list is a dynamic array of references.
Index O(1), append amortized O(1), insert/delete near front O(n),
membership O(n), slicing k items O(k), sorting O(n log n) worst case.
These are common CPython costs, not language-level guarantees.
"""

numbers = [4, 1, 3, 1]
assert numbers.count(1) == 2
assert numbers.index(3) == 2
assert sorted(numbers) == [1, 1, 3, 4]
assert numbers == [4, 1, 3, 1]
result = numbers.sort()
assert result is None  # sorts in place
assert numbers == [1, 1, 3, 4]

students = [("Asha", 80), ("Ravi", 90), ("Meera", 80)]
assert sorted(students, key=lambda row: -row[1]) == [
    ("Ravi", 90), ("Asha", 80), ("Meera", 80)
]  # stable sorting preserves order of ties

# Nested lists: rows and columns.
matrix = [[1, 2, 3], [4, 5, 6]]
assert matrix[1][2] == 6
assert [sum(row) for row in matrix] == [6, 15]
assert [x for row in matrix for x in row] == [1, 2, 3, 4, 5, 6]
assert [list(col) for col in zip(*matrix)] == [[1, 4], [2, 5], [3, 6]]

# Do not remove items while iterating over the same list.
values = [1, 2, 2, 3, 4]
values = [x for x in values if x != 2]
assert values == [1, 3, 4]
print("Nested lists and sorting: checks passed")
