#!/usr/bin/env python3
"""Write the umbrella's one-line excuse to entry.txt."""

import os
from pathlib import Path

LINE = (
    "You left me dripping in the café stand, my crook handle hooked on "
    "the tall black umbrella beside me; by the time you came back, we'd "
    "eloped in a taxi and I was expecting a parasol."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
