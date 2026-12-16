"""Counter and defaultdict: common dictionary patterns.

Counter counts hashable objects, with missing counts defaulting to zero.
defaultdict calls a factory on missing-key subscription, not on get().
Counting/grouping is average O(n) time and O(k) or O(n) space.
"""

from collections import Counter, defaultdict

counts = Counter("banana")
assert counts["a"] == 3 and counts["z"] == 0
assert counts.most_common(1) == [("a", 3)]
counts.update("a")
assert counts["a"] == 4
assert Counter("ab") + Counter("bc") == Counter({"b": 2, "a": 1, "c": 1})

groups = defaultdict(list)
for team, person in [("data", "Asha"), ("web", "Ravi"), ("data", "Meera")]:
    groups[team].append(person)
assert dict(groups) == {"data": ["Asha", "Meera"], "web": ["Ravi"]}
assert groups.get("other") is None
assert "other" not in groups
assert groups["other"] == []
assert "other" in groups

totals = defaultdict(int)
for product, price in [("pen", 10), ("book", 50), ("pen", 20)]:
    totals[product] += price
assert dict(totals) == {"pen": 30, "book": 50}
print("Counter and defaultdict: checks passed")
