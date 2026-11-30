"""Cycle 5. Test a common late-time attenuation factor by exact fractions."""

from fractions import Fraction

from continuum_window import signal
from transfer_gap import eigenvalue


def block_ratio(n, physical_time):
    steps = n * physical_time
    return signal(n, steps + n) / signal(n, steps)


def check(condition, description):
    if not condition:
        raise AssertionError(description)


def main():
    threshold = Fraction(3, 4)
    times = (0, 8, 16, 32)
    for n in (4, 8, 16):
        fast = eigenvalue(n, 1) ** n
        ratios = [block_ratio(n, time) for time in times]
        check(0 < fast < Fraction(1, 2), "fast mode must pass")
        check(0 < ratios[0] < threshold < ratios[-1] < 1,
              "fixed-probe early pass and late failure")
        check(all(earlier < later for earlier, later in zip(ratios, ratios[1:])),
              "sampled ratios should increase towards the slowest mode")
        terminal = eigenvalue(n, n) ** n
        check(ratios[-1] < terminal < 1, "sampled ratio below terminal ratio")
        check(terminal >= 1 - Fraction(1, n), "terminal ratio tends to one")
        if n == 16:
            check(Fraction(869, 1000) <= ratios[-1] < Fraction(870, 1000),
                  "published exact interval for the late ratio")
        cells = [ratio * 1000 // 1 for ratio in ratios]
        print(f"n={n}: floors of 1000 times the block ratios at {times} are {cells}.")
    print("Fast controls passed. All three fixed probes violated the proposed late threshold.")


if __name__ == "__main__":
    main()
