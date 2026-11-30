"""Cycle 7. Exact finite-window and late-time checks in two transfer models."""

from fractions import Fraction
from math import comb

from continuum_window import signal
from transfer_gap import eigenvalue


def ring_returns(size, last_time):
    """Return probabilities from a nearest-neighbor recurrence on the ring."""
    counts = [1] + [0] * (size - 1)
    returns = [Fraction(1)]
    for time in range(1, last_time + 1):
        counts = [
            counts[i - 1] + 2 * counts[i] + counts[(i + 1) % size]
            for i in range(size)
        ]
        returns.append(Fraction(counts[0], 4**time))
    return returns


def walk_return(time):
    return Fraction(comb(2 * time, time), 4**time)


def check_probe(label, fast, slow, late_time, interval):
    slow_weight = Fraction(1, 65536)
    threshold = Fraction(3, 4)
    check_times = (0, 1, 2, 3, 4, late_time)
    times = sorted(set(check_times) | {time + 1 for time in check_times})
    mixed = {
        time: (1 - slow_weight) * fast**time + slow_weight * slow(time)
        for time in times
    }
    ratios = {time: mixed[time + 1] / mixed[time] for time in check_times}
    assert mixed[0] == 1 and fast < threshold, "normalized probe and clean control"
    for time in range(6):
        assert abs(mixed[time] - fast**time) <= slow_weight, "early correlation"
    for time in range(5):
        assert abs(ratios[time] - fast) < Fraction(1, 200), "early ratio"
        assert ratios[time] < threshold, "early threshold"
    lower, upper = interval
    late = ratios[late_time]
    assert threshold < Fraction(lower, 1000) < late < Fraction(upper, 1000), (
        "the early threshold must fail late, within the reported interval"
    )
    print(f"{label}: early checks pass, late t={late_time} ratio in "
          f"({lower}/1000, {upper}/1000), above 3/4.")


def main():
    n = 8
    check_probe(
        "transfer tower n=8",
        eigenvalue(n, 1) ** n,
        lambda time: signal(n, n * time) / (1 - Fraction(1, 2**n)),
        32,
        (849, 850),
    )

    for size in (65, 129, 257):
        returns = ring_returns(size, 17)
        assert returns == [walk_return(time) for time in range(18)], "no wrap"
        centered = [(value - Fraction(1, size)) / (1 - Fraction(1, size))
                    for value in returns]
        check_probe(f"ring L={size}", Fraction(1, 4), centered.__getitem__, 16,
                    {65: (966, 967), 129: (968, 969), 257: (969, 970)}[size])

    assert walk_return(17) / walk_return(16) == Fraction(33, 34)
    check_probe("infinite walk", Fraction(1, 4), walk_return, 16, (970, 971))


if __name__ == "__main__":
    main()
