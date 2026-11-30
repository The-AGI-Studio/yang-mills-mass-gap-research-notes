"""Cycle 12. Exact covariance comparisons at integer block separations."""

from fractions import Fraction

from local_walk import walk_return


def mixture(reference, comparison, weight):
    return (1 - weight) * reference + weight * comparison


def main():
    reference = Fraction(1, 4)
    weight = Fraction(1, 4096)
    crossings = []
    for blocks in range(33):
        baseline = reference**blocks
        faster = mixture(baseline, Fraction(1, 8) ** blocks, weight)
        weaker = mixture(baseline, Fraction(1, 2) ** blocks, weight)
        slow = mixture(baseline, Fraction(7, 8) ** blocks, weight)
        walk = mixture(baseline, walk_return(blocks), weight)

        assert abs(faster - baseline) <= weight * baseline
        assert faster <= (1 + weight) * baseline
        assert abs(weaker - baseline) <= weight * Fraction(1, 2) ** blocks
        assert weaker <= (1 + weight) * Fraction(1, 2) ** blocks
        assert 0 <= slow - baseline <= weight
        assert 0 <= walk - baseline <= weight
        assert walk >= weight / (2 * blocks + 1)

        if slow > 2 * baseline:
            crossings.append(blocks)
        if blocks == 7:
            assert slow / baseline == Fraction(1347703, 524288)
            print(f"At 7 blocks the slow mixture is {slow / baseline} times the reference.")
        if blocks == 16:
            assert walk / baseline // 1 == 146749
            print("At 16 blocks the walk mixture exceeds 146749 times the reference.")

    assert crossings == list(range(7, 33)), "first failure of double the reference"
    print("All 33 separations met the absolute error cap of 1/4096.")
    print("The faster error retained the reference rate and the weaker exponential retained its own rate.")


if __name__ == "__main__":
    main()
