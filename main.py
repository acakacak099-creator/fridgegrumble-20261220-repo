#!/usr/bin/env python3
"""What the Fridge Grumbles at 2 AM — make.fun bounty entry."""

import os
import stat
from pathlib import Path

ENTRY = (
    "It's 2 AM. Again. You open me, stare like I owe you answers, "
    "then close me — the pickles are betting you'll be back in ten minutes."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / "entry.txt"
    out_file.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(out_file, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
