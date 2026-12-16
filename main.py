#!/usr/bin/env python3
"""One Spreadsheet Formula That Saves an Hour - make.fun entry."""
import os
from pathlib import Path

LINES = [
    "Formula (Google Sheets / Excel 365), totals by person with no pivot table:",
    '=SUMIFS($C:$C,$A:$A,$E2,$B:$B,"Paid")',
    "Example: A=Name, B=Status, C=Amount, E=Lookup",
    "Ana | Paid | 40",
    "Ben | Paid | 25",
    "Ana | Pending | 60",
    "Ana | Paid | 15",
    "E2=Ana returns 55 (40+15; the Pending 60 is ignored). Copy down beside each name in E.",
    "When to reach for it: monthly expense, sales or timesheet summaries you rebuild by hand.",
    "Error checklist: ranges must be the same height; amounts stored as text sum to 0 (reformat as numbers); trailing spaces in names/statuses break matches (use TRIM); blank criteria cells match blanks, so fill E first; whole-column ranges are fine here, but do not include the formula's own cell in C.",
]


def build_text():
    text = "\n".join(LINES)
    assert "SUMIFS" in text and "55" in text  # example total sanity
    return text


def main():
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_bytes((build_text() + "\n").encode("utf-8"))
    target.chmod(0o644)
    print(f"wrote {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
