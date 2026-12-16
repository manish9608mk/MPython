"""Strings: immutable sequences of Unicode code points.

Indexing selects one character; slicing uses [start:stop:step].
The stop index is excluded. Negative indexes count from the end.
Methods return new strings; they do not mutate the original.
"""

text = "  Python Programming  "
clean = text.strip()
assert clean == "Python Programming"
assert text.startswith("  ")
assert clean.lower() == "python programming"
assert clean.upper() == "PYTHON PROGRAMMING"
assert clean.replace("Programming", "Basics") == "Python Basics"
assert clean.split() == ["Python", "Programming"]
assert "-".join(["a", "b", "c"]) == "a-b-c"
assert clean.find("missing") == -1  # index() would raise ValueError
assert clean.count("m") == 2
assert clean.endswith("ing")
assert clean[:6] == "Python"
assert clean[::-1][::-1] == clean
assert "123".isdigit()
assert "abc".isalpha()
assert "abc123".isalnum()

# Formatting: width, alignment, precision and thousands separator.
name, score = "Asha", 87.456
print(f"{name:10s} | {score:6.2f}")
assert f"{12345:,}" == "12,345"
assert f"{0.125:.1%}" == "12.5%"

# Unicode text and UTF-8 bytes are different types.
word = "नमस्ते"
encoded = word.encode("utf-8")
assert encoded.decode("utf-8") == word
assert len(encoded) > len(word)
# len(str) counts code points, not necessarily visible characters.
assert len("e\u0301") == 2
import unicodedata
assert unicodedata.normalize("NFC", "e\u0301") == "é"

# Efficient construction: collect pieces, then join once.
pieces = [str(n) for n in range(5)]
assert ",".join(pieces) == "0,1,2,3,4"

# Practice: normalize "  HELLO  " to "hello".
assert "  HELLO  ".strip().lower() == "hello"
print("Strings: checks passed")
