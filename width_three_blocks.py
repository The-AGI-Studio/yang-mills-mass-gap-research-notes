"""Cycle 32. Exact three-layer transfer checks in a three-cube-wide slab."""

import argparse
from fractions import Fraction
from itertools import product
from math import prod

from slab_tuning import SIGNS


STATES = tuple(product(SIGNS, repeat=3))


def kernel(p, q, signs):
    x, y, z = signs
    return (q**10 + p**4 * q**6 * (x + y + z) + p**6 * q**4 * (x * y + y * z)
            + p**8 * q**2 * (x * z + x * y * z))


def face_weight(p, q, state):
    return prod(q + p * sign for sign in state)


def transfer(p, q):
    return tuple(tuple(face_weight(p, q, t) * kernel(p, q, tuple(a * b for a, b in zip(s, t)))
                       for t in STATES) for s in STATES)


def multiply(left, right):
    columns = tuple(zip(*right))
    return tuple(tuple(sum(a * b for a, b in zip(row, col)) for col in columns) for row in left)


def face_products(edges):
    return tuple(edges[i] * edges[i + 3] * edges[i + 6] * edges[i + 7] for i in range(3))


def verify_longitudinal_sums(p, q):
    totals = dict.fromkeys(STATES, 0)
    for edges in product(SIGNS, repeat=10):
        totals[face_products(edges)] += prod(q + p * sign for sign in edges)
    assert totals == {signs: 128 * kernel(p, q, signs) for signs in STATES}


def verify_gauge_fixed_links(p, q):
    """Set the eight longitudinal links and seven bottom tree links to plus."""
    table = [[0] * 8 for _ in STATES]
    for free in product(SIGNS, repeat=13):
        bottom = (1,) * 7 + free[:3]
        top = free[3:]
        s, t = face_products(bottom), face_products(top)
        longitudinal = prod(q + p * a * b for a, b in zip(bottom, top))
        table[STATES.index(s)][STATES.index(t)] += face_weight(p, q, s) * face_weight(p, q, t) * longitudinal
    expected = [[128 * face_weight(p, q, s) * value for value in row]
                for s, row in zip(STATES, transfer(p, q))]
    assert table == expected


def check_block(p, q):
    matrix = transfer(p, q)
    cube = multiply(multiply(matrix, matrix), matrix)
    for s, t in product(range(8), repeat=2):
        reference = matrix[s][0] * matrix[0][0] * matrix[0][t]
        paths = tuple(matrix[s][u] * matrix[u][v] * matrix[v][t]
                      for u, v in product(range(8), repeat=2))
        assert reference > 0 and paths[0] == max(paths) == reference
        assert reference <= cube[s][t] == sum(paths) <= 64 * reference

    for s in STATES:
        row = tuple(kernel(p, q, tuple(a * b for a, b in zip(s, t))) for t in STATES)
        assert sum(row) == 8 * q**10
        for strip in range(3):
            assert Fraction(sum(t[strip] * w for t, w in zip(STATES, row)), sum(row)) == s[strip] * Fraction(p, q)**4
    return Fraction(cube[-1][-1], matrix[-1][0] * matrix[0][0] * matrix[0][-1])


def field_free_error(length):
    faces = 13 * length + 3
    exponent = 4 * (length // 2)
    return Fraction(faces - 1, faces)**exponent - Fraction(1, 4)**exponent


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--expect-width-two-factor', action='store_true')
    parser.add_argument('--expect-field-free-decay', action='store_true')
    args = parser.parse_args()

    couplings = ((1, 4), (1, 2), (3, 4), (9, 10), (4682, 4683), (2000, 2001), (999999, 1000000))
    ratios = {pair: check_block(*pair) for pair in couplings}
    print(f'{4096 * len(couplings)} individual paths and {64 * len(couplings)} block entries fit the reference bound.')
    for pair in ((1, 4), (1, 2), (2000, 2001)):
        verify_longitudinal_sums(*pair)
    verify_gauge_fixed_links(1, 2)
    print('Twenty-four longitudinal sign sums and one complete gauge-fixed link table matched.')

    ratio = ratios[1, 4]
    assert 16 < ratio <= 64
    if args.expect_width_two_factor:
        assert ratio <= 16, 'width-three all-negative entry exceeds sixteen reference paths'
    print(f'At 1/4, the all-negative entry gives ratio {ratio} (about {float(ratio):.12g}).')

    for length in (12, 48, 96, 180, 360, 720):
        assert field_free_error(length) > Fraction(4, 5)
    error = field_free_error(360)
    bound = 2 * Fraction(63, 64)**60
    assert error > bound
    if args.expect_field_free_decay:
        assert error <= bound, 'width-three field-free covariance error exceeds the weighted envelope at distance 180'
    print(f'At length 360, separation 180: field-free error {float(error):.12g} exceeds {float(bound):.12g}.')


if __name__ == '__main__':
    main()
