"""Cycle 28. Exact plaquette covariance in a two-cube-wide slab."""

import argparse
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, product
from math import prod

from slab_tuning import SIGNS, covariance


STATES = tuple(product(SIGNS, repeat=2))
IDENTITY = tuple(tuple(int(s == t) for t in STATES) for s in STATES)
LEFT = (1, 1, 256064, 256064)
RIGHT = (1, 1, 262144, 262144)


def side_kernel(p, q, x, y):
    return q**7 + p**4 * q**3 * (x + y) + p**6 * q * x * y


def face_weight(p, q, state):
    return prod(q + p * sign for sign in state)


@lru_cache(maxsize=None)
def transfer_power(p, q, steps):
    if steps == 0:
        return IDENTITY
    if steps == 1:
        return tuple(tuple(face_weight(p, q, t) * side_kernel(p, q, s[0] * t[0], s[1] * t[1])
                           for t in STATES) for s in STATES)
    prior = transfer_power(p, q, steps - 1)
    columns = tuple(zip(*transfer_power(p, q, 1)))
    return tuple(tuple(sum(a * b for a, b in zip(row, col)) for col in columns) for row in prior)


def joint_table(length, i, j, p, q, left, right):
    initial = tuple(weight * face_weight(p, q, state) for weight, state in zip(left, STATES))
    left_message = tuple(sum(a * b for a, b in zip(initial, col))
                         for col in zip(*transfer_power(p, q, i)))
    right_message = tuple(sum(a * b for a, b in zip(row, right))
                          for row in transfer_power(p, q, length - j))
    middle = transfer_power(p, q, j - i)
    return tuple(tuple(left_message[s] * middle[s][t] * right_message[t] for t in range(4))
                 for s in range(4))


def sign_covariance(joint, strip):
    table = [[0, 0], [0, 0]]
    for state, row in zip(STATES, joint):
        for other, weight in zip(STATES, row):
            table[state[strip] < 0][other[strip] < 0] += weight
    return covariance(table)


def errors(length, i, j, p, q, left, right):
    baseline = joint_table(length, i, j, 1, 4, left, right)
    tuned = joint_table(length, i, j, p, q, left, right)
    return tuple(abs(sign_covariance(tuned, strip) - sign_covariance(baseline, strip)) for strip in range(2))


def sum_side_faces(p, q, x, y):
    """Enumerate the seven longitudinal plaquette signs before reducing them."""
    return sum(prod(q + p * face for face in sides) for sides in product(SIGNS, repeat=7)
               if prod(sides[:3]) * sides[6] == x and prod(sides[3:6]) * sides[6] == y)


def cross_section(links):
    return (links[0] * links[2] * links[4] * links[5],
            links[1] * links[3] * links[5] * links[6])


def enumerate_one_layer_links(p, q):
    """Enumerate gauge-fixed links on two cubes that share a face."""
    table = [[0] * 4 for _ in STATES]
    for free in product(SIGNS, repeat=9):
        lower, upper = (1, 1, 1, 1, 1) + free[:2], free[2:]
        s, t = cross_section(lower), cross_section(upper)
        sides = tuple(a * b for a, b in zip(lower, upper))
        weight = face_weight(p, q, s) * face_weight(p, q, t) * prod(q + p * side for side in sides)
        table[STATES.index(s)][STATES.index(t)] += weight
    return tuple(tuple(row) for row in table)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--expect-boundary-bound', action='store_true',
                        help='require the interior envelope to hold with no outer layers')
    args = parser.parse_args()
    cutoff = Fraction(108, 125)
    boundary = errors(2, 0, 2, 2000, 2001, LEFT, RIGHT)[0]
    interior = errors(4, 1, 3, 2000, 2001, LEFT, RIGHT)[0]
    assert interior < cutoff < boundary
    if args.expect_boundary_bound:
        assert boundary <= cutoff, 'width-two boundary covariance error exceeds 108/125'
    print(f'Boundary covariance error: {boundary} (about {float(boundary):.12g}).')
    print(f'Interior covariance error: {interior} (about {float(interior):.12g}).')

    for p, q in ((1, 4), (1, 2), (2000, 2001)):
        for x, y in STATES:
            assert sum_side_faces(p, q, x, y) == 32 * side_kernel(p, q, x, y)
        free = (1, 1, 1, 1)
        reduced = joint_table(1, 0, 1, p, q, free, free)
        assert enumerate_one_layer_links(p, q) == tuple(tuple(32 * w for w in row) for row in reduced)
    b = Fraction(1, 2)
    normalized = {state: Fraction(side_kernel(1, 2, *state), 2**7) for state in STATES}
    determinant = normalized[1, 1] * normalized[-1, -1] - normalized[1, -1] * normalized[-1, 1]
    assert determinant == 4 * (b**6 - b**8) == Fraction(3, 64)
    print('Twelve side-face sums and three gauge-fixed link tables matched. The shared-face kernel determinant was 3/64 at b=1/2.')

    endings = ((1, 1, 1, 1), (1, 0, 0, 0), (0, 0, 0, 1), (1, 0, 0, 1), LEFT, RIGHT)
    count = 0
    worst = (Fraction(0), 0, 0)
    for length in (3, 4, 5, 7, 9, 12):
        faces = 9 * length + 2
        for i, j in combinations(range(1, length), 2):
            envelope = Fraction(12, 5) * Fraction(3, 5)**(j - i)
            for left, right in product(endings, repeat=2):
                for error in errors(length, i, j, faces - 1, faces, left, right):
                    assert error <= envelope
                    if j - i >= 2:
                        worst = max(worst, (error / envelope, length, j - i))
                    count += 1
    ratio, length, distance = worst
    print(f'{count} exact interior comparisons fit the envelope for both strips.')
    print(f'Largest fraction of the envelope at separation at least two: about {float(ratio):.12g} '
          f'at length {length}, separation {distance}.')


if __name__ == '__main__':
    main()
