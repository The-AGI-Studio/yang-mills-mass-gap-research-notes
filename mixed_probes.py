"""Cycle 8. Exact diagonal and mixed checks for two centered probes."""

from fractions import Fraction


def correlation(fast, slow, time):
    fast_term = Fraction(15, 16) * fast**time
    slow_term = Fraction(1, 16) * slow**time
    return fast_term + slow_term, fast_term - slow_term


def main():
    fast, slow, q = Fraction(1, 4), Fraction(7, 8), Fraction(3, 4)
    diagonal_zero, off_zero = correlation(fast, slow, 0)
    diagonal_one, off_one = correlation(fast, slow, 1)
    assert (diagonal_zero, off_zero) == (1, Fraction(7, 8))
    assert (diagonal_one, off_one) == (Fraction(37, 128), Fraction(23, 128))
    assert diagonal_one < q * diagonal_zero, "both labeled probes pass"

    diagonal_margin = q * diagonal_zero - diagonal_one
    off_margin = q * off_zero - off_one
    assert (diagonal_margin, off_margin) == (Fraction(59, 128), Fraction(61, 128))
    determinant = diagonal_margin**2 - off_margin**2
    assert determinant == -Fraction(15, 1024), "the full comparison fails"

    difference_ratio = (diagonal_one - off_one) / (diagonal_zero - off_zero)
    sum_ratio = (diagonal_one + off_one) / (diagonal_zero + off_zero)
    assert difference_ratio == slow > q > sum_ratio == fast
    assert 2 * (diagonal_margin - off_margin) == -Fraction(1, 32)

    # Set both transfer factors to the same value as the original diagonal ratio.
    matched = diagonal_one / diagonal_zero
    clean_diagonal, clean_off = correlation(matched, matched, 1)
    assert clean_diagonal == diagonal_one and clean_off != off_one
    clean_off_margin = q * off_zero - clean_off
    assert diagonal_margin > abs(clean_off_margin), "matched matrix passes"

    print(f"Each diagonal: {diagonal_one}. Sum: {sum_ratio}. Difference: {difference_ratio}.")
    print(f"Threshold {q}: both diagonals pass, but the mixed determinant is {determinant}.")
    print("Matched diagonal control: full matrix passes.")


if __name__ == "__main__":
    main()
