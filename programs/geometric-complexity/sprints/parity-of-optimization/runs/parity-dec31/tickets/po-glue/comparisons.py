"""Exact direction, matching incidence and nested-face controls."""
from collections import Counter, defaultdict
from itertools import combinations, product
from math import comb
from random import Random


def lines(n):
    pairs = list(combinations(range(n), 2))
    index = {p: 1 << i for i, p in enumerate(pairs)}
    triples = [sum(index[p] for p in combinations(t, 2))
               for t in combinations(range(n), 3)]
    patterns = 0
    least = len(pairs)
    for mask in range(1 << len(pairs)):
        sides = [(mask & t).bit_count() for t in triples]
        # One separate mixed generator is needed per unhit triple.
        least = min(least, mask.bit_count() + sides.count(0))
        bip = all(k % 2 for k in sides)
        bit = [True] + [bool(mask & index[0, j]) for j in range(1, n)]
        assert bip == all(bool(mask & b) == (bit[i] == bit[j])
                          for (i, j), b in index.items())
        patterns += bip
    assert patterns == 2**(n-1)
    assert least == len(pairs) - n*n//4
    return 1 << len(pairs), patterns, least


def matching(s, k):
    src, dst = (-1,), (-2,)
    nodes = {(i, j) for i in range(s) for j in range(k+1)}
    nodes |= {(i, j, t) for i in range(s) for j in range(k) for t in (0, 1)}
    words = tuple(product(range(2), repeat=k))
    labels = list(product(range(s), words))
    arcs = {}
    for i, x in labels:
        path = [src, (i, 0)]
        for j, t in enumerate(x):
            path.extend([(i, j, t), (i, j+1)])
        path.extend([dst, src])
        support = set(zip(path, path[1:])) | {(v, v) for v in nodes.difference(path)}
        for end in (0, 1):
            assert Counter(e[end] for e in support) == Counter(nodes | {src, dst})
        arcs[i, x] = support

    # Price 0 on the union, -1 outside. Check the prescribed tied labels.
    cross = 0
    degrees = Counter()
    residues = Counter(frozenset(arcs[x] ^ arcs[y]) for x, y in combinations(labels, 2))
    for x, y in combinations(labels, 2):
        if x[0] == y[0] and sum(i != j for i, j in zip(x[1], y[1])) != 1:
            continue
        union = arcs[x] | arcs[y]
        assert {z for z in labels if arcs[z] <= union} == {x, y}
        if x[0] != y[0]:
            assert residues[frozenset(arcs[x] ^ arcs[y])] == 1
            cross += 1
        degrees.update([x, y])
    assert set(degrees.values()) == {(s-1)*2**k + k}

    # The pair sum on a common branch is represented by counts 0,1,2.
    # A count 1 can be appointed as the exceptional coordinate.
    counts = {tuple(i+j for i, j in zip(x, y)) for x, y in combinations(words, 2)}
    assert counts == {q for q in product(range(3), repeat=k) if 1 in q}
    assert len(counts) == 3**k - 2**k
    return len(labels), cross, degrees[labels[0]]


def nested():
    n, b = 4, 2
    words = tuple(product(range(2), repeat=n))
    special = words[::5]
    generators = tuple(combinations(special, 2))
    rng = Random(271828)

    def depth(x):
        h = 0
        m = sum(x not in g for g in generators)
        while b**h < 4*m:
            h += 1
        return h

    h = {x: depth(x) for x in words}
    # 2n preselected trials per pivot. The pivot column is filled last.
    draws = [[[[rng.randint(1, b) if i != j else 0 for i in range(n)]
               for _ in range(max(h.values()))] for _ in range(2*n)] for j in range(n)]
    # Include a degenerate first trial with repeated equations to test retries.
    for j in range(n):
        draws[j][0] = [[int(i != j) for i in range(n)] for _ in range(max(h.values()))]
    lookup = {}
    uses = defaultdict(set)
    trials = []

    def row(j, x, y, free):
        a = list(free)
        a[j] = (x[j]-y[j])*sum(u*(v-w) for u, v, w in zip(a, y, x))
        assert abs(a[j]) <= (n-1)*b
        assert sum(u*(v-w) for u, v, w in zip(a, y, x)) == 0
        return a

    def key(w, x, aa):
        # Score order with successive generic perturbations by the affine basis.
        result = []
        for a in aa:
            v = sum(i*(j-k) for i, j, k in zip(a, w, x))
            result.extend([-v*v, v, *(i*v for i in w)])
        return result

    def fixed(x, aa):
        ans = []
        for u, v in generators:
            r, s = key(u, x, aa), key(v, x, aa)
            if r == s and x not in (u, v):
                return None
            ans.append(x if r == s else u if r > s else v)
        return tuple(ans)

    for x, y in combinations(words, 2):
        j = next(i for i in range(n) if x[i] != y[i])
        grid = [row(j, x, y, free[:j] + (0,) + free[j:])
                for free in product(range(1, b+1), repeat=n-1)]
        for z in (x, y):
            for u, v in generators:
                if z not in (u, v):
                    assert sum(key(u, z, [a]) == key(v, z, [a])
                               for a in grid) <= len(grid)//b
        for t, draw in enumerate(draws[j]):
            aa = [row(j, x, y, r) for r in draw]
            if any(fixed(z, aa[:h[z]]) is None for z in (x, y)):
                continue
            for z in (x, y):
                entry = (z, j, t, tuple(a[j] for a in aa[:h[z]]))
                r = fixed(z, aa[:h[z]])
                assert lookup.setdefault(entry, r) == r == fixed(z, aa)
                uses[z].add(r)
            trials.append(t+1)
            break
        else:
            raise AssertionError("fixed trial list missed a pair")
    assert max(trials) > 1
    return sorted(set(h.values())), len(trials), max(trials), max(map(len, uses.values()))


if __name__ == "__main__":
    print("side masks / bipartite / least lines", [lines(n) for n in range(3, 7)])
    print("vertices / cross pairs / degree", [matching(s, k) for s, k in ((2, 2), (3, 3), (5, 4))])
    print("prefix depths / pairs / max trial / max distinct choices", nested())
