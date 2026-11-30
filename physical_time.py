"""Cycle 2. Exact checks for translating a lattice step to physical time."""

from fractions import Fraction


def lattice_steps(time, spacing):
    return time // spacing


def attenuation(coefficient, time, spacing):
    return coefficient ** lattice_steps(time, spacing)


def check(condition, description):
    if not condition:
        raise AssertionError(description)


def main():
    unit_time = Fraction(1)
    threshold = Fraction(1, 2)
    spacing = Fraction(1, 4)
    coefficient = Fraction(3, 4)
    observed = attenuation(coefficient, unit_time, spacing)
    check(observed == Fraction(81, 256) < threshold, "unit-time control")
    wrong_units = coefficient
    check(wrong_units == Fraction(3, 4) > threshold, "one-step mistake must fail")
    print(f"Matched control: {observed} < {threshold} < {wrong_units}.")

    for n in (2, 4, 8, 16):
        spacing = Fraction(1, n)
        off_grid_time = Fraction(7, 5)
        steps = lattice_steps(off_grid_time, spacing)
        check(0 <= off_grid_time - steps * spacing < spacing, "grid rounding")
        check(lattice_steps(unit_time, spacing) == n, "unit-time step count")
        slow = 1 - Fraction(1, n * n)
        check(0 < slow < 1, "positive one-step decay")
        check(attenuation(slow, unit_time, spacing) > threshold,
              "physical benchmark must reject slow mode")
        print(f"n={n}: {n} steps per physical unit; slow mode exceeds {threshold}.")


if __name__ == "__main__":
    main()
