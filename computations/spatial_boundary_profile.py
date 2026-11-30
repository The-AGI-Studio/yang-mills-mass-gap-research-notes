"""Measure exact individual starting-column influences in a width-eight slab."""

import argparse
from fractions import Fraction
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from plaquette_influence import influence_row
from plaquette_width import transfer
from slab_future_weights import apply, positive_targets
from width_five_transfer_decay import RATE


WIDTH = 8
TARGETS = (3, 4)
DEPTHS = (1, 2, 3, 4, 8, 12, 18)
HORIZONS = (0, 1, 2, 4, 8)
HALF = Fraction(1, 2)


def spatial_profiles():
    """Keep both central targets and apply the exact remaining-layer weight."""
    step = transfer(WIDTH, 1, 2)
    weights = [(1,) * len(step)]
    for _ in range(max(DEPTHS) + max(HORIZONS)):
        weights.append(apply(step, weights[-1]))

    rows = {}
    for horizon in HORIZONS:
        numerators = [positive_targets(weights[horizon], target) for target in TARGETS]
        for depth in range(1, max(DEPTHS) + 1):
            numerators = [apply(step, vector) for vector in numerators]
            if depth in DEPTHS:
                for target, vector in zip(TARGETS, numerators):
                    probabilities = tuple(
                        Fraction(n, z) for n, z in zip(vector, weights[depth + horizon])
                    )
                    rows[horizon, depth, target] = influence_row(probabilities, WIDTH)
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--require-relative-half-profile", action="store_true")
    args = parser.parse_args()

    rows = spatial_profiles()
    assert len(rows) == 70
    for horizon in HORIZONS:
        for depth in DEPTHS:
            assert rows[horizon, depth, 3] == rows[horizon, depth, 4][::-1]

    normalized = {}
    for (horizon, depth, target), row in rows.items():
        q_power = RATE ** depth
        for source, value in enumerate(row):
            assert 0 < value < q_power * HALF ** abs(source - target)
        normalized[horizon, depth, target] = sum(row) / q_power
        assert normalized[horizon, depth, target] < Fraction(6, 5)
    assert max(normalized.values()) == normalized[0, 1, 3]
    assert rows[0, 18, 3] != rows[8, 18, 3]
    print("70 profiles and 560 positive starting-column contributions. Both central targets agree by reflection.")
    print("All 560 entries are below q^depth times (1/2)^distance, and all 70 totals are below (6/5)q^depth.")
    print(f"Largest total divided by q^depth: {float(normalized[0, 1, 3]):.9f}, at depth 1 with no later layers.")

    for horizon in HORIZONS:
        for depth in DEPTHS:
            row = rows[horizon, depth, 3]
            share = sum(value for source, value in enumerate(row) if abs(source - 3) >= 2) / sum(row)
            values = ", ".join(f"{float(value / RATE ** depth):.9f}" for value in row)
            print(f"h={horizon}, d={depth:2}: {values}; "
                  f"total={float(normalized[horizon, depth, 3]):.9f}, far share={float(share):.9f}")

    example = rows[8, 12, 3]
    relative = example[4] / example[3]
    assert HALF < relative < Fraction(3, 5)
    print(f"At d=12 and h=8, column 5 contributes {float(relative):.9f} times column 4.")
    if args.require_relative_half_profile:
        raise SystemExit("The relative half-profile fails at depth 12 with eight later layers.")


if __name__ == "__main__":
    main()
