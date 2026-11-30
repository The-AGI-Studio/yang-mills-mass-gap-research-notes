"""Cycle 4. Exact checks for late-time attenuation and phase centering."""

from fractions import Fraction

from transfer_gap import eigenvalue


def two_mode_signal(n, physical_time):
    steps = n * physical_time
    fast = eigenvalue(n, 1) ** steps
    slow = eigenvalue(n, n) ** steps
    return Fraction(15, 16) * fast + Fraction(1, 16) * slow


def check(condition, description):
    if not condition:
        raise AssertionError(description)


def main():
    for n in (4, 8, 16, 32):
        early = two_mode_signal(n, 1) / two_mode_signal(n, 0)
        late = two_mode_signal(n, 13) / two_mode_signal(n, 12)
        fast = eigenvalue(n, 1) ** n
        check(0 < fast < Fraction(1, 2), "fast-only block control")
        check(0 < early < Fraction(1, 2), "early two-mode block control")
        check(Fraction(3, 4) < late < 1, "late two-mode block must fail")
        print(f"n={n}: fast-only and early ratios < 1/2; late ratio > 3/4.")

    weights = (Fraction(1, 2), Fraction(1, 2))
    means = (1, -1)
    overall_mean = sum(weight * mean for weight, mean in zip(weights, means))
    variance = sum(weight * (mean - overall_mean) ** 2
                   for weight, mean in zip(weights, means))
    for physical_time in (0, 1, 4, 12):
        centered = eigenvalue(4, 1) ** (4 * physical_time)
        mixed = centered + variance
        check(mixed - centered == 1, "mixed-mean subtraction must leave variance")
    centered = eigenvalue(4, 1) ** 4
    check(centered == Fraction(81, 256), "phase-centered reference value")
    check(centered + variance == Fraction(337, 256), "mixed reference value")
    print("t=1: phase-centered 81/256; mixed-centered 337/256; residual exactly 1.")


if __name__ == "__main__":
    main()
