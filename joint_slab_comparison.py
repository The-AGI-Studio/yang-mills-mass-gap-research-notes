"""Cycle 40. Exact local comparison for the joint multilayer gauge slab."""

import argparse
from fractions import Fraction
from itertools import product
from math import prod

from plaquette_width import transfer
from slab_future_weights import apply, positive_targets


# Width, layers, power used to find an integer test vector, rounding grid.
CASES = (
    (1, 1, 0, 10),
    (1, 2, 1, 10),
    (2, 1, 0, 10),
    (1, 3, 2, 10),
    (3, 1, 0, 10),
    (1, 4, 2, 10),
    (2, 2, 2, 10),
    (4, 1, 0, 10),
    (1, 5, 2, 10),
    (5, 1, 0, 10),
    (1, 6, 2, 10),
    (2, 3, 4, 100),
    (3, 2, 2, 10),
    (6, 1, 0, 10),
    (1, 7, 2, 10),
    (7, 1, 0, 10),
    (1, 8, 2, 10),
    (2, 4, 4, 100),
    (4, 2, 4, 100),
    (8, 1, 0, 10),
)
SCALE = 273
FAILURE = (2, 4)


def cube_factors(width, layers):
    stride = 2*width + 1
    factors = []
    for layer, col in product(range(layers), range(width)):
        start = layer*stride
        sites = (start + col, start + width + col, start + width + col + 1)
        if layer:
            sites += (start - stride + col,)
        factors.append(sites)
    return tuple(factors)


def affected(factors, site):
    return tuple(index for index, factor in enumerate(factors) if site in factor)


def scaled_rows(factors, count):
    rows = []
    for site in range(count):
        touching = affected(factors, site)
        neighbors = tuple(other for index in touching for other in factors[index] if other != site)
        assert len(neighbors) == len(set(neighbors))
        assert len(touching) in (1, 2)
        rows.append((52 if len(touching) == 1 else 63, neighbors))
    return tuple(rows)


def apply_scaled(rows, weights):
    return tuple(factor * sum(weights[j] for j in neighbors) for factor, neighbors in rows)


def test_vector(rows, steps, grid):
    weights = (1,) * len(rows)
    for _ in range(steps):
        weights = apply_scaled(rows, weights)
    top = max(weights)
    return tuple((grid * weight + top//2)//top for weight in weights)


def local_probability(factors, width, start, site, mask, p, q):
    positive, negative = q + p, q - p
    for index in affected(factors, site):
        negative_parity = sum(bool(mask & (1 << other)) for other in factors[index] if other != site)
        if index < width:
            negative_parity += bool(start & (1 << index))
        signed_square = -p*p if negative_parity % 2 else p*p
        positive *= q*q + signed_square
        negative *= q*q - signed_square
    return Fraction(positive, positive + negative)


def check_conditionals(factors, rows, width, start):
    for site, (factor, neighbors) in enumerate(rows):
        masks = tuple(sum(1 << j for j, flipped in zip(neighbors, signs) if flipped)
                      for signs in product((False, True), repeat=len(neighbors)))
        probabilities = {mask: local_probability(factors, width, start, site, mask, 1, 2)
                         for mask in masks}
        for other in neighbors:
            bit = 1 << other
            measured = max(abs(probability - probabilities[mask ^ bit])
                           for mask, probability in probabilities.items() if not mask & bit)
            assert measured == Fraction(factor, SCALE)


def joint_marginal(width, layers, p, q, start, column):
    factors = cube_factors(width, layers)
    factor_masks = tuple(sum(1 << site for site in factor) for factor in factors)
    count = layers*(2*width + 1)
    target = (layers - 1)*(2*width + 1) + column
    total, numerator = 0, 0
    for mask in range(1 << count):
        negative = mask.bit_count()
        weight = (q+p)**(count-negative)*(q-p)**negative
        for index, pattern in enumerate(factor_masks):
            parity = (mask & pattern).bit_count()
            if index < width:
                parity += bool(start & (1 << index))
            weight *= q*q - p*p if parity % 2 else q*q + p*p
        total += weight
        if not mask & (1 << target):
            numerator += weight
    return Fraction(numerator, total)


def transfer_marginal(width, layers, p, q, start, column):
    matrix = transfer(width, p, q)
    total = (1,) * len(matrix)
    numerator = positive_targets(total, column)
    for _ in range(layers):
        total, numerator = apply(matrix, total), apply(matrix, numerator)
    return Fraction(numerator[start], total[start])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--require-half-contraction', action='store_true')
    args = parser.parse_args()

    expected = [(width, cubes//width) for cubes in range(1, 9)
                for width in range(1, cubes + 1) if cubes % width == 0]
    assert [(width, layers) for width, layers, _, _ in CASES] == expected
    failures = []
    audits = 0
    for width, layers, steps, grid in CASES:
        count = layers*(2*width + 1)
        factors = cube_factors(width, layers)
        rows = scaled_rows(factors, count)
        for start in (0, 1):
            check_conditionals(factors, rows, width, start)
        audits += 2 * count

        trial = test_vector(rows, steps, grid)
        assert min(trial) > 0
        ratios = tuple(Fraction(value, SCALE * component)
                       for value, component in zip(apply_scaled(rows, trial), trial))
        if (width, layers) == FAILURE:
            assert min(ratios) > 1
            failures.append((width, layers))
            margin = min(value - SCALE*component for value, component in zip(apply_scaled(rows, trial), trial))
            assert margin == 13
            print(f'Half-strength width two, four layers: {count} sites, '
                  f'minimum integer margin {margin}, minimum ratio {float(min(ratios)):.9f}.')
            if args.require_half_contraction:
                assert max(ratios) < 1, 'the half-strength comparison condition fails'
        else:
            assert max(ratios) < 1
        if (width, layers) == (1, 2):
            plain = max(apply_scaled(rows, (1,) * count))
            assert Fraction(plain, SCALE) == Fraction(15, 13)
            print(f'Half-strength width one, two layers: plain row sum 15/13, '
                  f'weighted maximum {max(ratios)}.')
    assert failures == [FAILURE]
    print(f'All {len(CASES)} rectangles through eight cubes classified. '
          f'{audits} local conditional rows independently checked.')

    checks = ((1, 3, 1, 4, 0, 0), (2, 2, 1, 4, 1, 1), (3, 2, 1, 2, 0, 1), (3, 2, 1, 2, 2, 1))
    values = tuple(joint_marginal(*case) for case in checks)
    assert values == tuple(transfer_marginal(*case) for case in checks)
    assert values[2] == Fraction(3835, 5019)
    print('Four exact joint marginals match the actual transfer, including the two-layer 3835/5019 control.')


if __name__ == '__main__':
    main()
