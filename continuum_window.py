"""Cycle 3. Exact physical-time continuity and decay checks for the transfer model."""

from fractions import Fraction
from itertools import combinations

from transfer_gap import eigenvalue


def signal(n, steps):
    return sum(Fraction(1, 2**k) * eigenvalue(n, k) ** steps
               for k in range(1, n + 1))


def check(condition, description):
    if not condition:
        raise AssertionError(description)


def main():
    exponential_at_twelve = Fraction(1, 2**12)
    for n in (2, 4, 8, 16, 32):
        grid = (0, 1, n // 2 + 1, n + 1, 2 * n, 4 * n)
        values = {step: signal(n, step) for step in grid}
        check(len(values) == 6, "six distinct positions in physical time")
        slope = sum(Fraction(1, k * 2**k) for k in range(1, n + 1))
        for left, right in combinations(grid, 2):
            distance = Fraction(right - left, n)
            difference = values[left] - values[right]
            check(0 <= values[right] <= values[left] <= 1, "bounded correlations")
            check(0 <= difference <= slope * distance <= distance,
                  "common physical-time modulus")

        first_slope = n * (values[0] - values[1])
        check(first_slope == slope > Fraction(1, 2),
              "planted half-slope modulus must fail")

        if n >= 4:
            mode_three_at_twelve = Fraction(1, 8) * eigenvalue(n, 3) ** (12 * n)
            check(mode_three_at_twelve > exponential_at_twelve,
                  "the fixed mode alone must defeat the physical-time exponential")
        print(f"n={n}: compact modulus passed on all 15 grid pairs; half-slope control failed.")

    test_signal = signal(16, 12 * 16)
    check(Fraction(1, 100) < test_signal < Fraction(1, 50),
          "full value at t=12 must lie in its published interval")
    check(test_signal > 40 * exponential_at_twelve, "more than 40 times the benchmark")
    print("n=16 at t=12: 1/100 < correlation < 1/50, above 40/4096.")


if __name__ == "__main__":
    main()
