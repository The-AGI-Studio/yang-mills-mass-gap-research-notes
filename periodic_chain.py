"""Cycle 16. Exact covariance comparisons on a periodic spin chain."""

import argparse
from fractions import Fraction
from itertools import product
from math import prod


def enumerate_covariances(length, bond_denominator):
    """Return centered spin covariances using integer Gibbs weights."""
    totals = [0] * (length // 2)
    partition = 0
    for spins in product((-1, 1), repeat=length):
        weight = prod(
            bond_denominator + spin * spins[(index + 1) % length]
            for index, spin in enumerate(spins)
        )
        partition += weight
        for distance, total in enumerate(totals, start=1):
            totals[distance - 1] = total + weight * spins[0] * spins[distance]
    return [Fraction(total, partition) for total in totals]


def periodic_covariance(bond_mean, short, long):
    first, second = bond_mean**short, bond_mean**long
    return (first + second) / (1 + first * second)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--expect-open-envelope', action='store_true',
                        help='require the smaller open-chain bound as a false control')
    args = parser.parse_args()
    low, high, reward = Fraction(1, 4), Fraction(1, 2), Fraction(1, 16)
    checked = 0
    for length in (3, 4, 5, 6, 8, 9, 12, 16):
        initial = enumerate_covariances(length, 4)
        changed = enumerate_covariances(length, 2)
        for short, (before, after) in enumerate(zip(initial, changed), start=1):
            long = length - short
            assert before == periodic_covariance(low, short, long)
            assert after == periodic_covariance(high, short, long)
            wrapped_error = after - high**short
            assert 0 <= wrapped_error <= high**long
            assert 0 <= after - before <= 2 * high**short
            assert reward * (1 - before) >= Fraction(1, 32)
            checked += 1

    old_envelope = high**4
    short_ring_error = periodic_covariance(high, 4, 4) - periodic_covariance(low, 4, 4)
    assert short_ring_error == Fraction(1965600, 16843009) > old_envelope
    if args.expect_open_envelope and short_ring_error > old_envelope:
        raise AssertionError(f'8-site antipodes: {short_ring_error} exceeds {old_envelope}')

    before = periodic_covariance(low, 8, 8)
    ring_error = periodic_covariance(high, 8, 8) - before
    alignment_error = reward * (1 - before)
    assert ring_error == Fraction(2190433190400, 281479271743489)
    assert alignment_error == Fraction(4294836225, 68719476752) > 2 * high**8
    print(f'Exact spin enumeration checked {checked} volume-and-distance pairs.')
    print(f'8 sites, distance 4: local error {short_ring_error} exceeds open bound {old_envelope}.')
    print(f'16 sites, distance 8: local error {ring_error}, whole-ring error {alignment_error}.')
    print(f'Only the local change fits the periodic envelope {2 * high**8} at distance 8.')


if __name__ == '__main__':
    main()
