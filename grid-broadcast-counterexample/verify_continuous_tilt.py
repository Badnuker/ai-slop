"""Check continuous coverage on exact arrangement vertices, not a sample grid."""

from fractions import Fraction
from itertools import combinations, product


def minimum_signal(t, a, b):
    det = a * a + b * b
    # The cell is 0 <= ax+by, -bx+ay <= det. Moving Manhattan distance t
    # changes either numerator by at most at. This bounds every relevant tower.
    reach = (a * t + det - 1) // det
    indices = range(-reach, 2 + reach)
    towers = [
        (x, y)
        for i, j in product(indices, repeat=2)
        for x, y in [(a * i - b * j, b * i + a * j)]
        if max(-b - x, 0, x - a) + max(-y, 0, y - a - b) < t
    ]
    lines = {(a, b, 0), (a, b, det), (-b, a, 0), (-b, a, det)}
    for x, y in towers:
        # Absolute-value creases and boundary of the positive-signal diamond.
        lines.update(((1, 0, x), (0, 1, y)))
        for sign in (-1, 1):
            lines.update(((1, 1, x + y + sign * t), (1, -1, x - y + sign * t)))
    least = None
    for (u, v, w), (p, q, r) in combinations(lines, 2):
        cross = u * q - v * p
        if cross == 0:
            continue
        x, y = Fraction(w * q - v * r, cross), Fraction(u * r - w * p, cross)
        if 0 <= a * x + b * y <= det and 0 <= -b * x + a * y <= det:
            strength = sum(max(0, t - abs(x - tx) - abs(y - ty)) for tx, ty in towers)
            least = strength if least is None else min(least, strength)
    if least is None:
        raise AssertionError("No arrangement vertices in the fundamental cell")
    return least


def main():
    for p, q in [(1, 2), (1, 10), (1, 100), (5, 4)]:
        t, demand = 4 * q, 4 * p
        a, b = t - p, t - 3 * p
        received = minimum_signal(t, a, b)
        if received != demand or 2 * (a * a + b * b) <= (2 * t - demand) ** 2:
            raise AssertionError(f"Unexpected minimum or determinant at {p}/{q}")
        print(f"demand {p}/{q}: exact minimum {received / t}; strict density improvement")


if __name__ == "__main__":
    main()
