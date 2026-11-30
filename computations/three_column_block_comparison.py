"""Compare two and three-column block influences in four-layer Z2 gauge slabs."""

import argparse
from fractions import Fraction
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from slab_width_blocks import compare
from slab_width_obstruction import WITNESSES, quotients


WEIGHTS = (12, 8, 20, 16, 19, 19, 11, 14)
EQUAL_MAX = Fraction(5186285872192043263316897, 4476608903385231209832792)
WEIGHTED_MAX = Fraction(4377189989408115143, 4406637377349425466)
EQUAL_ROW = (
    Fraction(2265403, 6095272),
    Fraction(329039, 1334761),
    Fraction(597397, 1835178),
    Fraction(128821, 599659),
)
WEIGHTED_ROW = (
    Fraction(329039, 1334761),
    Fraction(597397, 1835178),
    Fraction(128821, 599659),
)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--require-equal-weight-contraction", action="store_true")
    args = parser.parse_args()
    equal_maxima = []
    for width, right_size, expected_pairs in ((5, 5, 1684), (6, 7, 3976)):
        _, two_column, two_pairs = compare(width, 2)
        witness, expected_lower, expected_two_pairs = WITNESSES[width]
        lower = min(quotients(two_column, witness))
        assert two_pairs == expected_two_pairs and lower == expected_lower > 1

        blocks, three_column, three_pairs = compare(width, 3)
        assert tuple(map(len, blocks)) == (6, right_size) * 4
        assert three_pairs == expected_pairs
        assert tuple(filter(None, three_column[2])) == EQUAL_ROW
        assert tuple(filter(None, three_column[0])) == WEIGHTED_ROW
        plain = quotients(three_column, (1,) * 8)
        weighted = quotients(three_column, WEIGHTS)
        equal_maxima.append(max(plain))
        assert equal_maxima[-1] == plain[2] == EQUAL_MAX > 1
        assert max(weighted) == weighted[0] == WEIGHTED_MAX < Fraction(199, 200)
        assert WEIGHTED_MAX > Fraction(91, 100)
        print(f"Width {width}: two-column lower bound {lower} ({float(lower):.9f}), "
              f"{two_pairs} parity pairs.")
        print(f"Width {width}: three-column equal-weight maximum {max(plain)} "
              f"({float(max(plain)):.9f}), weighted maximum {max(weighted)} "
              f"({float(max(weighted)):.9f}), {three_pairs} parity pairs.")

    if args.require_equal_weight_contraction and any(bound >= 1 for bound in equal_maxima):
        raise SystemExit("The equal-weight three-column row exceeds one at both widths.")


if __name__ == "__main__":
    main()
