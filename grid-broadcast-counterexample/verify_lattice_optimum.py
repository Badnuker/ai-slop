"""Check lattice indices and the demand-five obstruction by finite enumeration."""

from verify_broadcast import best_index


def bonus(demand):
    return max(
        h * k
        for h in range(demand % 2, demand + 1, 2)
        for k in range(demand % 2, demand - h + 1, 2)
    )


def distance(first, second):
    return abs(first[0] - second[0]) + abs(first[1] - second[1])


def admits_perfect_patch(t):
    center = (0, 0)
    a = t - 5
    points = [(a, 0), (a + 1, 0), (a, 1), (a, -1), (a + 1, 1), (a + 1, -1)]
    separation = 2 * t - 5

    def capped(tower, point):
        return min(5, max(0, t - distance(tower, point)))

    remaining = tuple(5 - capped(center, point) for point in points)
    candidates = [[] for _ in points]
    for x in range(a - t + 1, a + t + 1):
        for y in range(-t, t + 1):
            tower = (x, y)
            if distance(tower, center) < separation:
                continue
            signal = tuple(capped(tower, point) for point in points)
            if all(value <= need for value, need in zip(signal, remaining)):
                for index, value in enumerate(signal):
                    if value:
                        candidates[index].append((tower, signal))

    def can_fill(need, placed):
        unfilled = [index for index, value in enumerate(need) if value]
        if not unfilled:
            return True
        index = min(unfilled, key=lambda i: len(candidates[i]))
        for tower, signal in candidates[index]:
            if not all(distance(tower, old) >= separation for old in placed):
                continue
            next_need = tuple(left - value for left, value in zip(need, signal))
            if min(next_need) >= 0 and can_fill(next_need, placed + (tower,)):
                return True
        return False

    return can_fill(remaining, ())


def main():
    for strength, demand in [(5, 4), (6, 5), (7, 6), (8, 7), (9, 8), (10, 9), (11, 10)]:
        expected = ((2 * strength - demand) ** 2 + bonus(demand)) // 2
        found = best_index(strength, demand, standard=False)
        if found != expected:
            raise AssertionError(f"({strength},{demand}): index {found}, formula {expected}")
        print(f"({strength},{demand}): exact best lattice index {found}")
    for strength in (6, 7, 10, 16):
        if admits_perfect_patch(strength):
            raise AssertionError(f"Found a zero-excess patch at ({strength},5)")
        print(f"({strength},5): separated towers cannot fill a zero-excess patch")


if __name__ == "__main__":
    main()
