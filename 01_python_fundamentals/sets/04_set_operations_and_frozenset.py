"""Sets: uniqueness, membership and set algebra.

Sets are unordered collections of hashable elements.
Membership/add/discard are average O(1), worst O(n).
pop removes an arbitrary element, NOT a uniformly random element.
Use frozenset when an immutable, hashable set is needed.
"""

python = {"Asha", "Ravi", "Meera"}
sql = {"Ravi", "Meera", "Kabir"}
assert python | sql == {"Asha", "Ravi", "Meera", "Kabir"}
assert python & sql == {"Ravi", "Meera"}
assert python - sql == {"Asha"}
assert python ^ sql == {"Asha", "Kabir"}
assert {"Ravi"} <= python
assert python >= {"Meera"}
assert {"Asha"}.isdisjoint(sql)
assert set([1, 1, 2]) == {1, 2}
assert isinstance({}, dict)
assert isinstance(set(), set)

# In-place methods change the original.
skills = python.copy()
skills.intersection_update(sql)
assert skills == {"Ravi", "Meera"}
skills.discard("missing")
assert len(skills) == 2

# A frozenset can be used as a key.
groups = {frozenset({"python", "sql"}): "data"}
assert groups[frozenset({"sql", "python"})] == "data"

# Keep first occurrence order when removing duplicates.
assert list(dict.fromkeys([3, 1, 3, 2])) == [3, 1, 2]
print("Sets: checks passed")
