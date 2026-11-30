"""Compare fixed-start and common two-column influences at the first failing width."""

import argparse
from fractions import Fraction
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from slab_width_blocks import WEIGHTS, compare
from slab_width_obstruction import WITNESSES, quotients


FIXED_WEIGHTS = (10, 9, 3, 15, 17, 8, 13, 19, 11, 6, 11, 8)
FIXED_LOWER = Fraction(24595916, 24542067)
SMALLER_UPPERS = (
    Fraction(2165, 4807),
    Fraction(18527027, 31613834),
    Fraction(3437929916611, 3843631547392),
    Fraction(1696099365632545, 1879902252186616),
)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--require-fixed-start-contraction", action="store_true")
    args = parser.parse_args()
    for width, expected in enumerate(SMALLER_UPPERS, start=1):
        blocks, matrix, _ = compare(width, 2)
        weights = (1,) * len(blocks) if width <= 2 else WEIGHTS
        assert max(quotients(matrix, weights)) == expected < 1
        print(f"Width {width} common upper bound: {expected} ({float(expected):.9f}).")

    _, common, pairs = compare(5, 2)
    witness, expected_lower, expected_pairs = WITNESSES[5]
    assert pairs == expected_pairs == 662
    assert min(quotients(common, witness)) == expected_lower > 1
    print(f"Width 5 common lower bound: {expected_lower} ({float(expected_lower):.9f}).")

    matrices = []
    for section in range(1 << 5):
        _, fixed, pairs = compare(5, 2, starting_section=section)
        assert pairs == 590
        ratios = quotients(fixed, FIXED_WEIGHTS)
        assert min(ratios) == ratios[8] == FIXED_LOWER > 1
        matrices.append(fixed)

    count = len(FIXED_WEIGHTS)
    recombined = tuple(tuple(max(matrix[i][j] for matrix in matrices) for j in range(count))
                       for i in range(count))
    assert recombined == common
    assert matrices[0][0][1] == Fraction(5763, 23552)
    assert matrices[-1][0][1] == common[0][1] == Fraction(8507, 34528)
    print("32 fixed sections, 590 parity pairs per section, 384 coordinate inequalities.")
    print(f"All fixed sections have weighted lower bound {FIXED_LOWER} "
          f"({float(FIXED_LOWER):.9f}).")
    print(f"First-row second-column entry: {matrices[0][0][1]} with all plus signs; "
          f"{matrices[-1][0][1]} with all minus signs. All 144 common entries recombine exactly.")
    if args.require_fixed_start_contraction and FIXED_LOWER > 1:
        raise SystemExit("Fixing the starting section fails to restore strict contraction.")


if __name__ == "__main__":
    main()
