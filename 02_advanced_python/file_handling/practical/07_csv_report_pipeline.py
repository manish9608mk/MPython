"""Small robust file-processing pipeline: validation, logging, streaming.

The input format is a CSV with category and integer amount columns.
Process rows incrementally; reject malformed rows with useful context.
Aggregate in memory by category (O(k) space for k distinct categories).
Only publish a JSON report after all rows validate. The temporary output
lives beside the destination, enabling os.replace on the same filesystem.
This is atomic visibility, not a guarantee of crash durability.
"""
import csv
import json
import logging
import os
from pathlib import Path
from tempfile import NamedTemporaryFile, TemporaryDirectory

logger = logging.getLogger(__name__)

class ReportError(Exception):
    pass

def summarize(source):
    totals = {}
    with Path(source).open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames != ["category", "amount"]:
            raise ReportError("expected category,amount header")
        for row in reader:
            try:
                if None in row or not row["category"] or row["amount"] is None:
                    raise ValueError("missing or extra fields")
                category = row["category"].strip()
                amount = int(row["amount"])
                if not category:
                    raise ValueError("empty category")
            except ValueError as error:
                raise ReportError(f"CSV line {reader.line_num}: invalid record") from error
            totals[category] = totals.get(category, 0) + amount
    return totals

def publish(source, destination):
    destination = Path(destination)
    totals = summarize(source)
    temporary = None
    try:
        with NamedTemporaryFile(mode="w", encoding="utf-8",
                                dir=destination.parent, delete=False) as handle:
            temporary = Path(handle.name)
            json.dump(totals, handle, indent=2, sort_keys=True)
        os.replace(temporary, destination)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)
    logger.info("Published %d categories", len(totals))
    return totals

def main():
    with TemporaryDirectory() as folder:
        root = Path(folder)
        source, target = root / "input.csv", root / "report.json"
        source.write_text("category,amount\nfood,10\nbooks,20\nfood,5\n", encoding="utf-8")
        assert publish(source, target) == {"food": 15, "books": 20}
        previous = target.read_bytes()
        source.write_text("category,amount\nfood,bad\n", encoding="utf-8")
        try:
            publish(source, target)
        except ReportError as error:
            assert isinstance(error.__cause__, ValueError)
        else:
            raise AssertionError("bad input accepted")
        assert target.read_bytes() == previous
    print("CSV report pipeline: checks passed")

if __name__ == "__main__":
    main()
