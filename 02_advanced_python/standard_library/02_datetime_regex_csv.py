"""Common data-processing tools.

Use timezone-aware datetime values for instants; use date for calendar
days. Regex fullmatch validates an entire string. csv handles quoting
and delimiters; do not split CSV lines manually.
"""
from datetime import datetime, timezone, timedelta
from zoneinfo import ZoneInfo
import re
import csv
import io

stamp = datetime(2025, 1, 1, 0, 0, tzinfo=timezone.utc)
# Fixed offset example requires no external timezone database.
assert stamp.astimezone(timezone(timedelta(hours=5, minutes=30))).hour == 5
assert stamp.isoformat() == "2025-01-01T00:00:00+00:00"
# ZoneInfo("Asia/Kolkata") uses IANA timezone data where installed.
assert re.fullmatch(r"[A-Z]{2}[0-9]{3}", "AB123")
assert not re.fullmatch(r"[A-Z]{2}[0-9]{3}", "AB123x")
assert re.findall(r"\d+", "x12 y34") == ["12", "34"]
buffer = io.StringIO(newline="")
writer = csv.DictWriter(buffer, fieldnames=["name", "city"])
writer.writeheader()
writer.writerow({"name": "Asha", "city": "New Delhi, India"})
buffer.seek(0)
assert list(csv.DictReader(buffer)) == [{"name": "Asha", "city": "New Delhi, India"}]
print("Date, regex and CSV: checks passed")
