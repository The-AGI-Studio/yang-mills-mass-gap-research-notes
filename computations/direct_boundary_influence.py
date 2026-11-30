"""Exact boundary influence for the free-end, four-layer gauge slabs."""

import argparse
from fractions import Fraction
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from plaquette_influence import influence_row
from plaquette_width import transfer
from slab_future_weights import apply, positive_targets


LAYERS = 4


def layer_influences(width, numerator, denominator):
    """Return one row of summed influences per measured layer."""
    matrix = transfer(width, numerator, denominator)
    suffix = [(1,) * len(matrix)]
    for _ in range(LAYERS):
        suffix.append(apply(matrix, suffix[-1]))

    rows = []
    for depth in range(1, LAYERS + 1):
        row = []
        for target in range(width):
            weights = positive_targets(suffix[LAYERS - depth], target)
            for _ in range(depth):
                weights = apply(matrix, weights)
            probabilities = tuple(Fraction(weight, total)
                                  for weight, total in zip(weights, suffix[LAYERS]))
            row.append(sum(influence_row(probabilities, width), Fraction(0)))
        rows.append(tuple(row))
    return tuple(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--require-terminal-floor", action="store_true")
    args = parser.parse_args()

    by_width = []
    for width in range(1, 6):
        rows = layer_influences(width, 1, 2)
        assert all(row == row[::-1] and max(row) == row[width // 2] for row in rows)
        maxima = tuple(max(row) for row in rows)
        assert all(0 < later < Fraction(3, 50) * earlier
                   for earlier, later in zip(maxima, maxima[1:]))
        by_width.append(maxima)
        print(f"Width {width}, layer maxima: " + ", ".join(f"{float(x):.12f}" for x in maxima))
        print("Exact: " + ", ".join(map(str, maxima)))
        assert all(value == 0 for row in layer_influences(width, 0, 1) for value in row)

    assert by_width[0] == tuple(Fraction(n, 6296418373)
                                for n in (285708828, 12965328, 589248, 27648))
    assert all(all(x < y for x, y in zip(a, b)) for a, b in zip(by_width, by_width[1:]))
    print("All 60 measured target effects vanish at zero weight parameter.")
    terminal = by_width[-1][-1]
    assert 0 < terminal < Fraction(1, 1000)
    if args.require_terminal_floor and terminal < Fraction(1, 1000):
        raise SystemExit("The width-five terminal influence is below the required 1/1000 floor.")


if __name__ == "__main__":
    main()
