"""Check a single-layer spatial bound and the smallest future-layer obstruction."""

import argparse
from fractions import Fraction
from functools import reduce
from itertools import product
from math import gcd
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from plaquette_influence import influence_row, plus_probability_from_sides
from plaquette_width import transfer
from slab_future_weights import apply, side_weights


def free_end_checks():
    pairs = 0
    for width in range(1, 6):
        for target in range(width):
            probabilities = tuple(
                plus_probability_from_sides(width, 1, 2, start, target)
                for start in range(1 << width)
            )
            row = influence_row(probabilities, width)
            for source, value in enumerate(row):
                assert 0 < value <= Fraction(4, 21) * Fraction(1, 8) ** abs(source - target)
                pairs += 1
            assert sum(row) <= Fraction(12, 49)
            if (width, target) == (2, 0):
                assert row == (Fraction(396, 7735), Fraction(96, 20485))
    assert pairs == 55
    print("55 source-target checks pass the absolute one-layer sideways estimate.")


def later_layer_control():
    bare = (1,) * 4
    future = apply(transfer(2, 1, 2), bare)
    reduced = tuple(value // reduce(gcd, future) for value in future)
    assert reduced == (273, 255, 255, 241)
    assert reduced[0] * reduced[3] - reduced[1] * reduced[2] == 768

    probabilities = []
    for suffix, expected in (
        (bare, (729, 189, 189, 49)),
        (future, (48681, 12465, 12465, 3193)),
    ):
        weights, _ = side_weights(2, 1, 2, 0, suffix)
        # The middle sign is positive. Vary the right sign, then the left.
        selected = tuple(weights[left | (right << 2)] for right, left in product(range(2), repeat=2))
        divisor = reduce(gcd, selected)
        assert tuple(value // divisor for value in selected) == expected
        p_plus = Fraction(selected[0], selected[0] + selected[1])
        p_minus = Fraction(selected[2], selected[2] + selected[3])
        probabilities.append((p_plus, p_minus))
        print(f"Side weights {expected}, left-positive probabilities {p_plus}, {p_minus}.")

    assert probabilities[0] == (Fraction(27, 34),) * 2
    assert probabilities[1] == (Fraction(5409, 6794), Fraction(12465, 15658))
    difference = probabilities[1][0] - probabilities[1][1]
    assert difference == Fraction(1728, 26595113) > 0
    print(f"The width-two distant side change is {difference} with one later layer.")
    return difference


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--require-nearest-neighbor-with-future", action="store_true")
    args = parser.parse_args()
    free_end_checks()
    difference = later_layer_control()
    if args.require_nearest_neighbor_with_future and difference:
        raise SystemExit("A later layer gives a nonzero distant conditional dependence at width two.")


if __name__ == "__main__":
    main()
