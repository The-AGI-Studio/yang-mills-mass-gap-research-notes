"""Check finite width evidence and a control for joint-coupling criteria."""

import argparse
from fractions import Fraction

from direct_boundary_influence import layer_influences
from width_five_transfer_decay import RATE


def shallow_evidence():
    records = [
        (max(row) / RATE ** depth, width, depth)
        for width in range(1, 8)
        for depth, row in enumerate(layer_influences(width, 1, 2), start=1)
    ]
    largest, width, depth = max(records)
    assert len(records) == 28 and (width, depth) == (7, 1)
    assert Fraction(11327, 10000) < largest < Fraction(6, 5)
    print(f"28 four-layer width-depth cases. Largest normalized influence "
          f"{float(largest):.9f} at width {width}, depth {depth}.")


def parity_control():
    # State order is 00, 01, 10, 11. Match common mass, then move one bit.
    states = range(4)
    p = tuple(Fraction(n, 8) for n in (3, 1, 1, 3))
    q = tuple(Fraction(n, 8) for n in (1, 3, 3, 1))
    assert all(sum(row[state] for state in states if state & (1 << bit)) == Fraction(1, 2)
               for row in (p, q) for bit in range(2))
    parity_change = p[0] + p[3] - q[0] - q[3]
    assert parity_change == Fraction(1, 2)
    coupling = {(state, state): Fraction(1, 8) for state in states}
    coupling[0, 1] = coupling[3, 2] = Fraction(1, 4)
    assert tuple(sum(m for (i, _), m in coupling.items() if i == s) for s in states) == p
    assert tuple(sum(m for (_, j), m in coupling.items() if j == s) for s in states) == q
    mismatch = sum(m for (i, j), m in coupling.items() if i != j)
    assert mismatch == parity_change
    print("Both single-site marginals agree. The even-parity probability changes "
          "by 1/2, and the displayed coupling disagrees with probability 1/2.")
    return parity_change


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--require-marginals-to-suffice", action="store_true")
    args = parser.parse_args()
    shallow_evidence()
    parity_change = parity_control()
    if args.require_marginals_to_suffice and parity_change:
        raise SystemExit("Equal single-site marginals fail to control the parity observable.")


if __name__ == "__main__":
    main()
