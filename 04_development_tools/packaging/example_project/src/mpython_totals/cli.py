"""CLI boundary: parse arguments, read a file and render a result."""

import argparse
import json
import logging
from collections.abc import Sequence
from pathlib import Path

from .core import RecordError, read_totals

logger = logging.getLogger(__name__)


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Summarize category:amount lines")
    parser.add_argument("path", type=Path)
    args = parser.parse_args(argv)
    try:
        with args.path.open(encoding="utf-8") as handle:
            totals = read_totals(handle)
    except (OSError, UnicodeError, RecordError) as error:
        logger.error("Cannot read records: %s", error)
        return 1
    print(json.dumps(totals, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
