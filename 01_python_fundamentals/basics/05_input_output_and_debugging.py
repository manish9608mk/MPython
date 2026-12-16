"""Input/output, validation and debugging fundamentals.

input() returns text. Convert only after checking the intended format.
Use print(..., sep=..., end=...) to control output.
SyntaxError: invalid grammar; runtime error: execution failed;
logic error: program runs but result is wrong.

Use a small reproducible input, inspect values/types, then fix one issue.
"""

def parse_score(raw):
    """Return an integer score from 0 to 100, or raise ValueError."""
    score = int(raw.strip())
    if not 0 <= score <= 100:
        raise ValueError("Score must be between 0 and 100")
    return score


def main():
    print("Python", "Fundamentals", sep=" | ")
    print("Loading", end="... ")
    print("done")
    assert parse_score(" 85 ") == 85
    for raw in ("abc", "-1", "101", ""):
        try:
            parse_score(raw)
        except ValueError:
            print(f"Rejected: {raw!r}")
        else:
            raise AssertionError("Expected invalid input")
    # Uncomment for interactive practice:
    # raw = input("Enter a score: ")
    # print(parse_score(raw))
    print("Input/output: checks passed")


if __name__ == "__main__":
    main()
