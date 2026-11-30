"""Compare whole-section and single-plaquette decay at widths five to seven."""

import argparse
from fractions import Fraction
from itertools import combinations
from math import sqrt
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from direct_boundary_influence import layer_influences
from plaquette_influence import influence_row
from plaquette_width import transfer
from slab_future_weights import apply, positive_targets
from width_five_transfer_decay import cross_ratio_limit, EDGE_FACTOR, RATE
from width_three_blocks import multiply


GROUP_LENGTHS = {5: 18, 6: 23, 7: 27}


def largest_cross_ratio(matrix, pairs):
    """Find column-ratio extrema with integer comparisons before forming fractions."""
    best_numerator = best_denominator = 1
    witness = None
    for start, other in pairs:
        row, other_row = matrix[start], matrix[other]
        high = low = 0
        for column in range(1, len(row)):
            numerator, denominator = row[column], other_row[column]
            if numerator * other_row[high] > denominator * row[high]:
                high = column
            if numerator * other_row[low] < denominator * row[low]:
                low = column
        numerator = row[high] * other_row[low]
        denominator = row[low] * other_row[high]
        if numerator * best_denominator > denominator * best_numerator:
            best_numerator, best_denominator = numerator, denominator
            witness = (start, other, high, low)
    return Fraction(best_numerator, best_denominator), witness


def scaled_whole_bound(cross_ratio, depth):
    """Display the bound divided by RATE to the depth, without cancellation."""
    return float((cross_ratio - 1) / RATE ** depth) / (sqrt(float(cross_ratio)) + 1) ** 2


def local_influence(matrix, suffix, width):
    normalizers = apply(matrix, suffix)
    local = []
    for column in range(width):
        selected = apply(matrix, positive_targets(suffix, column))
        probabilities = tuple(Fraction(p, t) for p, t in zip(selected, normalizers))
        local.append(sum(influence_row(probabilities, width)))
    return max(local)


def width_certificate(width, group_length):
    step = transfer(width, 1, 2)
    assert all(value > 0 for row in step for value in row)
    states = range(len(step))
    edge_pairs = tuple(
        (state, state ^ (1 << column))
        for state in states
        for column in range(width)
        if not state & (1 << column)
    )
    assert len(edge_pairs) == width * len(states) // 2
    matrix = step
    for depth in range(1, group_length + 1):
        if depth == 6:
            later = tuple(map(sum, matrix))
        if depth < group_length:
            edge, _ = largest_cross_ratio(matrix, edge_pairs)
            assert edge < cross_ratio_limit(EDGE_FACTOR * RATE ** depth)
        if depth in (18, group_length - 1, group_length):
            ratio, witness = largest_cross_ratio(matrix, combinations(states, 2))
            assert witness == (0, states[-1], 0, states[-1])
            passes = ratio < cross_ratio_limit(RATE ** depth)
            assert passes == (depth == group_length)
            print(f"Width {width}, depth {depth}, whole-section bound over target: "
                  f"{scaled_whole_bound(ratio, depth):.9f}, {'passes' if passes else 'fails'}.")
        if depth == 18:
            free = local_influence(matrix, (1,) * len(states), width)
            weighted = local_influence(matrix, later, width)
            assert 0 < weighted < free < RATE ** depth
            print(f"Width {width}, depth 18, direct influence over target: "
                  f"{float(free / RATE ** depth):.9f} at length 18, "
                  f"{float(weighted / RATE ** depth):.9f} at length 24.")
        if depth < group_length:
            matrix = multiply(matrix, step)

    shallow = tuple(max(row) for row in layer_influences(width, 1, 2))
    assert all(0 < later < RATE * earlier for earlier, later in zip(shallow, shallow[1:]))
    ratios = [float(later / earlier) for earlier, later in zip(shallow, shallow[1:])]
    print(f"Width {width}, length 4: direct influence {float(shallow[0]):.12f} "
          f"to {float(shallow[-1]):.12f}, largest adjacent ratio {max(ratios):.9f}.")
    print(f"Width {width}: {len(edge_pairs) * (group_length - 1):,} residual row pairs "
          f"pass the one-flip factor {EDGE_FACTOR} check. "
          f"The summed prefactor is {width * EDGE_FACTOR}.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--require-eighteen-at-every-width", action="store_true")
    args = parser.parse_args()
    for width, group_length in GROUP_LENGTHS.items():
        width_certificate(width, group_length)
    if args.require_eighteen_at_every_width:
        raise SystemExit("The 18-layer whole-section bound misses the target at widths six and seven.")


if __name__ == "__main__":
    main()
