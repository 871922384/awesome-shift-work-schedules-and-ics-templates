#!/usr/bin/env python3
"""Validate all CSV and RFC 5545 ICS shift schedule templates in schedules/."""

import csv
import glob
import os
import sys
from datetime import date

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCHED = os.path.join(ROOT, "schedules")

REQUIRED_CSV_COLS = [
    "day_in_cycle",
    "sample_date",
    "weekday",
    "shift_code",
    "shift_name",
    "start_time",
    "end_time",
    "spans_next_day",
    "hours",
    "notes",
]


def unfold_ics(raw_bytes: bytes):
    assert b"\r\n" in raw_bytes, "ICS must use CRLF (\\r\\n) line endings per RFC 5545"
    # Verify no bare LF
    stripped = raw_bytes.replace(b"\r\n", b"")
    assert b"\n" not in stripped and b"\r" not in stripped, "Found bare LF or CR in ICS"

    physical_lines = raw_bytes.decode("utf-8").split("\r\n")
    if physical_lines and physical_lines[-1] == "":
        physical_lines.pop()

    for idx, line in enumerate(physical_lines, 1):
        octets = len(line.encode("utf-8"))
        assert octets <= 75, f"Line {idx} exceeds 75 octets ({octets} bytes): {line!r}"

    unfolded = []
    for line in physical_lines:
        if line.startswith((" ", "\t")) and unfolded:
            unfolded[-1] += line[1:]
        else:
            unfolded.append(line)
    return unfolded


def validate_pair(slug: str) -> int:
    csv_path = os.path.join(SCHED, f"{slug}.csv")
    ics_path = os.path.join(SCHED, f"{slug}.ics")
    assert os.path.exists(csv_path), f"Missing {csv_path}"
    assert os.path.exists(ics_path), f"Missing {ics_path}"

    with open(csv_path, "r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        assert reader.fieldnames == REQUIRED_CSV_COLS, f"{slug}.csv header mismatch: {reader.fieldnames}"
        rows = list(reader)
    assert len(rows) >= 28, f"{slug}.csv should have at least 28 rows, got {len(rows)}"

    for i, row in enumerate(rows, 1):
        date.fromisoformat(row["sample_date"])
        assert row["shift_code"].strip(), f"{slug}.csv row {i}: empty shift_code"
        assert row["shift_name"].strip(), f"{slug}.csv row {i}: empty shift_name"
        assert row["spans_next_day"] in ("yes", "no"), f"{slug}.csv row {i}: invalid spans_next_day"
        float(row["hours"])

    with open(ics_path, "rb") as f:
        lines = unfold_ics(f.read())

    assert lines[0] == "BEGIN:VCALENDAR", f"{slug}.ics must start with BEGIN:VCALENDAR"
    assert lines[-1] == "END:VCALENDAR", f"{slug}.ics must end with END:VCALENDAR"
    assert "VERSION:2.0" in lines, f"{slug}.ics missing VERSION:2.0"
    assert any(l.startswith("PRODID:") for l in lines), f"{slug}.ics missing PRODID"

    events = []
    cur = None
    for line in lines:
        if line == "BEGIN:VEVENT":
            assert cur is None, f"{slug}.ics nested BEGIN:VEVENT"
            cur = []
        elif line == "END:VEVENT":
            assert cur is not None, f"{slug}.ics unmatched END:VEVENT"
            events.append(cur)
            cur = None
        elif cur is not None:
            cur.append(line)
    assert cur is None, f"{slug}.ics unclosed VEVENT"
    assert len(events) == len(rows), f"{slug}: ICS events ({len(events)}) != CSV rows ({len(rows)})"

    uids = set()
    for idx, ev in enumerate(events, 1):
        keys = {l.split(":", 1)[0].split(";", 1)[0] for l in ev if ":" in l}
        for req in ("UID", "DTSTAMP", "DTSTART", "DTEND", "SUMMARY"):
            assert req in keys, f"{slug}.ics event {idx} missing {req}"
        uid = next(l.split(":", 1)[1] for l in ev if l.startswith("UID:"))
        assert uid not in uids, f"{slug}.ics duplicate UID: {uid}"
        uids.add(uid)

    return len(rows)


def main():
    csv_files = sorted(glob.glob(os.path.join(SCHED, "*.csv")))
    if not csv_files:
        print("No CSV files found in schedules/", file=sys.stderr)
        sys.exit(1)

    total_events = 0
    for path in csv_files:
        slug = os.path.splitext(os.path.basename(path))[0]
        count = validate_pair(slug)
        total_events += count
        print(f"OK  {slug} ({count} days CSV + {count} RFC 5545 VEVENTs)")

    print(f"\nAll {len(csv_files)} template pairs validated successfully ({total_events} total events).")


if __name__ == "__main__":
    main()
