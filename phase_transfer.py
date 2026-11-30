"""Cycle 6. Exact phase-localized tests of one-block attenuation."""

from fractions import Fraction

from transfer_gap import eigenvalue


def signal(factors, phase_weights, time):
    return sum(weight * factor**time for weight, factor in zip(phase_weights, factors))


def check(condition, description):
    if not condition:
        raise AssertionError(description)


def main():
    q = Fraction(3, 4)
    mixed = (Fraction(15, 16), Fraction(1, 16))
    fast_phase = (1, 0)
    slow_phase = (0, 1)
    for n in (4, 8, 16, 32):
        factors = (eigenvalue(n, 1) ** n, eigenvalue(n, n) ** n)
        fast, slow = factors
        check(0 < fast < q < slow < 1, "phase-specific threshold controls")
        check(slow > 1 - Fraction(1, n), "slow phase factor approaches one")
        for time in (0, 1, 12):
            for weights in (mixed, fast_phase, slow_phase):
                now = signal(factors, weights, time)
                following = signal(factors, weights, time + 1)
                after = signal(factors, weights, time + 2)
                check(0 < following <= now, "factor-one transfer inequality")
                check(following**2 <= now * after, "positive spectral log convexity")
        early = signal(factors, mixed, 1) / signal(factors, mixed, 0)
        late = signal(factors, mixed, 13) / signal(factors, mixed, 12)
        check(early < Fraction(1, 2) < q < late, "aggregate early pass and late failure")
        slow_local = signal(factors, slow_phase, 1) - q * signal(factors, slow_phase, 0)
        check(slow_local > 0, "slow-phase localized inequality must fail")
        print(f"n={n}: factor 1 passes, early mixture passes 3/4, slow phase and late mixture fail.")
        if n == 4:
            check((early, fast, slow) == (Fraction(361665, 1048576),
                                         Fraction(81, 256), Fraction(50625, 65536)),
                  "published exact values")
            print(f"n=4: early mix {early}, fast {fast}, slow {slow}.")


if __name__ == "__main__":
    main()
