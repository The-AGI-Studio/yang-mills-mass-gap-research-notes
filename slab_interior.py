"""Cycle 26. Exact covariance of interior plaquettes in an open cubical slab."""

import argparse
from fractions import Fraction
from itertools import combinations, product
from math import prod

from slab_tuning import SIGNS, covariance


def measured_table(length, i, j, p, q, left, right):
    """Transfer from the left boundary, keeping the two measured signs fixed."""
    transfer = tuple(tuple((q + p * t) * (q**4 + p**4 * s * t) for t in SIGNS)
                     for s in SIGNS)
    weights = tuple(weight * (q + p * s) for weight, s in zip(left, SIGNS))
    for _ in range(i):
        weights = tuple(sum(weights[s] * transfer[s][t] for s in range(2)) for t in range(2))
    tail = right
    for _ in range(length - j):
        tail = tuple(sum(transfer[s][t] * tail[t] for t in range(2)) for s in range(2))
    table = ((weights[0], 0), (0, weights[1]))
    for _ in range(j - i):
        table = tuple(tuple(sum(row[s] * transfer[s][t] for s in range(2)) for t in range(2))
                      for row in table)
    return tuple(tuple(value * weight for value, weight in zip(row, tail)) for row in table)


def enumerate_faces(length, i, j, p, q, left, right):
    """Sum raw side-face assignments under each cube constraint."""
    allowed = {sign: tuple(row for row in product(SIGNS, repeat=4) if prod(row) == sign)
               for sign in SIGNS}
    table = [[0, 0], [0, 0]]
    for signs in product(SIGNS, repeat=length + 1):
        weight = left[signs[0] < 0] * right[signs[-1] < 0]
        weight *= prod(q + p * s for s in signs)
        for sides in product(*(allowed[s * t] for s, t in zip(signs, signs[1:]))):
            table[signs[i] < 0][signs[j] < 0] += weight * prod(q + p * s for row in sides for s in row)
    return tuple(tuple(value for value in row) for row in table)


def slab_error(length, i, j, p, q, left, right):
    baseline = covariance(measured_table(length, i, j, 1, 4, left, right))
    tuned = covariance(measured_table(length, i, j, p, q, left, right))
    assert baseline >= 0 and tuned >= 0
    return abs(tuned - baseline)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--expect-boundary-bound', action='store_true',
                        help='apply the interior bound to the unbuffered boundary pair')
    args = parser.parse_args()
    left, right = (1, 256064), (1, 262144)
    cutoff = Fraction(108, 125)
    boundary = slab_error(2, 0, 2, 2000, 2001, left, right)
    interior = slab_error(4, 1, 3, 2000, 2001, left, right)
    assert interior < cutoff < boundary
    if args.expect_boundary_bound:
        assert boundary <= cutoff, 'unbuffered boundary covariance error exceeds 108/125'
    print(f'Boundary covariance error: {boundary} (about {float(boundary):.12g}).')
    print(f'Interior covariance error: {interior} (about {float(interior):.12g}).')

    for length, i, j, p, q, u, v in (
        (2, 0, 2, 2000, 2001, left, right),
        (3, 1, 2, 15, 16, (0, 1), (1, 0)),
        (4, 1, 3, 2000, 2001, left, right),
    ):
        raw = enumerate_faces(length, i, j, p, q, u, v)
        table = measured_table(length, i, j, p, q, u, v)
        assert raw == tuple(tuple(8**length * value for value in row) for row in table)
    print('Three raw face sums agreed with the measured transfer tables.')

    endpoints = ((1, 1), (1, 0), (0, 1), left, right)
    totals = 0
    for length in (3, 4, 5, 7, 9, 12):
        faces = 5 * length + 1
        for i, j in combinations(range(1, length), 2):
            separation = j - i
            envelope = Fraction(12, 5) * Fraction(3, 5)**separation
            for u, v in product(endpoints, repeat=2):
                assert slab_error(length, i, j, faces - 1, faces, u, v) <= envelope
                totals += 1
    print(f'{totals} exact interior comparisons fit the original distance bound.')


if __name__ == '__main__':
    main()
