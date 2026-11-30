"""Cycle 39. Check evidence-row coverage and targets in the research map."""

import argparse
from pathlib import Path
import re


ROW = re.compile(r"\| \[Cycle (\d+)\]\((cycle-\d+\.md)\) \| ([^|]+) \| ([^|]+) \|")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    root = Path(__file__).resolve().parent
    parser.add_argument("map", nargs="?", type=Path, default=root / "cycle-39.md")
    args = parser.parse_args()
    lines = args.map.read_text(encoding="utf-8").splitlines()
    entries = [ROW.fullmatch(line) for line in lines if line.startswith("| [Cycle ")]
    if any(entry is None for entry in entries):
        parser.exit(1, "An evidence row is missing a statement, barrier or note link.\n")
    numbers = [int(entry[1]) for entry in entries]
    expected = list(range(1, 39))
    if numbers != expected:
        missing = ", ".join(str(number) for number in expected if number not in numbers) or "none"
        parser.exit(1, f"Evidence rows must cover cycles 1 through 38 in order. Missing cycles: {missing}.\n")
    for number, entry in zip(numbers, entries):
        target = f"cycle-{number:02}.md"
        if entry[2] != target or not (root / target).is_file():
            parser.exit(1, f"Evidence link for cycle {number} does not resolve to its note.\n")
        if not all(entry[column].strip() for column in (3, 4)):
            parser.exit(1, f"Evidence row for cycle {number} has an empty field.\n")
    print("38 ordered evidence rows. Their links resolve, and each has a statement and a barrier.")


if __name__ == "__main__":
    main()
