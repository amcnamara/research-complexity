"""Endpoint and permutation checks for extensions.md and processing.md."""
from itertools import permutations
from math import comb, factorial, perm
from controls import facts, positions


def endpoint(n):
    m = n // 2
    h, base = n - m, (m - 1)**2
    low = m * m + h
    block = positions(m)
    yes = block | {(i, i) for i in range(m, n)}
    assert facts(n, yes) == (base, True, True) and len(yes) == low
    count = 0
    family = {}
    for iso in (True, False):
        start = block | {(0, j) for j in range(m, n)}
        start |= {(i, 0) for i in range(m + iso, n)}
        if iso:
            full = {(i, j) for i, j in positions(n) if i != m}
        else:
            full = {(i, j) for i, j in positions(n) if i not in (m, m+1) or j == 0}
        assert start <= full and len(start) == m * m + 2 * h - iso
        family[iso] = start, sorted(full - start)

    for span in range((n - 1)**2 - base + 1):
        upper = m * m + 2 * h + span
        neg = [min(upper, n * (n - 2) + 2), min(upper - 1, n * (n - 1))]
        for iso in (True, False):
            start, extras = family[iso]
            graph = start | set(extras[:span])
            d, even, pm = facts(n, graph)
            assert base <= d <= base + span
            assert len(graph) == neg[iso] >= low and not pm and even != iso
        if upper <= n * (n - 2) + 2:
            assert max(neg) - low == h + span and neg[True] - low == h - 1 + span
        count += 1
    return count


def capacities(n):
    m = n // 2
    h = n - m
    low = m * m + h
    assert 2 * n - 1 <= low
    for j in range(1, n + 1):
        assert n * n - j * (n + 1 - j) >= low
        if 1 < j < n:
            assert j * (n + 1 - j) >= 2 * n - 2
    for x in range(h + 1):
        for y in range(h + 1):
            assert (m + x) * (m + y) + (h - x) * (h - y) >= low
    for i in range(n + 1):
        for j in range(n + 1 - i):
            if i + j:
                assert n * (i + j) - 2 * i * j >= n


def groups(h):
    count = 0
    for width in range(1, h + 1):
        t = (h + width - 1) // width
        blocks = [range(i, h, width) for i in range(width)]
        assert max(map(len, blocks)) == t
        signatures = set()
        for pi in permutations(range(h)):
            matching = {(i, j) for i, j in enumerate(pi)}
            reads = [{(i, pi[i]) for i in rows} for rows in blocks]
            assert set.union(*reads) == matching
            signatures.add(frozenset(reads[0]))
            count += 1
        assert len(signatures) == perm(h, t)
        assert len(signatures) * factorial(h - t) == factorial(h)
        assert width * comb(h * t, t) >= perm(h, t)
    return count


if __name__ == "__main__":
    assert __debug__, "Run with assertions enabled"
    print("Extremal bands on sides 6 to 10", sum(endpoint(n) for n in range(6, 11)))
    for n in range(6, 101):
        capacities(n)
    print("Cut and completion inequalities passed through side 100")
    print("Permutation and group counts, exterior sides 3 to 7",
          sum(groups(h) for h in range(3, 8)))
