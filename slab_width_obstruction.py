"""Exactly test two-column block certificates at widths five and six."""

import argparse
from fractions import Fraction

from slab_width_blocks import compare

EARLIER_EDGES_WITH_MIDDLE = (32, 34, 21, 50, 59, 41, 46, 61, 47, 24, 37, 31)
EQUAL = Fraction(3287268168815, 2190254368148)
INSERTED = Fraction(72700144291043, 64612503860366)
TARGET = Fraction(91, 100)
WITNESSES = {
    5: ((27, 27, 10, 39, 48, 24, 35, 50, 30, 16, 30, 23),
        Fraction(53632045, 53546328), 662),
    6: ((11, 11, 5, 15, 19, 11, 13, 20, 14, 6, 12, 10),
        Fraction(45498725075, 44835574784), 956),
}


def quotients(matrix, weights):
    """Return each coordinate of C v divided by its weight v_i."""
    assert len(matrix) == len(weights) and min(weights) > 0
    return tuple(sum(entry * value for entry, value in zip(row, weights)) / own
                 for row, own in zip(matrix, weights))


def check_width(width, witness, expected, expected_pairs):
    blocks, matrix, pairs = compare(width, 2)
    assert len(blocks) == 12 and max(map(len, blocks)) <= 5
    assert pairs == expected_pairs
    equal = quotients(matrix, (1,) * 12)
    assert max(equal) == equal[4] == equal[7] == EQUAL
    inserted = max(quotients(matrix, EARLIER_EDGES_WITH_MIDDLE))
    assert inserted == INSERTED
    expansion = min(quotients(matrix, witness))
    assert expansion == expected > 1
    print(f'Width {width}: {pairs} parity pairs, equal-weight maximum {max(equal)}, '
          f'inserted-weight maximum {inserted}.')
    print(f'Width {width}: every positive weighting has maximum at least '
          f'{expansion} ({float(expansion):.9f}).')
    return expansion


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--require-091', action='store_true')
    args = parser.parse_args()
    lower_bounds = [check_width(width, *evidence) for width, evidence in WITNESSES.items()]
    if args.require_091:
        assert max(lower_bounds) <= TARGET, 'no positive weighting reaches 91/100'


if __name__ == '__main__':
    main()
