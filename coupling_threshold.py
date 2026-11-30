"""Cycle 10. Check the exact SU(2) bare-coupling conversion and boundary."""

from fractions import Fraction


def strong_coupling_margin(beta, size, dimension):
    return Fraction(size, 2) - 8 * size * (dimension - 1) * abs(beta)


def main():
    size, dimension = 2, 4
    lattice_limit = Fraction(1, 16 * (dimension - 1))
    wilson_limit = size**2 * lattice_limit
    assert (lattice_limit, wilson_limit) == (Fraction(1, 48), Fraction(1, 12))

    cases = (
        (wilson_limit / 2, Fraction(1, 2)),
        (wilson_limit, Fraction(0)),
        (2 * wilson_limit, Fraction(-1)),
    )
    for wilson_beta, expected in cases:
        beta = wilson_beta / size**2
        # The constants in the exponent cancel when comparing two plaquette traces.
        for trace_difference in (-4, -2, 2, 4):
            assert wilson_beta * trace_difference / size == size * beta * trace_difference
        margin = strong_coupling_margin(beta, size, dimension)
        assert margin == expected
        assert (margin > 0) == (abs(beta) < lattice_limit) == (wilson_beta < wilson_limit)
        print(f"Assessment beta {wilson_beta}: margin {margin}.")

    probe = Fraction(1, 16)
    correct = strong_coupling_margin(probe / size**2, size, dimension)
    missing_factor = strong_coupling_margin(probe / size, size, dimension)
    assert (correct, missing_factor) == (Fraction(1, 4), Fraction(-1, 2))
    print(f"At assessment beta {probe}: correct margin {correct}, missing-factor control {missing_factor}.")


if __name__ == "__main__":
    main()
