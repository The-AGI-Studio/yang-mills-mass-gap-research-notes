"""Exact heat-bath influence for four five-sign blocks of a 2-by-4 slab."""

import argparse
from fractions import Fraction
from itertools import combinations, product
from math import prod

from joint_slab_comparison import apply_scaled, cube_factors, scaled_rows, test_vector


def bit(mask, index):
    return (mask >> index) & 1


def face_weight(parity, numerator, denominator):
    return denominator - numerator if parity % 2 else denominator + numerator


def block_weights(left, right, p, q):
    """Vary one layer; signs set in the masks are negative."""
    for state in range(32):
        weight = prod(face_weight(bit(state, i), p, q) for i in range(5))
        for i in range(2):
            local = bit(state, i) + bit(state, i + 2) + bit(state, i + 3)
            weight *= face_weight(bit(left, i) + local, p*p, q*q)
            if right is not None:
                weight *= face_weight(bit(right, i) + bit(state, i), p*p, q*q)
        yield weight


def total_variation(weights, other):
    total, other_total = sum(weights), sum(other)
    numerator = sum(abs(a * other_total - b * total) for a, b in zip(weights, other))
    return Fraction(numerator, 2 * total * other_total)


def boundary_weights(p, q):
    return {(left, right): tuple(block_weights(left, right, p, q))
            for left, right in product(range(4), (*range(4), None))}


def influence_maxima(p, q):
    return max_law_influences(boundary_weights(p, q))


def max_law_influences(laws):
    pairs = list(combinations(range(4), 2))
    left = max(total_variation(laws[a, fixed], laws[b, fixed])
               for a, b in pairs for fixed in range(4))
    right = max(total_variation(laws[fixed, a], laws[fixed, b])
                for a, b in pairs for fixed in range(4))
    end = max(total_variation(laws[a, None], laws[b, None]) for a, b in pairs)
    return left, right, end


def full_joint_weight(mask, start, factor_masks):
    """Integer weights of the unchanged 20-sign law at strength one half."""
    weight = 3**(20 - mask.bit_count())
    for index, factor in enumerate(factor_masks):
        boundary = bit(start, index) if index < 2 else 0
        weight *= face_weight((mask & factor).bit_count() + boundary, 1, 4)
    return weight


def cross_check(factors):
    factor_masks = tuple(sum(1 << site for site in cube) for cube in factors)
    count = 0
    for layer in range(4):
        options = (*range(4),) if layer < 3 else (None,)
        for left, right in product(range(4), options):
            start = left if layer == 0 else 0
            outside = left << (5 * (layer - 1)) if layer else 0
            # Setting the next side signs positive realizes the right parity.
            if right is not None:
                outside |= right << (5 * (layer + 1))
            full = tuple(full_joint_weight(outside | (state << (5 * layer)), start, factor_masks)
                         for state in range(32))
            local = tuple(block_weights(left, right, 1, 2))
            assert total_variation(full, local) == 0
            count += 1
    return count


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--require-singleton-contraction', action='store_true')
    parser.add_argument('--bias-zero-strength', action='store_true')
    args = parser.parse_args()

    factors = cube_factors(2, 4)
    assert cross_check(factors) == 52
    left, right, end = influence_maxima(1, 2)
    assert (left, right, end) == (Fraction(6214, 20881), Fraction(3057, 10598), Fraction(892, 3133))
    rows = (right, left + right, left + right, end)
    assert max(rows) == Fraction(18527027, 31613834) < 1
    print(f'Half-strength influence maxima (left, right, end): {left}, {right}, {end}.')
    print(f'Largest four-layer block row sum: {max(rows)}.')
    print('All 52 representative block laws match the unchanged joint weight.')
    zero = boundary_weights(0, 1)
    if args.bias_zero_strength:
        # Give the same factor of two to states with the first sign positive.
        zero = {boundary: tuple(2 * weight if state % 2 == 0 else weight
                                for state, weight in enumerate(weights))
                for boundary, weights in zero.items()}
    assert max_law_influences(zero) == (0, 0, 0)
    print('Zero-strength control: every block row sum is zero.')
    assert len(zero) == 20 and all(weights == (1,) * 32 for weights in zero.values()), (
        'zero-strength weights must all be unit weights')
    print('All 20 zero-strength boundary weight lists have 32 unit entries.')

    singleton = scaled_rows(factors, 20)
    witness = test_vector(singleton, 4, 100)
    margin = min(a - 273*v for a, v in zip(apply_scaled(singleton, witness), witness))
    assert min(witness) > 0 and margin == 13
    print(f'Half-strength singleton control: minimum scaled excess {margin}.')
    if args.require_singleton_contraction:
        assert margin <= 0, 'the singleton comparison fails on the same joint law'


if __name__ == '__main__':
    main()
