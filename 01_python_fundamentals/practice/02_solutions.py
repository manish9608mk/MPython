"""Reference solutions to the 20 coding tasks in 01_questions.md.

Try each problem first. All examples use the standard library.
Complexities assume ordinary constant-cost operations on elements.
"""

from collections import Counter, defaultdict
from bisect import bisect_left
from heapq import nlargest
from math import isqrt


def normalize(text):  # O(n) time/space
    return " ".join(text.lower().split())


def parse_mark(text):
    value = int(text.strip())
    if not 0 <= value <= 100:
        raise ValueError("Mark out of range")
    return value


def vowel_count(text):  # O(n) time, O(1) auxiliary space
    return sum(char.lower() in "aeiou" for char in text)


def palindrome(text):  # O(n) time/space
    clean = "".join(char for char in text.casefold() if char.isalnum())
    return clean == clean[::-1]


def unique_ordered(values):  # average O(n) time, O(k) space
    return list(dict.fromkeys(values))


def second_largest(values):  # O(n) time, O(1) extra space
    first = second = None
    for x in values:
        if first is None or x > first:
            first, second = x, first
        elif x < first and (second is None or x > second):
            second = x
    return second


def flatten(rows):  # O(total elements) time/output
    return [x for row in rows for x in row]


def group_by_length(words):
    groups = defaultdict(list)
    for word in words:
        groups[len(word)].append(word)
    return dict(groups)


def word_frequency(text):
    return dict(Counter(text.lower().split()))


def common_values(a, b):
    return sorted(set(a) & set(b))


def first_unique(text):
    counts = Counter(text)
    return next((c for c in text if counts[c] == 1), None)


def leap_year(year):
    return year % 400 == 0 or (year % 4 == 0 and year % 100 != 0)


def is_prime(n):  # O(sqrt(n)) trial divisions
    return n >= 2 and all(n % d != 0 for d in range(2, isqrt(n) + 1))


def pair_sum(values, target):
    seen = {}
    for i, x in enumerate(values):
        if target - x in seen:
            return seen[target - x], i
        seen[x] = i
    return None


def maximum_window(values, k):
    if not 1 <= k <= len(values):
        raise ValueError("Invalid window size")
    current = sum(values[i] for i in range(k))
    best = current
    for i in range(k, len(values)):
        current += values[i] - values[i-k]
        best = max(best, current)
    return best


def prefix(values):
    result = [0]
    for x in values:
        result.append(result[-1] + x)
    return result


def query(prefix_values, left, right):
    if not 0 <= left <= right < len(prefix_values):
        raise ValueError("Invalid range")
    return prefix_values[right] - prefix_values[left]


def first_index(values, target):
    i = bisect_left(values, target)
    return i if i < len(values) and values[i] == target else -1


def balanced(text):
    pairs = {"(": ")", "[": "]", "{": "}"}
    stack = []
    for char in text:
        if char in pairs:
            stack.append(pairs[char])
        elif char in pairs.values():
            if not stack or stack.pop() != char:
                return False
    return not stack


def top_k(values, k):
    return nlargest(k, values) if k > 0 else []


def totals(rows):
    result = defaultdict(int)
    for category, amount in rows:
        result[category] += amount
    return dict(result)


if __name__ == "__main__":
    assert normalize("  HELLO   World ") == "hello world"
    assert parse_mark(" 90 ") == 90
    for raw in ("-1", "101", "abc"):
        try:
            parse_mark(raw)
        except ValueError:
            pass
        else:
            raise AssertionError("Invalid mark accepted")
    assert vowel_count("Python is fun") == 3
    assert palindrome("A man, a plan, a canal: Panama")
    assert not palindrome("abc")
    assert unique_ordered([3, 1, 3, 2]) == [3, 1, 2]
    assert second_largest([4, 4, 2, 1]) == 2
    assert second_largest([]) is None
    assert second_largest([4, 4]) is None
    assert second_largest([-3, -1, -2]) == -2
    assert flatten([[1, 2], [], [3]]) == [1, 2, 3]
    assert group_by_length(["a", "to", "be"]) == {1: ["a"], 2: ["to", "be"]}
    assert word_frequency("a B a") == {"a": 2, "b": 1}
    assert common_values([1, 2, 2], [2, 3]) == [2]
    assert first_unique("swiss") == "w"
    assert first_unique("") is None
    assert not leap_year(1900) and leap_year(2000)
    assert is_prime(29) and not is_prime(1) and not is_prime(49)
    assert pair_sum([3, 3], 6) == (0, 1)
    assert pair_sum([1], 2) is None
    assert maximum_window([2, 1, 5, 1, 3], 3) == 9
    assert maximum_window([-5, -2, -4], 2) == -6
    assert query(prefix([2, -1, 4]), 1, 3) == 3
    assert first_index([1, 2, 2, 4], 2) == 1
    assert first_index([], 2) == -1
    assert balanced("a[()]") and not balanced("([)]")
    assert top_k([5, 1, 9, 9, 2], 3) == [9, 9, 5]
    assert totals([("food", 10), ("food", 20)]) == {"food": 30}
    print("20 practice solution checks passed")
