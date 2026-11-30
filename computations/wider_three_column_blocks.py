"""Test width-seven and width-eight three-column influence matrices exactly."""

import argparse
from fractions import Fraction
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from slab_width_blocks import compare
from slab_width_obstruction import quotients


WITNESS = (11, 11, 4, 16, 19, 9, 15, 20, 11, 7, 13, 8)
EQUAL_MAX = Fraction(67592996546350395335877061, 42851714699503670155486830)
CASES = (
    (7, 3, 4414, Fraction(715, 697), Fraction(25970393293, 21128916998)),
    (8, 5, 4708, Fraction(11400216095161815097289, 10977511654642936496940),
     Fraction(86017613, 69626704)),
)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--require-contraction", action="store_true")
    args = parser.parse_args()
    _, narrow, narrow_pairs = compare(6, 3)
    narrow_weights = (12, 8, 20, 16, 19, 19, 11, 14)
    narrow_upper = max(quotients(narrow, narrow_weights))
    assert narrow_pairs == 3976
    assert narrow_upper == Fraction(4377189989408115143, 4406637377349425466) < 1
    print(f"Width 6 control: weighted upper bound {narrow_upper} ({float(narrow_upper):.9f}).")

    for width, right_size, expected_pairs, expected_min, expected_max in CASES:
        blocks, matrix, pairs = compare(width, 3)
        assert tuple(map(len, blocks)) == (6, 6, right_size) * 4
        assert pairs == expected_pairs and max(map(sum, matrix)) == EQUAL_MAX
        lower, upper = min(quotients(matrix, WITNESS)), max(quotients(matrix, WITNESS))
        assert lower == expected_min > 1 and upper == expected_max
        print(f"Width {width}: {pairs} parity pairs. Equal-weight maximum {EQUAL_MAX}.")
        print(f"Every positive weighting has a largest row of at least {lower} "
              f"({float(lower):.9f}). Expansion witness maximum {upper}.")
    if args.require_contraction and lower > 1:
        raise SystemExit("Width seven and width eight rule out strict contraction for every weighting.")


if __name__ == "__main__":
    main()
