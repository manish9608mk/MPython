"""Integration at the filesystem boundary, and isolated failure injection."""

from pathlib import Path
from unittest.mock import patch

import pytest

from mpython_totals.cli import main


def test_cli(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    source = tmp_path / "records.txt"
    source.write_text("food:5\nfood:7\n", encoding="utf-8")
    assert main([str(source)]) == 0
    assert capsys.readouterr().out.strip() == '{"food": 12}'


def test_missing_file(tmp_path: Path, caplog: pytest.LogCaptureFixture) -> None:
    assert main([str(tmp_path / "absent")]) == 1
    assert "Cannot read records" in caplog.text


def test_invalid_file(tmp_path: Path) -> None:
    source = tmp_path / "bad.txt"
    source.write_text("broken", encoding="utf-8")
    assert main([str(source)]) == 1


def test_mocked_io() -> None:
    # Patch where the dependency is looked up, not an unrelated module.
    with patch("mpython_totals.cli.Path.open", side_effect=PermissionError("demo")):
        assert main(["unused.txt"]) == 1


def test_invalid_utf8(tmp_path: Path) -> None:
    source = tmp_path / "bad-encoding.txt"
    source.write_bytes(b"\xff")
    assert main([str(source)]) == 1
