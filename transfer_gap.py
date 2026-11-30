"""Exact arithmetic controls for the diagonal transfer model in cycle-01.md."""

from fractions import Fraction


def eigenvalue(inverse_spacing, mode):
    return 1 - Fraction(1, inverse_spacing * mode)


def correlation(inverse_spacing, mode, physical_time):
    return eigenvalue(inverse_spacing, mode) ** (inverse_spacing * physical_time)


def checked(condition, description):
    if not condition:
        raise AssertionError(description)


def main():
    print("n | physical-gap bounds | fast(t=4) < 1/16 < slow(t=4)")
    for n in (2, 4, 8, 16, 32):
        roots = [eigenvalue(n, k) for k in range(1, n + 1)]
        checked(0 < roots[0] < roots[-1] < 1, "positive normalized transfer spectrum")
        checked(all(left < right for left, right in zip(roots, roots[1:])),
                "slowest mode is the last mode")

        x = Fraction(1, n * n)
        lower = n * x
        upper = n * x / (1 - x)
        checked((lower, upper) == (Fraction(1, n), Fraction(n, n * n - 1)),
                "physical energy interval from the logarithm inequality")
        checked(0 < lower <= upper < Fraction(2, n), "bounds shrink to zero")
        for time in (1, 2, 4):
            checked(correlation(n, 1, time) < Fraction(1, 2**time),
                    "fast control must decay below the proposed bound")
        slow = correlation(n, n, 4)
        checked(slow > Fraction(1, 16), "slow mode must reject the proposed bound")

        if n >= 4:
            tower_term = Fraction(1, 8) * correlation(n, 3, 12)
            checked(tower_term > Fraction(1, 2**12),
                    "one fixed tower mode must reject the proposed bound")

        if n == 2:
            checked(correlation(n, 1, 4) == Fraction(1, 256), "table fast value")
            checked(slow == Fraction(6561, 65536), "table slow value")

        print(f"{n:2d} | [{lower}, {upper}] | yes")

    print("Matched pair at n=2, t=4: 1/256 < 1/16 < 6561/65536.")
    print("All exact controls passed. The proposed continuum-gap inference failed.")


if __name__ == "__main__":
    main()
