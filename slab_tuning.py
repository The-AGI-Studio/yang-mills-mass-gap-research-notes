"""Cycle 24. Exact local plaquette covariance in an open cubical slab."""

import argparse
from fractions import Fraction
from itertools import product
from math import prod


SIGNS = (1, -1)


def endpoint_weights(length, p, q):
    plus, minus = q + p, q - p
    same, different = q**4 + p**4, q**4 - p**4
    transfer = ((plus * same, minus * different), (plus * different, minus * same))
    weights = ((plus, 0), (0, minus))
    for _ in range(length):
        weights = tuple(tuple(sum(row[k] * transfer[k][col] for k in range(2))
                              for col in range(2)) for row in weights)
    return weights


def covariance(weights):
    (a, b), (c, d) = weights
    return Fraction(4 * (a * d - b * c), (a + b + c + d)**2)


def enumerate_plaquettes(length, p, q):
    """Sum all allowed face assignments before integrating out the cube sides."""
    sides = {sign: tuple(row for row in product(SIGNS, repeat=4) if prod(row) == sign)
             for sign in SIGNS}
    weights = [[0, 0], [0, 0]]
    left_sum = right_sum = cross_sum = left_square = right_square = 0
    for ends in product(SIGNS, repeat=length + 1):
        face_weight = prod(q + p * sign for sign in ends)
        for side_rows in product(*(sides[a * b] for a, b in zip(ends, ends[1:]))):
            weight = face_weight * prod(q + p * sign for row in side_rows for sign in row)
            weights[ends[0] < 0][ends[-1] < 0] += weight
            if length >= 2:
                left = side_rows[0][0] - side_rows[0][1]
                right = side_rows[-1][0] - side_rows[-1][1]
                left_sum += weight * left
                right_sum += weight * right
                cross_sum += weight * left * right
                left_square += weight * left**2
                right_square += weight * right**2
    if length >= 2:
        assert left_sum == right_sum == cross_sum == 0
        assert left_square > 0 and right_square > 0
    return weights


def enumerate_cube_links(p, q):
    """Independently sum the unrestricted links of a single cube."""
    weights = [[0, 0], [0, 0]]
    for links in product(SIGNS, repeat=12):
        lower, upper, vertical = links[:4], links[4:8], links[8:]
        end_signs = prod(lower), prod(upper)
        side_signs = tuple(lower[k] * upper[k] * vertical[k] * vertical[(k + 1) % 4]
                           for k in range(4))
        weight = prod(q + p * face for face in end_signs + side_signs)
        weights[end_signs[0] < 0][end_signs[1] < 0] += weight
    return weights


def scale(table, factor):
    return [[factor * entry for entry in row] for row in table]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--expect-torus-floor', action='store_true',
                        help='require the slab to meet the old torus-style inverse-square floor')
    args = parser.parse_args()
    for length in (1, 2, 3):
        faces = 5 * length + 1
        for p, q in ((1, 4), (1, 2), (faces - 1, faces)):
            table = enumerate_plaquettes(length, p, q)
            assert table == scale(endpoint_weights(length, p, q), 8**length)
            if length == 1:
                assert enumerate_cube_links(p, q) == scale(table, 128)

    for length in (1, 2, 3, 4, 6, 8, 12):
        faces = 5 * length + 1
        before = covariance(endpoint_weights(length, 1, 4))
        tuned = covariance(endpoint_weights(length, faces - 1, faces))
        error = abs(tuned - before)
        assert 0 <= before and 0 <= tuned
        assert error <= Fraction(12, 5) * Fraction(3, 5)**length
        assert tuned <= Fraction(4, (10 * length + 1) ** (length + 1))
        if length == 3:
            assert before == Fraction(3317760000, 72163470021903649)
            assert tuned == Fraction(514637875129614336000000000000,
                                     127317221207303510606877900463110721)
            floor = Fraction(1, 32 * faces**2)
            assert tuned > before and error < floor
            if args.expect_torus_floor:
                raise AssertionError('three cubes: slab error lies below 1/8192')
            print(f'Three cubes: baseline {before}, tuned covariance {tuned}.')
            print(f'Three cubes: tuned change {error}, below torus-style floor {floor}.')
    print('Nine constrained face sums matched the transfer matrix, and three full cube link sums matched the face sums.')
    print('Six disjoint side-contrast controls had zero covariance and positive variances.')
    print('Seven tuned lengths fitted the uniform exponential error envelope.')


if __name__ == '__main__':
    main()
