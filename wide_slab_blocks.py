"""Cycle 30. Exact three-layer transfer bounds and field-free control."""

import argparse
from fractions import Fraction
from itertools import product

from wide_slab_tuning import LEFT, RIGHT, STATES, errors, side_kernel, transfer_power


FREE = (1, 1, 1, 1)


def envelope(distance):
    return 2 * Fraction(15, 16)**(distance // 3)


def tuned_no_field_error(length):
    faces = 9 * length + 2
    distance = length // 2
    return Fraction(faces - 1, faces)**(4 * distance) - Fraction(1, 4)**(4 * distance)


def check_three_layers(p, q):
    transfer = transfer_power(p, q, 1)
    cube = transfer_power(p, q, 3)
    for s, t in product(range(4), repeat=2):
        reference = transfer[s][0] * transfer[0][0] * transfer[0][t]
        assert reference > 0
        paths = tuple(transfer[s][u] * transfer[u][v] * transfer[v][t]
                      for u, v in product(range(4), repeat=2))
        assert paths[0] == reference and max(paths) == reference
        assert reference <= cube[s][t] == sum(paths) <= 16 * reference

    for x, y in STATES:
        weights = tuple(side_kernel(p, q, x * a, y * b) for a, b in STATES)
        assert sum(weights) == 4 * q**7
        assert Fraction(sum(a * w for (a, _), w in zip(STATES, weights)), sum(weights)) == x * Fraction(p, q)**4


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--expect-field-free-decay', action='store_true',
                        help='require the field-free control to meet the weighted decay envelope')
    args = parser.parse_args()

    couplings = ((1, 4), (1, 2), (3, 4), (9, 10), (865, 866), (2000, 2001), (999999, 1000000))
    for p, q in couplings:
        check_three_layers(p, q)
    print(f'{256 * len(couplings)} individual path comparisons and {16 * len(couplings)} block entries passed.')

    p, q = 2000, 2001
    transfer = transfer_power(p, q, 1)
    two_layers = transfer_power(p, q, 2)
    mixed = STATES.index((1, -1))
    ratio = Fraction(two_layers[mixed][mixed], transfer[mixed][0] * transfer[0][mixed])
    assert ratio > 16
    print(f'Two-layer ratio at 2000/2001: {ratio} (about {float(ratio):.12g}).')

    variants = ((FREE, FREE), (LEFT, RIGHT), ((0, 0, 0, 1), (0, 0, 0, 1)))
    for length in (12, 48, 96, 192):
        distance = length // 2
        faces = 9 * length + 2
        for left, right in variants:
            change = errors(length, 1, 1 + distance, faces - 1, faces, left, right)
            assert all(value <= envelope(distance) for value in change)
    print('Twenty-four weighted covariance comparisons fit the block envelope.')

    for length in (12, 48, 96, 192, 384):
        assert tuned_no_field_error(length) > Fraction(3, 4)
    distance = 48
    unweighted = tuned_no_field_error(96)
    bound = envelope(distance)
    assert unweighted > bound
    if args.expect_field_free_decay:
        assert unweighted <= bound, 'field-free covariance error exceeds the weighted envelope at distance 48'
    print(f'At length 96, separation 48: field-free error {float(unweighted):.12g} exceeds {float(bound):.12g}.')


if __name__ == '__main__':
    main()
