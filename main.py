#!/usr/bin/env python3
"""Friday 5 PM Hotfix: the sharpest one-line commit message.

A program that writes one git commit subject for a Friday 5 PM production
hotfix. The line is a genuine revert subject: it names the broken thing
(the Friday 5 PM deploy that broke checkout) and the fix (revert it),
in the imperative mood commit subjects use, with the hour in it -- the
whole Friday-evening dread is in "Friday 5 PM deploy", and nothing else
is needed. No ticket noise, no explaining, no exclamation mark.
"""

import os
from pathlib import Path

LINE = "Revert Friday 5 PM deploy that broke checkout"

def main() -> None:
    out_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
