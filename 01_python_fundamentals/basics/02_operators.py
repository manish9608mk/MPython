"""Operators: meaning, precedence and common traps.

Arithmetic: + - * / // % **.
Comparison: == != < <= > >=; comparisons can be chained.
Logical: and, or, not; and/or return operands, not necessarily bool.
Membership: in, not in. Identity: is, is not (not value equality).
Bitwise: &, |, ^, ~, <<, >> on integers.
Use parentheses when precedence is not obvious.
"""

assert 7 / 2 == 3.5
assert 7 // 2 == 3
assert -7 // 2 == -4  # floor, not truncation
assert -7 % 2 == 1
assert (-7 // 2) * 2 + (-7 % 2) == -7
assert 2 ** 3 ** 2 == 512  # right associative
assert -2 ** 2 == -4
assert (-2) ** 2 == 4
assert 1 < 3 < 5
assert "py" in "python"
assert "a" in {"a": 1}  # dictionary membership checks keys

# Logical operators short-circuit: the second operand may not run.
assert (0 and 1 / 0) == 0
assert ("name" or "default") == "name"
assert not []

# Bitwise: 6 = 110, 3 = 011.
assert 6 & 3 == 2
assert 6 | 3 == 7
assert 6 ^ 3 == 5
assert ~6 == -7
assert 3 << 2 == 12
assert 12 >> 2 == 3

# Augmented assignment may mutate or rebind, depending on type.
a = [1]
b = a
a += [2]
assert b == [1, 2]
a = a + [3]
assert b == [1, 2]

# Practice: predict -5 % 3, 2 + 3 * 4, 4 & 1.
# Answers: 1, 14, 0.
print("Operators: checks passed")
