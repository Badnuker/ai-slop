"""Exact finite checks for the counting note. Python standard library only."""
from collections import Counter
from itertools import combinations, product


# First 20 terms, https://oeis.org/A374495 (Shallit; extended by Branicky).
A374495 = (2, 4, 8, 16, 32, 58, 108, 190, 336, 560, 948, 1574, 2568,
           4116, 6596, 10444, 16320, 25488, 39216, 60690)


def palindromes(q, size):
    for half in product(range(q), repeat=(size + 1) // 2):
        yield half + half[:size // 2][::-1]


def by_construction(q, n):
    words = Counter()
    for m in range(1, n + 1):
        repeats, tail = divmod(n, m)
        for a in range(m):  # Exclude only the duplicate whole-palindrome endpoint.
            for p in palindromes(q, a):
                for s in palindromes(q, m - a):
                    root = p + s
                    words[root * repeats + root[:tail]] += 1
    return words


def from_definition(word):
    """Independent decision oracle; both empty-endpoint cuts are allowed."""
    for m in range(1, len(word) + 1):
        if word[m:] != word[:-m]:
            continue
        for a in range(m + 1):
            p, s = word[:a], word[a:m]
            if p == p[::-1] and s == s[::-1]:
                return True
    return False


def check_counts(q, stop, oracle_stop):
    expected_witnesses = 0
    for n in range(1, stop + 1):
        h = n // 2
        expected_witnesses += (n * q**(h + 1) if n % 2 else h * (q + 1) * q**h)
        words = by_construction(q, n)
        assert sum(words.values()) == expected_witnesses, (q, n, 'witness sum')
        if q == 2:
            assert len(words) == A374495[n - 1], (n, 'OEIS')
        if n >= 3:
            assert all(words[p] >= 2 for p in palindromes(q, n)), (q, n, 'tightness')
        if n <= oracle_stop:
            for word in product(range(q), repeat=n):
                assert (word in words) == from_definition(word), (q, word)
    print(f'q={q}: lengths 1..{stop}; final distinct={len(words)}, '
          f'witnesses={expected_witnesses}; direct oracle through n={oracle_stop}')


def components(vertices, *matchings):
    """Count freely colorable components of the uncontracted equality graph."""
    parent = list(range(vertices))

    def find(i):
        while i != parent[i]:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    count = vertices
    for matching in matchings:
        for i, j in enumerate(matching):
            if i < j:
                x, y = find(i), find(j)
                if x != y:
                    parent[x] = y
                    count -= 1
    return count


def check_rank(limit):
    witnesses = []
    for m in range(1, limit + 1):
        for a in range(m):
            r = tuple((a - 1 - i) % m for i in range(m))
            witnesses.append((m, a, r, {a - 1, a + m - 1}, components(m, r)))
    pairs = 0
    for (t, b, s, lines_s, _), (m, a, r, lines_r, free) in combinations(witnesses, 2):
        mismatch = sum(x != y for x, y in zip(r, s))
        common = len(lines_r & lines_s)
        assert common < 2, (m, a, t, b)
        assert mismatch >= (min(b, t - b) if common else t), (m, a, t, b)
        lost = free - components(m, r, s)
        assert 4 * lost >= mismatch - 2, (m, a, t, b, lost, mismatch)
        pairs += 1
    print(f'root lengths through {limit}: {pairs} distinct witness pairs passed')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O: this verifier uses assertions.')
    check_counts(2, 20, 12)
    check_counts(3, 9, 8)
    check_rank(25)
