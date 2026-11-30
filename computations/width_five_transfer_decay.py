"""Certify a horizon-independent rate for the width-five transfer."""

import argparse
from fractions import Fraction
from itertools import combinations
from math import prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from direct_boundary_influence import layer_influences
from plaquette_width import section_weights, transfer
from width_three_blocks import multiply


WIDTH = 5
STATES = range(1 << WIDTH)
RATE = Fraction(3, 50)
BLOCK_LENGTH = 18
EDGE_FACTOR = Fraction(8, 5)


def check_side_sign_sum(matrix):
    """Recompute the transfer by summing the six shared side signs."""
    fields = section_weights(WIDTH + 1, 1, 2)
    arrivals = section_weights(WIDTH, 1, 2)
    for start in STATES:
        for end in STATES:
            total = 0
            for sides, field in enumerate(fields):
                difference = start ^ end ^ sides ^ (sides >> 1)
                total += field * prod(
                    3 if difference & (1 << site) else 5
                    for site in range(WIDTH)
                )
            assert total * arrivals[end] == (1 << (WIDTH + 1)) * matrix[start][end]


def largest_ratio(matrix, row_pairs):
    """Return the maximal row cross-ratio and one pair of columns giving it."""
    largest = Fraction(1)
    witness = None
    for start, other in row_pairs:
        ratios = tuple(Fraction(x, y) for x, y in zip(matrix[start], matrix[other]))
        high = max(STATES, key=ratios.__getitem__)
        low = min(STATES, key=ratios.__getitem__)
        ratio = ratios[high] / ratios[low]
        if ratio > largest:
            largest, witness = ratio, (start, other, high, low)
    return largest, witness


def cross_ratio_limit(distance):
    assert 0 < distance < 1
    return ((1 + distance) / (1 - distance)) ** 2


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--require-seventeen-layers", action="store_true")
    parser.add_argument("--require-unit-prefactor", action="store_true")
    args = parser.parse_args()

    step = transfer(WIDTH, 1, 2)
    assert all(entry > 0 for row in step for entry in row)
    check_side_sign_sum(step)
    edge_pairs = tuple(
        (start, start ^ (1 << site))
        for start in STATES
        for site in range(WIDTH)
        if not start & (1 << site)
    )
    matrix = step
    for length in range(1, BLOCK_LENGTH):
        bound = EDGE_FACTOR * RATE ** length
        ratio, _ = largest_ratio(matrix, edge_pairs)
        assert ratio < cross_ratio_limit(bound)
        if length < BLOCK_LENGTH - 1:
            matrix = multiply(matrix, step)
    print("The 1,024 transfer entries match independent side-sign sums.")
    print("All 1,360 single-flip row comparisons meet the remainder bounds.")

    short_ratio, short_witness = largest_ratio(matrix, combinations(STATES, 2))
    assert short_witness == (0, 31, 0, 31)
    assert short_ratio > cross_ratio_limit(Fraction(27, 25) * RATE ** 17)
    print("The 17-layer cross-ratio bound exceeds 1.08 times the target.")
    if args.require_seventeen_layers:
        raise SystemExit("The 17-layer cross-ratio bound exceeds (3/50)^17.")

    matrix = multiply(matrix, step)
    full_ratio, full_witness = largest_ratio(matrix, combinations(STATES, 2))
    assert full_witness == (0, 31, 0, 31)
    assert cross_ratio_limit(Fraction(999, 1000) * RATE ** 18) < full_ratio
    assert full_ratio < cross_ratio_limit(RATE ** 18)
    print("All 496 row pairs pass at 18 layers. The bound is between 0.999 and 1 times the target.")

    measured = max(layer_influences(WIDTH, 1, 2)[0])
    assert RATE < measured < EDGE_FACTOR * WIDTH * RATE
    print(f"The exact four-layer model starts at {float(measured):.12f}, above 3/50.")
    if args.require_unit_prefactor:
        raise SystemExit("The unit-prefactor bound fails at depth one in the four-layer slab.")


if __name__ == "__main__":
    main()
