"""Writes one line: the excuse an umbrella gives for vanishing in the rain."""

import os

LINE = (
    "I didn't vanish, I got elected: 47 umbrellas sat dripping in "
    "that lost-and-found bin, not one owner came back, so we formed a "
    "government and my first official act was leaving you in the rain."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
