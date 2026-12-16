"""Object identity, aliasing, mutability and copying.

Assignment does not copy an object.
a ----> [1, 2] <---- b  (both names refer to the same list)
A shallow copy creates a new outer container but shares nested objects.
A deep copy recursively copies ordinary nested mutable objects.
"""

from copy import copy, deepcopy

a = [1, 2]
b = a
assert a is b
b.append(3)
assert a == [1, 2, 3]

c = a.copy()
assert c == a and c is not a
c.append(4)
assert a == [1, 2, 3]

original = [[1, 2], [3]]
shallow = copy(original)
deep = deepcopy(original)
shallow[0].append(9)
assert original == [[1, 2, 9], [3]]
assert deep == [[1, 2], [3]]

# Rebinding a name leaves the original object alone.
x = "abc"
y = x
x += "d"
assert y == "abc"

# Equality tests value; identity tests whether it is the same object.
assert [1] == [1]
assert [1] is not [1]
missing = None
assert missing is None
# Never rely on integer/string interning for value comparisons.

# A tuple is immutable, but contained objects may be mutable.
record = ("Asha", [80])
record[1].append(90)
assert record == ("Asha", [80, 90])

# Common trap: repeated rows share a list.
bad = [[0] * 2] * 3
bad[0][0] = 1
assert bad == [[1, 0], [1, 0], [1, 0]]
good = [[0] * 2 for _ in range(3)]
good[0][0] = 1
assert good == [[1, 0], [0, 0], [0, 0]]

# Deep copy is not a universal cloning strategy for files, sockets, etc.
print("References and copying: checks passed")
