"""Cycle 9. Test bounded absolute precision against an exact Gram comparison."""

from fractions import Fraction


def moments(fast, second, weight, last_time):
    return [(1 - weight) * fast**t + weight * second**t
            for t in range(last_time + 1)]


def gram_margin(data, factor):
    return [factor * now - following for now, following in zip(data[:3], data[1:4])]


def determinant(symmetric_entries):
    upper_left, off_diagonal, lower_right = symmetric_entries
    return upper_left * lower_right - off_diagonal**2


def quadratic(symmetric_entries, x, y):
    upper_left, off_diagonal, lower_right = symmetric_entries
    return x**2 * upper_left + 2 * x * y * off_diagonal + y**2 * lower_right


def main():
    fast, gapped, q = Fraction(1, 4), Fraction(1, 2), Fraction(3, 4)
    for n in (8, 32, 128, 512):
        slow = 1 - Fraction(1, n)
        weight = Fraction(1, n**2)
        with_slow = moments(fast, slow, weight, 7)
        with_gap = moments(fast, gapped, weight, 7)

        # Each shifted pair gives three independent symmetric Gram entries.
        entry_errors = [abs(with_slow[t + i] - with_gap[t + i])
                        for t in range(6) for i in range(3)]
        assert max(entry_errors) <= weight, "entrywise finite-window comparison"
        assert (max(entry_errors) < Fraction(1, 1000)) == (n >= 32)

        gram_determinant = determinant(with_slow[:3])
        assert gram_determinant == weight * (1 - weight) * (slow - fast)**2 > 0
        assert determinant(with_gap[:3]) > 0
        slow_margin = gram_margin(with_slow, q)
        clean_margin = gram_margin(with_gap, q)
        assert min(slow_margin[0], slow_margin[2]) > 0, "both diagonals pass"
        assert clean_margin[0] > 0 and determinant(clean_margin) > 0
        assert determinant(slow_margin) == (q - fast) * (q - slow) * gram_determinant < 0

        signal = quadratic(with_slow[:3], -fast, 1)
        next_signal = quadratic(with_slow[1:4], -fast, 1)
        assert signal == weight * (slow - fast)**2 > 0
        assert next_signal / signal == slow > q
        assert next_signal - q * signal < weight, "absolute slack hides the violation"
        print(f"n={n}: max entry error {'<' if n >= 32 else '>'} 1/1000; "
              f"exact isolated ratio {slow}; matched gapped matrix passes.")
        if n == 32:
            assert determinant(slow_margin) == -Fraction(3788169, 68719476736)
            print(f"n=32 mixed test determinant: {determinant(slow_margin)}.")


if __name__ == "__main__":
    main()
