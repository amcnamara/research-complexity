"""Finite checks for the adaptive subgraph review. No third-party dependencies."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, permutations, product
from math import comb, factorial


def subsets(bits):
    current = bits
    while True:
        yield current
        if not current:
            return
        current = (current - 1) & bits


def edges(n, perm):
    return sum(1 << (i * n + j) for i, j in enumerate(perm))


def calls():
    n = 3
    boards = range(1 << (n * n))
    perms = {edges(n, p) for p in permutations(range(n))}
    pm = [any(x & p == p for p in perms) for x in boards]
    chosen = edges(n, range(n))
    tests = ambiguous = 0
    for w in range(n * n - n):
        def g(x):
            return x.bit_count() >= n * n - w

        def h(y, z):
            return g(y) + pm[y] + z >= 2

        for x in boards:
            assert h(x, not g(x)) == pm[x]
            if not pm[x] and g(x):
                assert (h(x, 0), h(x, 1)) == (h(chosen, 0), h(chosen, 1))
                ambiguous += 1
            # One reply fans out to every marked cell of the second board.
            ans = h(x & chosen, 1)
            y2 = chosen if ans else 0
            assert y2 & x == y2
            assert h(y2, ans) == (x & chosen == chosen)
            for y in subsets(x):
                for z in (0, 1):
                    if x in perms:
                        assert h(y, z) == (z and y == x)
                    if not pm[x]:
                        assert h(y, z) == (z and g(y))
                    tests += 1
    assert ambiguous > 0
    print(tests, "subgraph triples with threshold parameter,", ambiguous, "dense negative ties")


def rate(m):
    if m < 2:
        return Fraction(0)
    harmonic = sum(Fraction(1, j) for j in range(1, m + 1))
    return (m - harmonic) / (m * (m - 1))


def upper(x):
    # Rational overestimate of exp(x) for 0 <= x < 64.
    assert 0 <= x < 64
    return (1 - x / 64) ** -64


def masks():
    cases = 0
    for n in range(1, 5):
        if n > 2:
            assert rate(n - 1) >= rate(n)
        perms = [edges(n, p) for p in permutations(range(n))]
        factors = [upper(rate(n) * v) for v in range(n * n + 1)]
        for forbidden in range(1 << (n * n)):
            count = sum(not (p & forbidden) for p in perms)
            assert count * factors[forbidden.bit_count()] <= factorial(n)
            cases += 1
    print(cases, "fixed forbidden sets")


def reveal(n):
    # For a singleton matching (i,j), forbid the complement of the
    # transposition exchanging i and j. For a diagonal edge allow one
    # additional row. The empty witness has no forbidden cells.
    cells = set(product(range(n), repeat=2))
    masks = {}
    for i, j in cells:
        t = list(range(n))
        t[i], t[j] = j, i
        masks[i, j] = cells - set(enumerate(t))
        if i == j:
            masks[i, j] -= {((i + 1) % n, y) for y in range(n)}
    threshold = (n - 1) ** 2
    assert min(map(len, masks.values())) == threshold
    fibers = defaultdict(list)
    weak = strong = changes = 0
    for perm in permutations(range(n)):
        pairs = tuple(enumerate(perm))
        full = set(pairs)
        witnesses = [e for e in pairs if not full & masks[e]]
        weak += bool(witnesses)
        universal = len(witnesses) == n
        strong += universal
        # Equal-mass Bernoulli(1/2) row choices. Reveal only the pairs in j.
        rows_seen = area = 0
        for bitset in range(1 << n):
            j = tuple(e for e in pairs if bitset >> e[0] & 1)
            rows, cols = {r for r, _ in j}, {c for _, c in j}

            def residual(e):
                return {(r, c) for r, c in masks[e] if r not in rows and c not in cols}

            chosen = max(j, key=lambda e: len(residual(e))) if j else None
            selected = residual(chosen) if j else set()
            avoids = not (full & selected)
            fibers[j].append((len(selected), avoids))
            if universal and pairs[0] in j:
                assert avoids
                changes += (chosen != pairs[0])
                rows_seen += 1
                area += len(selected)
        if universal:
            assert rows_seen == 2 ** (n - 1)
            assert 4 * area >= rows_seen * (threshold - 2 * n)
    for j, data in fibers.items():
        assert len(data) == factorial(n - len(j))
        assert len({v for v, _ in data}) == 1
        assert sum(ok for _, ok in data) * upper(rate(n) * data[0][0]) <= len(data)
    assert sum(map(len, fibers.values())) == factorial(n) * 2 ** n
    assert (strong, weak) == (1, 1 + comb(n, 2))
    # At side three, after revealing two pairs the remaining diagonal is free.
    assert (changes > 0) == (n >= 4)
    print("side", n, "weak", weak, "universal", strong, "fibers", len(fibers),
          "selection changes", changes)


def output_law(n):
    # Count every U, V, saturating partial matching, then unrestricted completion.
    samples = 0
    for k in range(2, n + 1):
        counts = Counter()
        for u in combinations(range(n), k):
            for v in combinations(range(n), k - 1):
                for support in permutations(u, k - 1):
                    q = dict(zip(support, v))
                    rows = sorted(set(range(n)) - set(q))
                    cols = sorted(set(range(n)) - set(v))
                    for order in permutations(cols):
                        pi = q | dict(zip(rows, order))
                        counts[tuple(map(pi.get, range(n)))] += 1
                        samples += 1
        assert len(counts) == factorial(n)
        assert set(counts.values()) == {comb(n, k) * k}
    print(samples, "completed paths at side", n)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use Python with assertions enabled.")
    calls()
    masks()
    for m in (3, 4, 5):
        reveal(m)
    output_law(6)
