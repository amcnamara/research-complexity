"""Check all links and price collisions in two finite cycle families.

A row is (physical label, port). Vertices in a residual group edge are
ordered by the logical group, independently of the ordering of rows.
"""
from itertools import combinations, product
from random import Random
from collections import Counter


def edge(a, b):
    assert a != b
    return tuple(sorted((a, b)))


def check(t):
    monomials = [(i,) for i in range(t)] + list(combinations(range(t), 2))
    q = len(monomials)
    p, L = q+2, q-3
    n = p+t
    ell = n-3
    r = ell*n
    rng = Random(71*t)
    neg = [rng.randrange(2) for _ in range(r)]
    cycle = {edge(i, (i+1) % n) for i in range(n)}
    ring = {edge(i+t, (i+1) % p+t) for i in range(p)}
    residual = set(combinations(range(n), 2)) - cycle
    static = {e for e in residual if e[0] < t or e in ring}
    # Assign the fixed first ports, moving an irrelevant edge to the last anchor.
    anchors = {}
    for i in range(n):
        es = sorted(e for e in static if i in e)
        if i < t:
            assert len(es) == ell
            for j, e in enumerate(es):
                anchors[e, i] = i*ell+j
        else:
            assert len(es) == t
            use = monomials[i-t] if i-t < q else ()
            last = next(e for e in es if e[0] not in use)
            es.remove(last)
            for j, e in enumerate(es + [last]):
                anchors[e, i] = t*ell + (i-t)*t + j

    def mobile(layer, slot):
        return t*ell+p*t+layer*p+slot

    assert mobile(L+1, p-1) == r-1
    R, S = L, L+1
    tests = [(a, b, kind, d) for i, j in combinations(range(L), 2) if j-i >= 4
             for a, b, kind in ((i, j, 3), (j, i, 3), (i, j, 1))
             for d in range(q)]
    private = {}
    for test in tests:
        a, b, kind, d = test
        for i in range(q):
            e = edge((mobile(a, i), kind), (mobile(b, (i+d) % q), 2 if kind == 3 else 1))
            assert e not in private
            private[e] = test, i

    def coeffs(x, y, name):
        # Code for X_i X_j as an affine expression in the two raw
        # singles and the old product. Singles are named by physical rows.
        i, c = x
        j, d = y
        return ((None, c*d), (i, (1-2*c)*d), (j, (1-2*d)*c), (name, (1-2*c)*(1-2*d)))

    fixed = None
    count = 0
    complements = Counter()
    for test in tests:
        a, b, kind, d = test
        tail = [l for l in range(L) if l not in (a, b)]
        order = ([a, b, R, S] if kind == 3 else [a, R, b, S]) + tail
        pairs = [a, R, b, S] if kind == 3 else [a, b, R, S]
        pairs += tail

        def position(l, i):
            if l != b:
                return mobile(l, i)
            j = (i - (2 if kind == 1 else 0)) % p
            return mobile(l, (j+d) % q if j < q else j)

        groups = [list(range(i*ell, (i+1)*ell)) for i in range(t)]
        for i in range(p):
            start = t*ell+i*t
            groups.append(list(range(start, start+t-1)) +
                          [position(l, i) for l in order] + [start+t-1])
        assert {x for group in groups for x in group} == set(range(r))
        first = dict(anchors)
        for j in range(2, p//2 + 1):
            h = 2*(j-2)
            for i in range(j if 2*j == p else p):
                z = (i+j) % p
                e = edge(t+i, t+z)
                assert (e, t+i) not in first and (e, t+z) not in first
                first[e, t+i] = position(pairs[h], i)
                first[e, t+z] = position(pairs[h if 2*j == p else h+1], z)
        assert set(first) == {(e, i) for e in residual for i in e}

        # Full signed words are fixed by physical label. A literal carries
        # its logical group and its complement relative to the first copy.
        literals = {}
        links, readers = {}, {}
        for i, group in enumerate(groups):
            f = 0
            for x in group:
                literals[x] = i, f
                f ^= neg[x]
            nxt = (i+1) % n
            for x, y in zip(group, group[1:] + [groups[nxt][0]]):
                parity = literals[x][1] ^ neg[x]
                links[edge((x, 3), (y, 2))] = i, parity
                if y == groups[nxt][0]:
                    readers[edge(i, nxt)] = coeffs(((y, 2), parity), ((y, 0), 0), (y, 2, "old"))
                else:
                    assert literals[y] == (i, parity)
        for e in residual:
            i, j = e
            x, y = first[e, i], first[e, j]
            assert literals[x][0] == i and literals[y][0] == j
            links[edge((x, 1), (y, 1))] = literals[x]
            readers[e] = coeffs(((y, 1), literals[x][1]), ((y, 0), literals[y][1]), (y, 1, "old"))
        assert set(readers) == set(combinations(range(n), 2))
        assert Counter(row for e in links for row in e) == Counter(product(range(r), (1, 2, 3)))
        used = [groups[i][0] for i in range(t+q)]
        used += [readers[e] for e in combinations(range(t), 2)]
        used += [readers[i, t+j] for j, mon in enumerate(monomials) for i in mon]
        if fixed is None:
            fixed = used
        assert used == fixed
        seen = set()
        for e, (i, f) in links.items():
            if e in private:
                owner, j = private[e]
                assert owner == test and i == j+t
                complements[f] += 1
                seen.add(j)
        assert seen == set(range(q))
        count += len(links)
    assert len(tests)*q == len(private) == 3*q*q*(q-7)*(q-6)//2
    assert all(complements[f] for f in (0, 1))
    print(t, "bits,", r, "labels,", len(tests), "placements,", len(private),
          "private prices,", count, "links,", dict(complements))


if __name__ == "__main__":
    for a, b, c in product(range(2), repeat=3):
        penalty = a*b - 2*a*c - 2*b*c + 3*c
        assert penalty >= 0 and (penalty == 0) == (c == a*b)
    check(4)
    check(5)
