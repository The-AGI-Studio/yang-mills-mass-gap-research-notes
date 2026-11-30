"""Cycle 22. Exact local plaquette covariances under torus tuning."""

import argparse
from fractions import Fraction
from itertools import combinations, product
from math import prod


def covariance(cells, mean):
    return mean ** (cells - 2) * (1 - mean**2)**2 / (1 + mean**cells)**2


def enumerate_observables(cells, mean, sites):
    """Sum the conditioned law for four specified plaquettes."""
    pairs = tuple(combinations(range(4), 2))
    numerator, denominator = mean.numerator, mean.denominator
    partition = contrast_product = 0
    singles = [0] * 4
    mixed = [0] * len(pairs)
    for prefix in product((-1, 1), repeat=cells - 1):
        plaquettes = prefix + (prod(prefix),)
        weight = prod(denominator + numerator * sign for sign in plaquettes)
        picks = tuple(plaquettes[index] for index in sites)
        partition += weight
        for index, sign in enumerate(picks):
            singles[index] += weight * sign
        for index, (left, right) in enumerate(pairs):
            mixed[index] += weight * picks[left] * picks[right]
        contrast_product += weight * (picks[0] - picks[1]) * (picks[2] - picks[3])

    single_mean = (mean + mean ** (cells - 1)) / (1 + mean**cells)
    assert all(Fraction(value, partition) == single_mean for value in singles)
    pair_mean = (mean**2 + mean ** (cells - 2)) / (1 + mean**cells)
    expected = covariance(cells, mean)
    assert all(Fraction(value, partition) == pair_mean for value in mixed)
    assert pair_mean - single_mean**2 == expected
    assert pair_mean < 1  # Each plaquette difference has positive variance.
    assert contrast_product == 0  # Each difference also has mean zero.
    return len(pairs)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--expect-tuned-exponential', action='store_true',
                        help='require the smaller fixed-strength bound for the tuned error')
    args = parser.parse_args()
    low, fixed = Fraction(1, 4), Fraction(1, 2)
    sizes = ((3, 3), (3, 4), (3, 5), (4, 3), (4, 4), (5, 3))
    checks = 0
    for width, length in sizes:
        cells = width * length
        opposite = width * (length // 2)
        for mean in (low, fixed, 1 - Fraction(1, cells)):
            checks += enumerate_observables(cells, mean, (0, 1, opposite, opposite + 1))

    for distance in (2, 3, 4, 6, 8, 16):
        cells = 6 * distance
        before = covariance(cells, low)
        fixed_error = abs(covariance(cells, fixed) - before)
        tuned_error = covariance(cells, 1 - Fraction(1, cells)) - before
        envelope = Fraction(1, 2 ** (cells - 2))
        assert fixed_error <= envelope
        assert Fraction(1, 32 * cells**2) <= tuned_error <= Fraction(4, cells**2)
        if distance == 2:
            assert fixed_error == Fraction(2590113519771853824, 4724673170578717286401)
            assert tuned_error == Fraction(25411429194036506294493845353660416,
                                          4347072212946334063558767161458528609)
            assert fixed_error <= envelope < tuned_error
            if args.expect_tuned_exponential:
                raise AssertionError('12 plaquettes: tuned error exceeds 1/1024')
            print(f'12 plaquettes: fixed error {fixed_error}, tuned error {tuned_error}.')
            print(f'Fixed bound {envelope}: fixed error passes, tuned error fails.')
    print(f'Exact enumeration checked {checks} plaquette-pair covariances across six tori and three strengths.')
    print('The two nonconstant plaquette differences had zero covariance in all 18 cases.')
    print('Six tuned distances fitted the two inverse-square bounds.')


if __name__ == '__main__':
    main()
