"""Check OEIS A382316 coefficients and rational enclosures of its examples."""

import argparse
from fractions import Fraction
from functools import lru_cache
import json
from pathlib import Path


def coupled_coefficients(length):
    f_coeffs, g_coeffs = [1], [1]
    for degree in range(1, length):
        g_coeffs.append(int(degree == 1) + sum(
            f_coeffs[(degree - 3 * index) // 2] * g_coeffs[index]
            for index in range(degree // 3 + 1) if (degree - 3 * index) % 2 == 0
        ))
        f_coeffs.append(sum(
            f_coeffs[index] * g_coeffs[degree - 2 * index]
            for index in range(degree // 2 + 1)
        ))
    return f_coeffs


def cleared_coefficients(length):
    f_coeffs, square_coeffs = [1], [1]
    for degree in range(1, length):
        if degree % 2 == 0:
            half = degree // 2
            square_coeffs.append(sum(f_coeffs[index] * f_coeffs[half - index]
                                     for index in range(half + 1)))
        shifted = sum(
            f_coeffs[(degree - 1 - 6 * index) // 2] * f_coeffs[index]
            for index in range((degree - 1) // 6 + 1) if (degree - 1) % 2 == 0
        )
        cubic = sum(
            square_coeffs[(degree - 3 * index) // 2] * f_coeffs[index]
            for index in range(degree // 3 + 1) if (degree - 3 * index) % 2 == 0
        )
        correction = sum(f_coeffs[degree - 6 * index] * f_coeffs[index]
                         for index in range(1, degree // 6 + 1))
        f_coeffs.append(shifted + cubic - correction)
    return f_coeffs


RADIUS = Fraction(7, 8)
SCALE = 10**85


@lru_cache(maxsize=None)
def upper_bounds(exponent):
    argument = RADIUS**exponent
    if argument <= Fraction(1, 8):
        return 1 + 4 * argument, 1 + 2 * argument
    f_square, _ = upper_bounds(2 * exponent)
    _, g_cube = upper_bounds(3 * exponent)
    g_bound = argument + f_square * g_cube
    return f_square * g_bound, g_bound


def enclosure(coefficients, argument):
    assert abs(argument) < RADIUS
    lower, upper = 0, 0
    numerator, denominator = argument.as_integer_ratio()
    for coefficient in reversed([0, *coefficients]):
        first, second = sorted((numerator * lower, numerator * upper))
        lower = SCALE * coefficient + first // denominator
        upper = SCALE * coefficient - (-second // denominator)
    bound, _ = upper_bounds(1)
    tail = (abs(argument) / RADIUS)**(len(coefficients) + 1) * RADIUS * bound
    return Fraction(lower, SCALE) - tail, Fraction(upper, SCALE) + tail


def prefix_interval(decimal):
    prefix = Fraction(decimal)
    unit = Fraction(1, 10**len(decimal.split('.')[1]))
    return (prefix - unit, prefix) if prefix < 0 else (prefix, prefix + unit)


def verify_examples(coefficients, examples):
    for target, decimal in examples['roots']:
        left, right = prefix_interval(decimal)
        lo_left, hi_left = enclosure(coefficients, left)
        lo_right, hi_right = enclosure(coefficients, right)
        if not (hi_left < target < lo_right or hi_right < target < lo_left):
            raise SystemExit(f'Could not bracket A(t)={target} in ({left}, {right}).')
    for argument, decimal in examples['values']:
        low, high = prefix_interval(decimal)
        lower, upper = enclosure(coefficients, Fraction(argument))
        if not low < lower <= upper < high:
            raise SystemExit(f'Could not certify the decimal prefix of A({argument}).')
    print(f"OEIS A382316 specific values: {len(examples['roots'])} root brackets and "
          f"{len(examples['values'])} evaluation intervals are certified.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("table", type=Path, help="OEIS b382316.txt")
    args = parser.parse_args()
    length = 1030
    rows = [tuple(map(int, line.split("#", 1)[0].split()))
            for line in args.table.read_text().splitlines() if line.split("#", 1)[0].strip()]
    if [index for index, _ in rows] != list(range(1, length + 1)):
        raise SystemExit("Expected one row for each index 1 through 1030.")
    coefficients = coupled_coefficients(length)
    for (index, tabulated), coupled, cleared in zip(rows, coefficients, cleared_coefficients(length), strict=True):
        if not (coupled == cleared == tabulated > 0):
            raise SystemExit(f"Coefficient mismatch or nonpositivity at n={index}.")
    print("OEIS A382316, n=1..1030: the coupled recursion, the denominator-cleared "
          "recursion, and all tabulated coefficients agree exactly and are positive.")
    verify_examples(coefficients, json.loads(Path(__file__).with_name('examples.json').read_text()))


if __name__ == "__main__":
    main()
