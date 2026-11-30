"""Cycle 36. Exact one-layer influences in the thin Z2 gauge slab."""

import argparse
from fractions import Fraction
from itertools import product

from plaquette_width import transfer


def plus_probability_from_sides(width, p, q, start, target):
    def weight(pin_plus):
        side_plus, side_minus = q + p, q - p
        for site in range(width):
            if pin_plus and site == target:
                agree = (q + p) * (q**2 + p**2)
                disagree = (q + p) * (q**2 - p**2)
            else:
                agree = 2 * (q**3 + p**3)
                disagree = 2 * (q**3 - p**3)
            if start & (1 << site):
                agree, disagree = disagree, agree
            side_plus, side_minus = (
                (q + p) * (agree * side_plus + disagree * side_minus),
                (q - p) * (disagree * side_plus + agree * side_minus),
            )
        return side_plus + side_minus

    return Fraction(weight(True), weight(False))


def influence_row(probabilities, width):
    return tuple(
        max(abs(probabilities[s] - probabilities[s ^ mask])
            for s in range(2**width) if not s & mask)
        for mask in (1 << site for site in range(width))
    )


def measure(width, p, q, *, independent=False):
    matrix = transfer(width, p, q, independent=independent)
    results = []
    for target in range(width):
        mask = 1 << target
        probabilities = tuple(
            Fraction(sum(weight for t, weight in enumerate(row) if not t & mask), sum(row))
            for row in matrix
        )
        if not independent:
            assert all(probability == plus_probability_from_sides(width, p, q, start, target)
                       for start, probability in enumerate(probabilities))
        results.append(influence_row(probabilities, width))
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--require-strong-contraction', action='store_true')
    args = parser.parse_args()

    strengths = ((1, 4), (1, 2), (3, 4), (7, 8), (15, 16), (31, 32))
    widths = (1, 3, 5, 7, 9)
    rows = {}
    matched_probabilities = 0
    for (p, q), width in product(strengths, widths):
        rows[p, q, width] = measure(width, p, q)
        matched_probabilities += width * 2**width

    analytic_bound = Fraction(20, 63)
    weak_maximum = max(sum(row) for p, q in strengths[:2] for width in widths
                       for row in rows[p, q, width])
    assert weak_maximum < analytic_bound
    weak = rows[1, 2, 3][1]
    assert weak == (Fraction(792, 154013), Fraction(3267, 58483), Fraction(792, 154013))
    assert sum(weak) == Fraction(2557071, 38657263)
    print(f'{len(rows)} slab configurations, {matched_probabilities} exact marginal cross-checks.')
    print(f'Weak width-three central sum: {sum(weak)} ({float(sum(weak)):.12f}).')
    print(f'Largest weak row tested: {float(weak_maximum):.12f}; analytic bound {analytic_bound}.')

    strong = rows[31, 32, 5][2]
    lower = tuple(Fraction(value, 100) for value in (11, 28, 32, 28, 11))
    assert all(value > minimum for value, minimum in zip(strong, lower))
    assert sum(strong) > sum(lower) == Fraction(11, 10)
    print('Strong width-five central influences: '
          + ', '.join(f'{float(value):.9f}' for value in strong) + '.')
    print(f'Strong width-five central sum: {float(sum(strong)):.12f} (> 11/10).')
    if args.require_strong_contraction:
        assert sum(strong) < 1, 'the coupled width-five influence sum exceeds one'

    baseline = measure(1, 31, 32, independent=True)[0][0]
    assert 0 < baseline < 1
    for width in widths:
        for target, row in enumerate(measure(width, 31, 32, independent=True)):
            assert row == tuple(baseline if source == target else 0 for source in range(width))
    print(f'Independent strips at 31/32: diagonal {baseline} ({float(baseline):.12f}), '
          'all off-diagonal entries zero.')


if __name__ == '__main__':
    main()
