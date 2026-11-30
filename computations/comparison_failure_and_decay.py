"""Recompute three exact numbers behind the comparison-versus-decay example."""

import argparse
from fractions import Fraction

from direct_boundary_influence import layer_influences
from slab_width_blocks import compare
from slab_width_obstruction import quotients


FIXED_WEIGHTS = (10, 9, 3, 15, 17, 8, 13, 19, 11, 6, 11, 8)
FIXED_LOWER = Fraction(24595916, 24542067)
FIRST_LAYER = Fraction(
    1874856074004653247007766214517295456562238397136486408998799728,
    27756609845816886442732306913099485895614430907095552043408110379,
)
FOURTH_LAYER = Fraction(
    257937752959277895834582916666414119571032708253640738829474,
    20261199362154678720196427763054701624362350506710001510531059877,
)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--require-terminal-floor", action="store_true")
    args = parser.parse_args()

    fixed_ratios = []
    for section in range(1 << 5):
        _, matrix, pairs = compare(5, 2, starting_section=section)
        assert pairs == 590
        fixed_ratios.append(min(quotients(matrix, FIXED_WEIGHTS)))
    assert all(ratio == FIXED_LOWER for ratio in fixed_ratios)

    rows = layer_influences(5, 1, 2)
    maxima = tuple(max(row) for row in rows)
    assert maxima[0] == FIRST_LAYER
    assert maxima[3] == FOURTH_LAYER

    assert FIXED_LOWER > 1
    assert FIRST_LAYER > Fraction(1, 15)
    assert FOURTH_LAYER < Fraction(1, 75_000)
    assert FOURTH_LAYER < FIRST_LAYER / 5_000

    print(f"Fixed-start matrix certificate: {FIXED_LOWER} ({float(FIXED_LOWER):.9f})")
    print(f"First-layer direct influence: {FIRST_LAYER} ({float(FIRST_LAYER):.12f})")
    print(f"Fourth-layer direct influence: {FOURTH_LAYER} ({float(FOURTH_LAYER):.12f})")
    print("Hand bounds: certificate > 1, first layer > 1/15, fourth layer < 1/75000.")
    print("Therefore the fourth-layer value is less than 1/5000 of the first-layer value.")

    if args.require_terminal_floor and FOURTH_LAYER < FIRST_LAYER / 5_000:
        raise SystemExit("The fourth-layer influence is below the planted 1/5000 floor.")


if __name__ == "__main__":
    main()
