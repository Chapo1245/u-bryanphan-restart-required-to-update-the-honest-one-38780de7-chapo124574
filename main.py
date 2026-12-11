#!/usr/bin/env python3
"""make.fun entry: Restart Required to Update — The Honest One-Line Popup.

Writes a single brutally honest 'Restart Required to Install Updates' popup
line to /output/entry.txt. Deterministic, stdlib only, no network, no input.
"""

import os

LINE = (
    "Restart Required: your 40 unsaved tabs, the render stuck at 97%, "
    "and that essay you swore you'd save are about to die for a printer "
    "update. You have 10 seconds to grieve."
)


def main() -> None:
    # Gate guard: the entry must be 1-199 characters of non-whitespace text.
    assert 1 <= len(LINE) <= 199 and LINE.strip(), "entry violates the gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
