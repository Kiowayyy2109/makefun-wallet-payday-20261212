#!/usr/bin/env python3
"""Your Wallet the Day After Payday: One Honest Line.

Writes one line (at most 200 characters) to /output/entry.txt: what the
wallet would honestly say the day after payday, in its own voice.
"""
import os

LINE = (
    "Salary landed at 9:00, rent left at 9:04, and by lunch you'd "
    "pre-spent the rest on $95 shoes arriving Thursday — just in time "
    "for us to be broke in them."
)

# Gate guards: one line, 1-200 characters, names the exact bill/purchase.
assert "\n" not in LINE, "entry must be one line"
assert 1 <= len(LINE) <= 200, f"entry is {len(LINE)} characters, gate is 1-200"
assert "rent" in LINE and "$95 shoes" in LINE, "name the exact bill and purchase"


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
