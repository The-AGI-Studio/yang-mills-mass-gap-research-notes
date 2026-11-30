"""Cycle 20. Exact winding-loop covariance on a Z2 lattice torus."""

import argparse
from fractions import Fraction
from itertools import combinations, product
from math import prod


def covariance(mean, short_area, long_area):
    short, long = mean**short_area, mean**long_area
    return (short + long) / (1 + short * long)


def conditioned_moments(width, length, mean, pairs):
    """Enumerate plaquettes subject to the torus product constraint."""
    cells = width * length
    numerator, denominator = mean.numerator, mean.denominator
    partition = 0
    totals = [0] * len(pairs)
    for prefix in product((-1, 1), repeat=cells - 1):
        plaquettes = prefix + (prod(prefix),)
        weight = prod(denominator + numerator * sign for sign in plaquettes)
        partition += weight
        for index, (lower, upper) in enumerate(pairs):
            totals[index] += weight * prod(plaquettes[width * lower:width * upper])
    return [Fraction(total, partition) for total in totals]


def link_moments(width, length, mean, pairs):
    """Independently sum all horizontal and vertical link configurations."""
    cells = width * length
    numerator, denominator = mean.numerator, mean.denominator
    plaquette_edges = tuple(
        (row * width + column, ((row + 1) % length) * width + column,
         cells + row * width + column, cells + row * width + (column + 1) % width)
        for row in range(length) for column in range(width)
    )
    partition = 0
    means = [0] * length
    totals = [0] * len(pairs)
    for links in product((-1, 1), repeat=2 * cells):
        weight = prod(denominator + numerator * links[a] * links[b] * links[c] * links[d]
                      for a, b, c, d in plaquette_edges)
        partition += weight
        loops = [prod(links[row * width:(row + 1) * width]) for row in range(length)]
        for row, loop in enumerate(loops):
            means[row] += weight * loop
        for index, (lower, upper) in enumerate(pairs):
            totals[index] += weight * loops[lower] * loops[upper]
    assert means == [0] * length
    return [Fraction(total, partition) for total in totals]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--expect-tuned-decay', action='store_true',
                        help='require the fixed-coupling bound after tuning toward one')
    args = parser.parse_args()
    low, high = Fraction(1, 4), Fraction(1, 2)
    sizes = ((3, 3), (3, 4), (3, 5), (4, 3), (4, 4), (5, 3))
    checks = 0
    for width, length in sizes:
        pairs = tuple(combinations(range(length), 2))
        before = conditioned_moments(width, length, low, pairs)
        after = conditioned_moments(width, length, high, pairs)
        if (width, length) == (3, 3):
            assert before == link_moments(width, length, low, pairs)
            assert after == link_moments(width, length, high, pairs)
        for index, (lower, upper) in enumerate(pairs):
            distance = min(upper - lower, length - (upper - lower))
            short, long = width * distance, width * (length - distance)
            assert before[index] == covariance(low, short, long)
            assert after[index] == covariance(high, short, long)
            assert 0 <= after[index] - high**short <= high**long
            assert 0 <= after[index] - before[index] <= 2 * high**short
            checks += 1

    for distance in (2, 3, 4, 6, 8, 16):
        area = 3 * distance
        tuned = 1 - Fraction(1, 2 * area)
        baseline = covariance(low, area, area)
        tuned_error = covariance(tuned, area, area) - baseline
        assert tuned**area >= Fraction(1, 2)
        assert tuned_error >= Fraction(15, 32)
        if distance == 2:
            fixed_error = covariance(high, area, area) - baseline
            assert baseline == Fraction(8192, 16777217)
            assert Fraction(1, 64) < fixed_error == Fraction(2113921152, 68736258049) <= Fraction(1, 32)
            assert tuned_error == Fraction(1828858412180832256, 2084963360096846897) > Fraction(1, 32)
            if args.expect_tuned_decay:
                raise AssertionError(f'area {area}: tuned error {tuned_error} exceeds 1/32')
            print(f'Area {area}: fixed error {fixed_error}, tuned error {tuned_error}, torus envelope 1/32.')
    print(f'Conditioned enumeration checked {checks} layer pairs across {len(sizes)} tori.')
    print('Unrestricted links on the 3-by-3 torus matched the conditioned law at both couplings.')
    print('The tuned error stayed above 15/32 at all six checked separations.')


if __name__ == '__main__':
    main()
