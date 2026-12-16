"""Stack (LIFO) and queue (FIFO).

A list is a good stack: append/pop at the right are amortized O(1).
Use deque for a queue: append and popleft are O(1).
list.pop(0) shifts remaining references and costs O(n).
deque indexing near the middle is O(n).
"""

from collections import deque

stack = []
stack.append("first")
stack.append("second")
assert stack.pop() == "second"

queue = deque(["first", "second"])
queue.append("third")
assert queue.popleft() == "first"
queue.appendleft("urgent")
assert queue.popleft() == "urgent"

# Bounded deque automatically discards items at the opposite end.
recent = deque(maxlen=3)
for event in range(5):
    recent.append(event)
assert list(recent) == [2, 3, 4]

def balanced_brackets(text):
    opening = {"(": ")", "[": "]", "{": "}"}
    stack = []
    for char in text:
        if char in opening:
            stack.append(opening[char])
        elif char in opening.values():
            if not stack or stack.pop() != char:
                return False
    return not stack

assert balanced_brackets("a[()]")
assert not balanced_brackets("([)]")
assert not balanced_brackets(")")
assert balanced_brackets("")
print("Deque, stack and queue: checks passed")
