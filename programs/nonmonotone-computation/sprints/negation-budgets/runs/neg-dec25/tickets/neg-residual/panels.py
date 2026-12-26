"""Literal faces in two overlapping bipartite matrices. Run with Python 3.12+."""
from collections import Counter
from functools import cache
from itertools import combinations, permutations, product

counts = Counter()


def square(rows, cols):
    return frozenset(product(rows, cols))


@cache
def permutations_on(rows, cols):
    assert len(rows) == len(cols)
    return tuple(frozenset(zip(rows, p)) for p in permutations(cols))


def perfect(rows, cols, edges):
    return any(p <= edges for p in permutations_on(rows, cols))


def subsets(edges):
    edges = sorted(edges)
    for mask in range(1 << len(edges)):
        yield frozenset(e for i, e in enumerate(edges) if mask >> i & 1)


def shores(m, shared):
    return tuple(range(m)), tuple(range(shared)) + tuple(range(m, 2*m-shared))


def panels(m, t, u):
    return tuple(zip(shores(m, t), shores(m, u)))


def answers(sh, edges):
    return tuple(perfect(rows, cols, edges) for rows, cols in sh)


def majority(edges, t, u):
    return sum(2*sum((i, j) in edges for j in range(u)) > u
               for i in range(t)) * 2 > t


def upper(m, t, u):
    sh = panels(m, t, u)
    universe = square(*sh[0]) | square(*sh[1])
    shared = square(*sh[0]) & square(*sh[1])
    assert len(universe) == 2*m*m - t*u and len(shared) == t*u
    cap = m - (t+1)//2
    # Hardest endpoints for the blocker, minimizing the top and maximizing
    # the bottom over all possible exterior constants.
    for rows, cols in sh:
        for side in range(cap+1, m+1):
            for r, c in product(combinations(rows, side), combinations(cols, side)):
                free = square(r, c)
                assert majority(free, t, u) and not majority(universe-free, t, u)
                counts["forbidden squares"] += 1
    # Attain the cap for this particular blocker with real identity padding.
    names = tuple(range(m-cap, m))
    pad = frozenset((i, i) for i in range(m-cap))
    assert majority(pad, t, u) == majority(pad | square(names, names), t, u)
    if cap <= 3:
        for y in subsets(square(names, names)):
            assert any(answers(sh, pad | y)) == perfect(names, names, y)
            counts["at-cap assignments"] += 1


def installation(m, t, u, v):
    """Only upper-left corners are identified. Columns t..u-1 really coincide."""
    sh = panels(m, t, u)
    (r1, c1), (r2, c2) = sh
    a, b = tuple(range(t-v)), tuple(range(t-v, t))
    xrows, xcols = a+r1[t:], a+c1[t:]
    yrows, ycols = b+r2[t:], b+c2[t:]
    x, y = square(xrows, xcols), square(yrows, ycols)
    assert not x & y and len(x | y) == (m-v)**2 + (m-t+v)**2
    assert square(b, b) <= y
    for z in subsets(square(b, b)):
        base = x | z
        # Intersect a largest permutation with z to obtain an old maximum.
        old = max((p & z for p in permutations_on(b, b)), key=len)
        rank = len(old)
        assert any(answers(sh, base)) == (rank == v)
        counts["pivots"] += 1
        if rank == v:
            for free in subsets(x):
                edges = z | free
                assert edges <= base
                left, right = answers(sh, edges)
                assert left == perfect(xrows, xcols, free)
                assert not right or (t == m and left)
                counts["downward assignments"] += 1
            continue
        rows = tuple(i for i in yrows if all(i != j for j, _ in old))
        cols = tuple(i for i in ycols if all(i != j for _, j in old))
        # Remove one shared row and one tail column if the panels differ.
        extra = frozenset()
        # The counterfactual may add edges only between two unmatched ends.
        fill = frozenset(zip((i for i in rows if i in b), (j for j in cols if j in b)))
        assert len(fill) == v-rank and not fill & base
        if m > t:
            assert rows[0] in b and cols[-1] not in b
            extra = frozenset({(rows[0], cols[-1])})
            rows, cols = rows[1:], cols[:-1]
        fresh = square(rows, cols)
        assert not (fresh | extra) & base
        assert len(fresh) == (m-t+v-rank-int(t < m))**2
        for free in subsets(fresh):
            edges = base | extra | free
            assert edges >= base
            left, right = answers(sh, edges)
            want = perfect(rows, cols, free)
            assert right == want and (left == want if t == m else not left)
            counts["upward assignments"] += 1
            if z != old:
                counts["upward with old off-matching edges"] += 1
        # Negative control. Matching the remaining B ends can make the OR true
        # even when the new square has an empty private row.
        if m > t:
            bad = base | fill
            assert answers(sh, bad) == (True, False)
            counts["leaks without protection"] += 1


def truth_tables():
    """Check the endpoint and interval tests by actual constancy on faces."""
    for n in range(1, 5):
        words = range(1 << n)
        pairs = [(x, y) for x in words for y in words if x & y == x]
        mono = [f for f in product((0, 1), repeat=len(words))
                if all(f[x] <= f[y] for x, y in pairs)]
        for q in range(4):
            d = n // (1 << q)
            code = [x.bit_count() // (d+1) for x in words]
            assert max(code) < 1 << q
            assert max((y-x).bit_count() for x, y in pairs if code[x] == code[y]) == d
        for f in mono:
            if f[0] == f[-1]:
                continue
            for b in range(1, n+1):
                faces = [[z for z in words if x & z == x and y & z == z]
                         for x, y in pairs if (y-x).bit_count() >= b and f[x] != f[y]]
                for g in mono:
                    blocks = all(len({g[z] for z in face}) == 2 for face in faces)
                    assert blocks == all(
                        (not f[z] or z.bit_count() < b or g[z]) and
                        (f[z] or z.bit_count() > n-b or not g[z]) for z in words)
                    if all(g[z] == f[z] for z in words if b <= z.bit_count() <= n-b):
                        h = [z.bit_count() >= b and (z.bit_count() > n-b or g[z])
                             for z in words]
                        assert all(len({h[z] for z in face}) == 2 for face in faces)
                    counts["endpoint comparisons"] += 1


if __name__ == "__main__":
    truth_tables()
    for m in range(1, 8):
        for t in range(m+1):
            for u in range(t, m+1):
                upper(m, t, u)
                for v in range(1, min(t, 3)+1):
                    if max(m-v, m-t+v-int(t < m)) <= 3:
                        installation(m, t, u, v)
    print(dict(counts))
