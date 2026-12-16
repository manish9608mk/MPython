"""Recursion depth and iterative alternatives.

Each recursive call normally needs another frame. Python does not
guarantee tail-call elimination. RecursionError is a safety limit,
not a solution to arbitrarily deep recursion. Prefer explicit stacks
for deep traversals instead of raising the recursion limit blindly.
"""
import sys

def factorial_recursive(n):
    if n < 0:
        raise ValueError("nonnegative input required")
    return 1 if n == 0 else n * factorial_recursive(n - 1)

def factorial_iterative(n):
    if n < 0:
        raise ValueError("nonnegative input required")
    result = 1
    for k in range(2, n + 1):
        result *= k
    return result

assert factorial_recursive(6) == factorial_iterative(6) == 720
assert factorial_iterative(0) == 1

def flatten_tree(tree):
    """Explicit stack: visits nested lists in left-to-right order."""
    stack = [tree]
    result = []
    while stack:
        value = stack.pop()
        if isinstance(value, list):
            stack.extend(reversed(value))
        else:
            result.append(value)
    return result

assert flatten_tree([1, [2, [3]], [], 4]) == [1, 2, 3, 4]
print("Configured recursion limit:", sys.getrecursionlimit())
# Recursive factorial uses O(n) frames; iterative uses O(1) variable
# slots, but big integer storage and arithmetic costs grow with n.
print("Recursion: checks passed")
