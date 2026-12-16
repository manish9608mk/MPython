"""Parameterized unit tests and a fixture."""

import pytest

from mpython_totals import RecordError, read_totals


@pytest.fixture
def records() -> list[str]:
    return ["books:10", "food:20", "books:-3", ""]


def test_totals(records: list[str]) -> None:
    assert read_totals(records) == {"books": 7, "food": 20}


@pytest.mark.parametrize(
    ("lines", "expected"),
    [
        ([], {}),
        (["  "], {}),
        ([" a : 0 "], {"a": 0}),
        (["a:1", "a:2"], {"a": 3}),
    ],
)
def test_edge_cases(lines: list[str], expected: dict[str, int]) -> None:
    assert read_totals(lines) == expected


@pytest.mark.parametrize("line", ["missing", ":1", "a:bad", "a:1:2"])
def test_invalid(line: str) -> None:
    with pytest.raises(RecordError, match="line 1"):
        read_totals([line])
