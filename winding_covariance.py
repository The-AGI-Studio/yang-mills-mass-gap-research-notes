"""Cycle 18. Exact winding-loop covariance in a Z2 gauge cylinder."""

import argparse
from fractions import Fraction
from itertools import combinations, product
from math import prod


def link_moments(width, height, denominator, pairs, gauge_fixed):
    """Accumulate ordinary and flat-field moments with integer link weights."""
    horizontal_count = width * (height + 1)
    vertical_count = width * height
    free_links = vertical_count + 1 if gauge_fixed else horizontal_count + vertical_count
    partition = flat_partition = 0
    first = [0] * (height + 1)
    flat_first = [0] * (height + 1)
    mixed = [0] * len(pairs)
    flat_mixed = [0] * len(pairs)

    for signs in product((-1, 1), repeat=free_links):
        if gauge_fixed:
            horizontal = (1,) * (width - 1) + signs
            vertical = (1,) * vertical_count
        else:
            horizontal = signs[:horizontal_count]
            vertical = signs[horizontal_count:]

        plaquettes = tuple(
            horizontal[row + column] * horizontal[row + width + column]
            * vertical[row + column] * vertical[row + (column + 1) % width]
            for row in range(0, vertical_count, width)
            for column in range(width)
        )
        loops = tuple(
            prod(horizontal[row:row + width]) for row in range(0, horizontal_count, width)
        )
        weight = prod(denominator + sign for sign in plaquettes)
        partition += weight
        flat = all(sign == 1 for sign in plaquettes)
        if flat:
            flat_partition += weight
        for row, loop in enumerate(loops):
            first[row] += weight * loop
            if flat:
                flat_first[row] += weight * loop
        for index, (lower, upper) in enumerate(pairs):
            weighted_product = weight * loops[lower] * loops[upper]
            mixed[index] += weighted_product
            if flat:
                flat_mixed[index] += weighted_product

    assert first == flat_first == [0] * (height + 1)
    return (
        [Fraction(total, partition) for total in mixed],
        [Fraction(total, flat_partition) for total in flat_mixed],
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--expect-whole-strip-decay', action='store_true',
                        help='require the local bound for the whole-strip change as a false control')
    args = parser.parse_args()
    reward = Fraction(1, 16)
    sizes = ((3, 1), (3, 2), (3, 3), (4, 2), (4, 3), (5, 2), (6, 2))
    checks = 0
    for width, height in sizes:
        pairs = tuple(combinations(range(height + 1), 2))
        low, flat = link_moments(width, height, 4, pairs, gauge_fixed=True)
        high, _ = link_moments(width, height, 2, pairs, gauge_fixed=True)
        if (width, height) in sizes[:2]:
            assert (low, flat) == link_moments(width, height, 4, pairs, gauge_fixed=False)
            assert (high, flat) == link_moments(width, height, 2, pairs, gauge_fixed=False)

        for index, (lower, upper) in enumerate(pairs):
            area = width * (upper - lower)
            envelope = Fraction(1, 2) ** area
            assert low[index] == Fraction(1, 4) ** area
            assert high[index] == envelope and flat[index] == 1
            local_error = high[index] - low[index]
            strip_error = reward * (flat[index] - low[index])
            assert 0 <= local_error <= envelope
            assert strip_error >= Fraction(3, 64)
            if (width, height, lower, upper) == (3, 2, 0, 2):
                assert local_error == Fraction(63, 4096)
                assert strip_error == Fraction(4095, 65536) > envelope
                if args.expect_whole_strip_decay and strip_error > envelope:
                    raise AssertionError(f'area {area}: whole-strip error {strip_error} exceeds {envelope}')
                print(f'Area {area}: local error {local_error}, whole-strip error {strip_error}, envelope {envelope}.')
            checks += 1
    print(f'Exact link enumeration checked {checks} layer pairs across {len(sizes)} cylinders.')
    print('On two cylinders, unrestricted link enumeration matched the gauge-fixed results.')
    print('All individual winding-loop means vanished under both the ordinary and flat-field laws.')


if __name__ == '__main__':
    main()
