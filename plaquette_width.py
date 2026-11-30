"""Cycle 34. Exact local and whole-section influence as slab width grows."""

import argparse
from fractions import Fraction
from itertools import combinations, product
from math import prod

from slab_tuning import covariance
from wide_slab_tuning import transfer_power as width_two_power
from width_three_blocks import multiply, transfer as width_three_transfer


def section_weights(width, p, q):
    return tuple((q + p)**(width - s.bit_count()) * (q - p)**s.bit_count() for s in range(2**width))


def transfer(width, p, q, *, independent=False):
    states = tuple(range(2**width))
    if independent:
        single = transfer(1, p, q)
        return tuple(tuple(prod(single[(s >> k) & 1][(t >> k) & 1] for k in range(width))
                           for t in states) for s in states)

    sides = 3 * width + 1
    coefficients = []
    for chosen in states:
        perimeter = 4 * chosen.bit_count() - 2 * (chosen & (chosen >> 1)).bit_count()
        coefficients.append(p**perimeter * q**(sides - perimeter))
    kernel = tuple(sum(-coefficient if (selected & difference).bit_count() % 2 else coefficient
                       for selected, coefficient in enumerate(coefficients)) for difference in states)
    weights = section_weights(width, p, q)
    assert all(value > 0 for value in kernel)
    return tuple(tuple(kernel[s ^ t] * weights[t] for t in states) for s in states)


def measure(matrix, initial_weights, center_mask):
    totals = tuple(map(sum, matrix))
    local_probabilities = tuple(Fraction(sum(value for t, value in enumerate(row) if not t & center_mask), total)
                                for row, total in zip(matrix, totals))
    local = max(local_probabilities) - min(local_probabilities)

    whole = Fraction(0)
    for (row, left_total), (other, right_total) in combinations(zip(matrix, totals), 2):
        distance = Fraction(sum(abs(a * right_total - b * left_total) for a, b in zip(row, other)),
                            2 * left_total * right_total)
        whole = max(whole, distance)

    joint = [[0, 0], [0, 0]]
    for s, (left_weight, row) in enumerate(zip(initial_weights, matrix)):
        for t, value in enumerate(row):
            joint[bool(s & center_mask)][bool(t & center_mask)] += left_weight * value
    free_covariance = covariance(joint)
    assert 0 <= local <= whole <= 1 and abs(free_covariance) <= local
    return local, whole, free_covariance


def sweep(couplings, distances, *, independent=False):
    measurements = {}
    for p, q in couplings:
        for width in range(1, 6):
            step = transfer(width, p, q, independent=independent)
            initial = section_weights(width, p, q)
            column = (width - 1) // 2
            center_mask = 1 << (width - 1 - column)
            matrix = step
            for distance in range(1, max(distances) + 1):
                if distance in distances:
                    measurements[p, q, width, distance] = measure(matrix, initial, center_mask)
                if distance < max(distances):
                    matrix = multiply(matrix, step)
    return measurements


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--expect-unchanged-local', action='store_true')
    args = parser.parse_args()
    couplings = ((1, 4), (1, 2), (7, 8), (31, 32), (127, 128))
    distances = (1, 2, 3, 6)
    for p, q in couplings:
        assert transfer(2, p, q) == width_two_power(p, q, 1)
        assert transfer(3, p, q) == width_three_transfer(p, q)
    coupled = sweep(couplings, distances)
    product_control = sweep(couplings, distances, independent=True)
    for p, q in couplings:
        for width, distance in product(range(1, 6), distances):
            local, _, free_covariance = product_control[p, q, width, distance]
            baseline_local, _, baseline_covariance = product_control[p, q, 1, distance]
            assert local == baseline_local and free_covariance == baseline_covariance
    print('One hundred exact cases checked per model. Ten coupled transfer matrices matched earlier cycles.')

    width_one = coupled[1, 2, 1, 1][0]
    width_three = coupled[1, 2, 3, 1][0]
    width_five, whole_five, free_five = coupled[1, 2, 5, 1]
    assert width_one == Fraction(16, 341) and width_three == Fraction(3267, 58483)
    assert width_one < width_three < width_five < whole_five
    if args.expect_unchanged_local:
        assert width_three <= width_one, 'coupled width-three local influence exceeds width one'
    print(f'At one layer, coupled local influence at widths one, three, five: {width_one}, {width_three}, {width_five}.')
    print(f'At width five and one layer: whole-section influence {float(whole_five):.12g}, '
          f'free-end covariance {float(free_five):.12g}.')

    second_one = coupled[1, 2, 1, 2][0]
    second_three = coupled[1, 2, 3, 2][0]
    assert second_one == Fraction(192, 90037) and second_three == Fraction(1817323, 628544427)
    retain_one, retain_three = second_one / width_one, second_three / width_three
    assert retain_one < retain_three
    print(f'Two-over-one-layer local retention: width one {float(retain_one):.12g}, '
          f'width three {float(retain_three):.12g}.')

    event_difference = Fraction(17, 22)**3 - Fraction(45, 62)**3
    assert width_one < event_difference <= product_control[1, 2, 3, 1][1]
    whole_product = product_control[1, 2, 5, 1][1]
    assert whole_product > event_difference
    print(f'Independent strips keep the local value {width_one}. The width-three all-plus event gives '
          f'{event_difference}; width-five whole-section influence is {float(whole_product):.12g}.')


if __name__ == '__main__':
    main()
