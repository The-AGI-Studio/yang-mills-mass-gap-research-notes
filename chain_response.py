"""Cycle 14. Exact covariance response of an open spin chain."""

from fractions import Fraction
from itertools import product
from math import prod


def open_chain(sites, bias):
    return [
        (spins, Fraction(1, 2) * prod(
            (1 + bias * left * right) / 2 for left, right in zip(spins, spins[1:])
        ))
        for spins in product((-1, 1), repeat=sites)
    ]


def average(states, observable):
    return sum(weight * observable(spins) for spins, weight in states)


def main():
    base_bias, local_bias, weight = Fraction(1, 4), Fraction(1, 2), Fraction(1, 16)
    for sites in (4, 6, 9, 11):
        base = open_chain(sites, base_bias)
        local = open_chain(sites, local_bias)
        aligned = lambda spins: abs(sum(spins)) == sites
        p_aligned = average(base, aligned)
        assert p_aligned == ((1 + base_bias) / 2) ** (sites - 1)
        bonus = 1 + weight / ((1 - weight) * p_aligned)
        global_change = [
            (spins, probability * (1 - weight) * (bonus if aligned(spins) else 1))
            for spins, probability in base
        ]
        for law in (base, local, global_change):
            assert average(law, lambda _: 1) == 1
            assert average(law, lambda spins: spins[0]) == 0

        for distance in range(1, sites):
            two_spins = lambda spins: spins[0] * spins[distance]
            expected = base_bias**distance
            assert average(base, two_spins) == expected
            local_error = average(local, two_spins) - expected
            global_error = average(global_change, two_spins) - expected
            assert local_error == local_bias**distance - expected
            assert 0 < local_error <= local_bias**distance
            assert global_error == weight * (1 - expected) >= Fraction(3, 64)
            if distance == 8:
                assert local_error == Fraction(255, 65536)
                assert global_error == Fraction(65535, 1048576) > local_bias**distance
                print(f"{sites} sites, distance 8: local {local_error}, global {global_error}.")

        left, right = 1, sites - 2
        distance = right - left
        signal = lambda spins: spins[left] * spins[right]
        connected = []
        for k in range(sites - 1):
            bond = lambda spins: spins[k] * spins[k + 1]
            value = average(base, lambda spins: signal(spins) * bond(spins))
            value -= average(base, signal) * average(base, bond)
            expected = base_bias**(distance - 1) * (1 - base_bias**2)
            assert value == (expected if left <= k < right else 0)
            connected.append(value)
        assert sum(connected) == distance * base_bias**(distance - 1) * (1 - base_bias**2)

    print("Exact enumeration covered chain sizes 4, 6, 9 and 11.")
    print("All off-interval bond responses vanished. The global control failed the local envelope.")


if __name__ == "__main__":
    main()
