"""Small testable business logic, independent of CLI and filesystem."""

from collections.abc import Iterable


class RecordError(ValueError):
    """A line is not a valid category and integer amount."""


def read_totals(lines: Iterable[str]) -> dict[str, int]:
    """Aggregate category:amount records; ignore blank lines."""
    totals: dict[str, int] = {}
    for number, line in enumerate(lines, start=1):
        if not line.strip():
            continue
        category, separator, raw = line.partition(":")
        category = category.strip()
        if not separator or not category:
            raise RecordError(f"line {number}: expected category:amount")
        try:
            amount = int(raw.strip())
        except ValueError as error:
            raise RecordError(f"line {number}: invalid integer") from error
        totals[category] = totals.get(category, 0) + amount
    return totals
