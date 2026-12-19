"""Write the umbrella's excuse to entry.txt where the judge reads it."""

import os

LINE = (
    "I missed the rain because my auto-open button fired in your tote "
    "at 8:04, speared your sandwich, and I fled before you could "
    "press charges."
)


def write_line(path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


def main():
    if not 1 <= len(LINE) <= 280 or "\n" in LINE:
        raise SystemExit("the line must be one line of at most 280 characters")

    targets = []
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        targets.append(os.path.join(output_dir, "entry.txt"))
    targets.append("/output/entry.txt")
    targets.append(os.path.join("output", "entry.txt"))
    targets = list(dict.fromkeys(os.path.abspath(t) for t in targets))

    written = 0
    for target in targets:
        try:
            write_line(target)
            written += 1
        except OSError:
            continue
    if written == 0:
        raise SystemExit("could not write entry.txt anywhere")


if __name__ == "__main__":
    main()
