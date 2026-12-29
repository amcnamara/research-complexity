"""Check cheap bipartite additions and arithmetic of the inequality budgets."""

from collections import Counter
from itertools import product
from math import isqrt

from control import fibers


def pyramid(a, k):
    """Perfect matchings for one pyramid, with a labels plus zero per step."""
    # Left and right copies of internal nodes. Only a source output and sink input.
    edges = {(0, 1): (0,)}
    size = 2

    def pair():
        nonlocal size
        u = size
        size += 2
        edges[u, u + 1] = ()
        return u

    tail = 0
    for i in range(k):
        head = pair() if i + 1 < k else 0
        for j in range(a + 1):
            mid = pair()
            edges[tail, mid + 1] = (i * a + j,) if j else ()
            edges[head + 1, mid] = ()
        tail = head
    internals = k - 1 + k * (a + 1)
    assert size == 2 + 2 * internals
    assert len(edges) == 1 + 2 * k * (a + 1) + internals
    assert sorted(i for labels in edges.values() for i in labels) == list(
        range(1 + k * a)
    )
    return range(1 + k * a), [], size, edges


def exposures(a, k):
    actual = fibers(pyramid(a, k))
    apex = (1,) + (0,) * (a * k)
    base = [
        (0, *(int(c == j) for c in choices for j in range(1, a + 1)))
        for choices in product(range(a + 1), repeat=k)
    ]
    assert actual == Counter([apex, *base])
    for u in base:
        s = sum(u)
        if not s:
            continue
        # All scores scaled by s, hence exact. Only the apex and u should tie.
        price = (s, *(1 if x else -s for x in u[1:]))
        score = {v: sum(x * y for x, y in zip(v, price, strict=True)) for v in actual}
        assert max(score.values()) == s
        assert {v for v, w in score.items() if w == s} == {apex, u}
    print(f"{a=} {k=}: {actual.total()} matchings, {len(base) - 1} two-way ties")


def budget(m, d):
    a = max((d + m - 1) // m, isqrt(d) // m.bit_length())
    k = isqrt(d // (a + 2))
    rows = k * k
    assert a < m and rows <= m
    assert rows * (a + 1) + k <= d
    return a, k


def coarse_bound(m, d):
    # Exact integer weakening of (2). No graph, score or search at this size.
    a, k = budget(m, d)
    n = 16 * m * m
    L = m * m
    t = k - (L.bit_length() - 1)
    assert t > 0 and k >= 2
    upper = (
        L.bit_length()
        + k
        + t * (2 * (2 * n + 1).bit_length() + (4 * k * a).bit_length())
    )
    h = k * t * a - (a + 1) * upper - t
    assert 0 < h <= k * k * a <= d
    print(f"Arithmetic only: {m=} {d=} {a=} {k=} rank at least {h}")


if __name__ == "__main__":
    for a, k in ((1, 2), (3, 2), (3, 3), (4, 3), (7, 2)):
        exposures(a, k)
    for m in range(4, 101, 4):
        for d in range(1, m * (m - 1) + 1):
            budget(m, d)
    for power in (20, 26):
        m = 2**power
        coarse_bound(m, m * (m - 1))
