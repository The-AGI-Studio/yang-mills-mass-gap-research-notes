"""Cycle 38. Exact influence checks with and without future slab weights."""

import argparse
from fractions import Fraction
from itertools import product
from math import prod

from plaquette_influence import influence_row
from plaquette_width import section_weights, transfer


def apply(matrix, vector):
    return tuple(sum(entry * weight for entry, weight in zip(row, vector)) for row in matrix)


def positive_targets(vector, target):
    mask = 1 << target
    return tuple(weight if not state & mask else 0 for state, weight in enumerate(vector))


def marginals(matrix, suffix, target):
    return tuple(Fraction(weight, normalizer)
                 for weight, normalizer in zip(apply(matrix, positive_targets(suffix, target)),
                                               apply(matrix, suffix)))


def side_weights(width, p, q, start, suffix):
    terminal_weights = section_weights(width, p, q)
    side_fields = section_weights(width + 1, p, q)
    same, different = q*q + p*p, q*q - p*p
    total = []
    central_plus = []
    for y, field in enumerate(side_fields):
        signs = start ^ y ^ (y >> 1)
        contributions = tuple(
            field * future * terminal_weights[t] *
            prod(different if (signs ^ t) & (1 << site) else same for site in range(width))
            for t, future in enumerate(suffix)
        )
        total.append(sum(contributions))
        central_plus.append(sum(positive_targets(contributions, width // 2)))
    return tuple(total), tuple(central_plus)


def side_conditionals(weights, site):
    mask = 1 << site
    return tuple(Fraction(weights[y & ~mask], weights[y & ~mask] + weights[y | mask])
                 for y in range(len(weights)))


def side_chain_check(matrix, bare, future):
    records = []
    for suffix in (bare, future):
        maximum_row = Fraction(0)
        central = marginals(matrix, suffix, 1)
        for start, probability in enumerate(central):
            weights, central_plus = side_weights(3, 1, 2, start, suffix)
            assert Fraction(sum(central_plus), sum(weights)) == probability
            for site in range(4):
                cond = side_conditionals(weights, site)
                maximum_row = max(maximum_row, sum(influence_row(cond, 4)))
            if start == 0:
                left_conditionals = side_conditionals(weights, 0)
                distant_effect = left_conditionals[0] - left_conditionals[8]
                observable_effect = Fraction(central_plus[0], weights[0]) - Fraction(central_plus[1], weights[1])
        flipped_weights, _ = side_weights(3, 1, 2, 4, suffix)
        perturbation_effect = left_conditionals[0] - side_conditionals(flipped_weights, 0)[0]
        records.append((maximum_row, distant_effect, observable_effect, perturbation_effect))
    return records


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--require-unweighted-equivalence', action='store_true')
    args = parser.parse_args()
    strengths = ((1, 4), (1, 2), (3, 4), (31, 32))
    widths = (1, 3, 5, 7)
    horizons = (0, 1, 2, 4, 8)
    records = {}
    for (p, q), width in product(strengths, widths):
        matrix = transfer(width, p, q)
        suffix = (1,) * len(matrix)
        for horizon in range(max(horizons) + 1):
            if horizon in horizons:
                records[p, q, width, horizon] = tuple(
                    sum(influence_row(marginals(matrix, suffix, target), width))
                    for target in range(width)
                )
            if horizon < max(horizons):
                suffix = apply(matrix, suffix)

    weak_weighted = max(
        value
        for (p, q, width, h), row in records.items()
        if (p, q) in strengths[:2] and h > 0
        for value in row
    )
    assert weak_weighted == records[1, 2, 7, 1][3] < Fraction(20, 63)
    assert records[1, 2, 3, 0][1] == Fraction(2557071, 38657263)
    assert records[1, 2, 3, 1][1] == Fraction(4796462096393, 74268180949893)
    print(f'{len(records)} exact settings, {sum(map(len, records.values()))} target rows.')
    print(f'Largest weighted weak row: {float(weak_weighted):.12f}, below 20/63.')
    print('At strength 31/32 and width five, central row with no future and one future layer: '
          f'{float(records[31, 32, 5, 0][2]):.12f}, {float(records[31, 32, 5, 1][2]):.12f}.')

    matrix = transfer(3, 1, 2)
    bare = (1,) * len(matrix)
    future = apply(matrix, bare)
    records_sides = side_chain_check(matrix, bare, future)
    assert records_sides == [
        (Fraction(4, 19), Fraction(0), Fraction(0), Fraction(0)),
        (Fraction(79807911535409419, 359241485185289755),
         Fraction(972, 250060085), Fraction(9555, 31308884), Fraction(972, 250060085)),
    ]
    print('For the width-three side chain, max conditional row sums: '
          f'{float(records_sides[0][0]):.12f}, {float(records_sides[1][0]):.12f}.')
    print(f'Distant side-face effect: {records_sides[1][1]}; '
          f'extra observable-coordinate effect: {records_sides[1][2]}. '
          'Both effects are zero without future weights.')

    print(f'Distant influence from a starting flip: {records_sides[1][3]}, zero without future weights.')

    positive = positive_targets(bare, 1)
    actual = Fraction(apply(matrix, apply(matrix, positive))[0], apply(matrix, future)[0])
    next_probability = marginals(matrix, bare, 1)
    first_weights = tuple(a * g for a, g in zip(matrix[0], future))
    first_total = sum(first_weights)
    correctly_weighted = sum(Fraction(weight, first_total) * prob
                             for weight, prob in zip(first_weights, next_probability))
    first_unweighted_total = sum(matrix[0])
    removed = sum(Fraction(a, first_unweighted_total) * prob for a, prob in zip(matrix[0], next_probability))
    assert actual == correctly_weighted == Fraction(3835, 5019)
    assert removed == Fraction(2136030223275983713, 2797963474072251993)
    print(f'Two-layer terminal probability, actual: {actual} ({float(actual):.12f}); '
          f'without future weights: {removed} ({float(removed):.12f}).')
    if args.require_unweighted_equivalence:
        assert actual == removed, 'removing the future weights changes the two-layer marginal'
    assert actual > removed


if __name__ == '__main__':
    main()
