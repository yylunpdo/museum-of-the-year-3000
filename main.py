#!/usr/bin/env python3
"""Museum of the Year 3000 - one-line museum label.

Writes a single museum label (at most 200 characters, English) for an
ordinary object from today, as a museum in the year 3000 would display it,
to /output/entry.txt. Pure standard library, fully deterministic.
"""

import os

LABEL = (
    "Plastic fork (c. 2024). Used once for lunch, then buried for a "
    "thousand years. It outlived its owners."
)


def main() -> None:
    assert 1 <= len(LABEL) <= 200, f"label length {len(LABEL)} out of range"
    assert "\n" not in LABEL, "label must be a single line"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LABEL + "\n")


if __name__ == "__main__":
    main()
