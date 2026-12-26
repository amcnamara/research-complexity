"""Incidence counts and sign behavior only. No circuit synthesis."""
from itertools import combinations, product
from math import comb


def sets(m, k):
    return [frozenset(x) for x in combinations(range(m), k)]


def panels(n):
    # The first n vertices are ordered by their number of anchor neighbours.
    m = comb(n, 2)
    checked = 0
    for word in product(range(2), repeat=m):
        deg = list(range(1, n+1))
        banner = [2*n+1]* (2*n+2)
        for i in range(n):
            for j in range(i+1):
                banner[j] += 1
        for (a, b), w in zip(combinations(range(n), 2), word):
            deg[a] += w
            deg[b] += w
        assert max(deg) < 2*n+1 <= min(banner)
        assert sum(deg+banner)//2 == comb(2*n+2, 2)+n*(n+1)//2+sum(word)
        checked += 1
    return checked


def sign(v, s):
    # Per-coordinate possibilities encoded as two bits. The output is
    # the guarded equality query, with its dual rail.
    clash, full = 3 in v, 0 not in v
    hit = tuple(int(bool(x & 1)) for x in v) == s
    return (clash or (full and hit), full and (clash or not hit))


def rails(n):
    exact = list(product((0, 1), repeat=n))
    ordered = [(i, j) for i, j in product(range(4), repeat=2) if i | j == j]
    seen = drops = 0
    for pairs in product(ordered, repeat=n):
        u, v = zip(*pairs)
        for s, t in product(exact, repeat=2):
            seen += 1
            if any(a > b for a, b in zip(sign(u, s), sign(v, t))):
                assert u == v and all(x in (1, 2) for x in u)
                assert tuple(int(x == 1) for x in u) in (s, t)
                drops += 1
    return seen, drops


def incidence(m, k):
    b = m-k
    d = b-k
    U = set(range(m))
    rows, cols = sets(m, k), sets(m, b)
    D = comb(b, d)
    for x in rows:
        assert not x <= U-x
        assert sum(x <= U-t for t in rows) == D
    assert all(sum(x <= y for x in rows) == D for y in cols)
    assert all(sum(y.isdisjoint(x) for y in rows) == D for x in rows)
    return D*len(rows)


def menu():
    # Every two-colouring of the valid tasks when m=3, k=1.
    rows, cols = sets(3, 1), sets(3, 2)
    good = [(x, z) for x in rows for z in cols if not x <= z]
    result = []
    for colors in product(range(2), repeat=len(good)):
        col = dict(zip(good, colors))
        count = sum(x <= z and col[x, w] == col[v, z]
                    for (x, w), (v, z) in product(good, repeat=2))
        result.append(count)
    assert min(result) == 2
    return len(result), min(result)


if __name__ == "__main__":
    print("graph counts:", sum(panels(n) for n in range(2, 7)))
    print("ordered signed comparisons, drops:", rails(3))
    print("ordered incidences:", sum(incidence(m, k) for m in range(3, 12)
                                    for k in range(1, (m+1)//2)))
    print("menus, minimum same-colour incidences:", menu())
