"""Dictionaries: hash tables, grouping and comprehensions.

Keys must be hashable; values may be any object.
Insertion order is guaranteed in Python 3.7+.
Lookup, insertion and deletion average O(1), worst O(n).
Iterating all items costs O(n).
"""

scores = {"Asha": 80, "Ravi": 90}
assert scores.get("Meera", 0) == 0
assert scores.setdefault("Meera", 85) == 85
assert scores.setdefault("Meera", 99) == 85
assert dict.fromkeys(["a", "b"], 0) == {"a": 0, "b": 0}
assert {"a": 1} | {"a": 2, "b": 3} == {"a": 2, "b": 3}
passed = {name: score for name, score in scores.items() if score >= 85}
assert passed == {"Ravi": 90, "Meera": 85}

# Views reflect subsequent changes.
keys = scores.keys()
scores["Kabir"] = 75
assert "Kabir" in keys

# Group records without an external dependency.
rows = [("python", "Asha"), ("sql", "Ravi"), ("python", "Meera")]
groups = {}
for subject, name in rows:
    groups.setdefault(subject, []).append(name)
assert groups == {"python": ["Asha", "Meera"], "sql": ["Ravi"]}

# fromkeys with a mutable default shares a single object.
bad = dict.fromkeys(["a", "b"], [])
bad["a"].append(1)
assert bad["b"] == [1]
good = {key: [] for key in ("a", "b")}
good["a"].append(1)
assert good["b"] == []
print("Dictionaries: checks passed")
