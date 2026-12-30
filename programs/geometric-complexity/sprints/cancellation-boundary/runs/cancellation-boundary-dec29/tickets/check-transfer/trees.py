"""Independent face test with binary trees, permuted ports and surplus thirds.

Run python3 -B trees.py. Coordinates are zero-based. A record is represented
by the set of its nonzero coordinates. No input is read from the parent.
"""

from itertools import combinations, product
from math import comb, prod
from random import Random


def edge(i, j):
    assert i != j
    return ("p", min(i, j), max(i, j))


def test(n, extra):
    k = n - 3
    r = n * k
    m = 4 * ((r + 3) // 4)
    s = 9 * m // 2
    rng = Random(1000 * n + extra)
    labels = rng.sample(range(m), m)
    T = set(labels[:r + extra])
    active = sorted(T, reverse=True)[:r]
    padding = set(range(m)) - set(active)
    owner = {i: a // k for a, i in enumerate(active)}
    row = dict(zip(product(range(m), range(3)), rng.sample(range(s), 3 * m)))
    visible = {(i, t) for i, t in row if t < 2 or i in T}
    ports = {i: [(i, a) for a in range(3)] for i in active}
    for pool in ports.values():
        rng.shuffle(pool)

    # Each link stores its bound source, its other endpoint and the pair
    # coordinate read there, if any. Internal links bind both endpoints.
    links, free, pick = [], [], {}
    for a in range(n):
        group = active[a*k:(a+1)*k]
        pick[a] = ("x", group[0])
        for j in range(1, k):
            p, q = group[(j-1)//2], group[j]
            links.append((ports[p].pop(), ports[q].pop(), None))
        free.append([port for i in group for port in ports[i]])
        assert len(free[-1]) == n - 1
    for a, b in combinations(range(n), 2):
        u, v = free[a].pop(), free[b].pop()
        links.append((u, v, (a, b)))
        pick[a, b] = ("z", *v)
    used = [p for u, v, _ in links for p in (u, v)]
    assert len(set(used)) == len(used) == 3 * r and set(used) <= visible
    assert len(set(pick.values())) == n + comb(n, 2)
    unused = set(range(s)) - {row[p] for p in used}
    fixed = {j: labels[-1] for j in unused}
    for p in set(row) - set(used):
        fixed[row[p]] = p[0]  # include surplus visible ports with flag one

    # Check two normalizations and an affine formula per displayed entry.
    # A formula is (constant, coefficient, target key). Omitted formulas vanish.
    dense = {("x", i): -int(i in padding) for i in range(m)}
    dense.update({edge(i, j): -1 for i, j in combinations(range(s), 2)})
    dense.update({("y", j, i): -1 for j in range(s) for i in range(m)})
    dense.update({("z", *p): 0 for p in visible})
    assert len(dense) == 3*m + comb(s, 2) + s*m + len(T)
    sparse = {c: dense[c] if c[0] == "x" else 0 for c in dense}
    inv = {("x", i): (0, 1, a) for i, a in owner.items()}
    for j, i in fixed.items():
        y = ("y", j, i)
        dense[y], sparse[y] = 0, 1
        inv[y] = (1, 0, 0)
    for u, v, reader in links:
        a = owner[u[0]]
        p = edge(row[u], row[v])
        dense[p], sparse[p] = 0, 2
        inv[p] = (1, -1, a)
        for w in (u, v):
            y, z = ("y", row[w], w[0]), ("z", *w)
            dense[y], sparse[y] = 0, 1
            inv[y] = (0, 1, a)
            if w == v and reader is not None:
                inv[z] = (0, 1, reader)
                continue
            inv[z] = (0, 1, a)
            for normal in (dense, sparse):
                normal["x", w[0]] -= 1
                normal[y] -= 1
                normal[z] += 2
    for normal in (dense, sparse):
        assert len(normal) == 3*m + comb(s, 2) + s*m + len(T)
        assert -3 <= min(normal.values()) <= max(normal.values()) <= 2
        assert inv.keys() <= normal.keys()
    assert all(inv[c] == (0, 1, key) for key, c in pick.items())

    def record(x, choices):
        exits = dict(fixed)
        ones = {("x", i) for i, b in enumerate(x) if b}
        assert len(choices) == len(links)
        for (u, v, _), both_exit in zip(links, choices):
            if both_exit:
                for p in (u, v):
                    exits[row[p]] = p[0]
            else:
                ones.add(edge(row[u], row[v]))
        ones.update(("y", j, i) for j, i in exits.items())
        ones.update(("z", *p) for p in visible
                    if x[p[0]] and exits.get(row[p]) == p[0])
        return ones

    def value(normal, point):
        return sum(normal[c] for c in point)

    def secondary(point):
        return 2 * (pick[0, 1] in point) - (pick[0] in point) - (pick[1] in point)

    optimal, tied = set(), set()
    for b in product(range(2), repeat=n):
        x = [b[owner[i]] if i in owner else 0 for i in range(m)]
        pt = record(x, [x[u[0]] for u, _, _ in links])
        assert value(dense, pt) == 0 and value(sparse, pt) == s
        t = dict(enumerate(b))
        t.update({(i, j): b[i] * b[j] for i, j in combinations(range(n), 2)})
        assert {key: int(c in pt) for key, c in pick.items()} == t
        assert pt == {c for c, (a, d, key) in inv.items() if a + d*t[key]}
        assert secondary(pt) == -int(b[0] != b[1])
        optimal.add(frozenset(pt))
        if secondary(pt) == 0:
            tied.add(frozenset(pt))
    assert len(optimal) == 2**n and len(tied) == 2**(n-1)

    # Fix the source bits. Every allowed link can be optimized independently.
    # Sum the multiplicities of *all* zero-loss choices, including tied links.
    if n <= 5:
        count = 0
        for x in product(range(2), repeat=m):
            if any(x[i] for i in padding):
                continue
            choices = []
            for u, v, reader in links:
                possible = sum(x[u[0]] == flag and
                               (reader is not None or x[v[0]] == flag)
                               for flag in range(2))
                choices.append(possible)
            count += prod(choices)
        assert count == len(optimal)

    if n == 4:
        # Independently score every permitted record, including bad bindings.
        zeros, best = set(), set()
        for x in product(range(2), repeat=m):
            for flags in product(range(2), repeat=len(links)):
                pt = record(x, flags)
                u = value(dense, pt)
                assert u == value(sparse, pt) - s <= 0
                w = 5 * u + secondary(pt)
                assert w <= 0
                if u == 0:
                    zeros.add(frozenset(pt))
                if w == 0:
                    best.add(frozenset(pt))
        assert zeros == optimal and best == tied
    return len(optimal), len(tied)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    cases = [test(n, extra) for n in range(4, 10)
             for extra in range((-n*(n-3)) % 4 + 1)]
    print(f"{len(cases)} layouts, {sum(c for c, _ in cases)} inputs, "
          f"{sum(t for _, t in cases)} tied maxima")
    print("Permitted records at n=4 and multiplicity at n=4,5 verified")
