"""Truthiness, comparisons and defensive branching.

if evaluates truthiness, not just literal True/False.
False-like built-ins: None, False, numeric zero and empty containers.
A nonempty string such as "False" is truthy.
and/or return one operand and may skip evaluating the next operand.
"""

assert not any([None, False, 0, 0.0, "", [], (), {}, set()])
assert bool("False")
assert 10 <= 15 < 20
assert ("" or "fallback") == "fallback"
assert (None and 1 / 0) is None

def access_level(role, logged_in):
    # Both conditions are required. 'or' here would allow unauthorized users.
    if not logged_in:
        return "login required"
    if role == "admin":
        return "admin"
    return "member"

assert access_level("admin", False) == "login required"
assert access_level("member", True) == "member"
assert access_level("admin", True) == "admin"

# Distinguish missing from zero.
score = 0
assert score is not None
# score or 100 would incorrectly replace a legitimate zero.
assert (100 if score is None else score) == 0

def classify(status):
    # Python 3.10+: match is structural pattern matching.
    match status:
        case 200 | 201:
            return "success"
        case 404:
            return "not found"
        case code if 500 <= code < 600:
            return "server error"
        case _:
            return "other"

assert classify(201) == "success"
assert classify(503) == "server error"
assert classify(418) == "other"
print("Conditionals: checks passed")
