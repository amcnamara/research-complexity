"""Small exact tests of the signed matching and closure calculation."""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations, product


def subsets(t):
    return (frozenset(a) for k in range(len(t)+1) for a in combinations(sorted(t), k))


def nonzero(c):
    return {x: a for x, a in c.items() if a}


def restrict(d, t):
    c = Counter()
    for m, v in d.items():
        c[tuple((i, h) for i, h in m if i in t)] += v
    return nonzero(c)


def audit(g, stats):
    rows = frozenset(range(len(g)))
    sets = list(subsets(rows))

    @lru_cache(None)
    def private(t):
        cnt = Counter(h for i in t for h in g[i])
        return {i: min(h for h in g[i] if cnt[h] == 1)
                for i in t if any(cnt[h] == 1 for h in g[i])}

    if any(not private(t) for t in sets[1:]):
        return None

    @lru_cache(None)
    def mu(t):
        if not t:
            return {(): 1}
        out = Counter()
        for a in subsets(private(t)):
            if not a:
                continue
            edges = tuple((i, private(t)[i]) for i in a)
            for m, c in mu(t-a).items():
                key = tuple(sorted(edges + m))
                assert len({h for _, h in key}) == len(t)
                out[key] += (-1)**(len(a)+1)*c
        return nonzero(out)

    def histories(t, path, word):
        if not t:
            yield path, tuple(sorted(word))
            return
        for a in subsets(private(t)):
            if a:
                yield from histories(t-a, path+[a], word+[(i, private(t)[i]) for i in a])

    # A direct enumeration checks each record's matching and alternating count.
    overlaps = [(i, j) for i, j in combinations(rows, 2) if g[i] & g[j]]
    signs, match = Counter(), {}
    for path, word in histories(rows, [], []):
        order = {i: k for k, a in enumerate(path) for i in a}
        key = tuple((order[i] > order[j])-(order[i] < order[j]) for i, j in overlaps)
        assert match.setdefault(key, word) == word
        signs[key] += (-1)**len(path)
        stats["histories"] += 1
    out = Counter()
    for key, v in signs.items():
        cls = list(range(len(rows)))
        for sign, (i, j) in zip(key, overlaps):
            if not sign:
                u, v0 = cls[i], cls[j]
                cls = [u if a == v0 else a for a in cls]
        assert v == (-1)**len(set(cls))
        out[match[key]] += (-1)**len(rows)*v
    assert nonzero(out) == mu(rows)
    assert sum(map(abs, mu(rows).values())) <= len(signs) <= 3**len(overlaps)
    stats["records"] += len(signs)
    cl, law = {}, {}
    for x in sets:
        assert sum(mu(x).values()) == 1
        for i in x:
            same = restrict(mu(x), x-{i}) == mu(x-{i})
            if i in private(x):
                assert same
            if not same:
                stats["unclosed failures"] += 1
        t = cl[x] = frozenset().union(*(y for y in sets if x <= y and private(y).keys() <= x))
        assert private(t).keys() <= x and len(t) <= 12*len(x)
        law[x] = restrict(mu(t), x)
        for y in subsets(x):
            assert cl[y] <= t and restrict(law[x], y) == law[y]
            stats["closure pairs"] += 1
    stats["graphs"] += 1
    return mu(rows)


def local_only():
    # More rows than holes. No global matching exists. Enumerate only
    # row sets up to the local cutoff and check the resulting weights.
    g = [frozenset(c) for c in combinations(range(5), 3)]
    rows = frozenset(range(10))
    laws = {}
    stats = Counter()
    for k in range(3):
        for t in combinations(rows, k):
            laws[t] = audit([g[i] for i in t], stats)
    assert all(laws.values())
    for i, j in combinations(rows, 2):
        w = laws[i, j]
        assert sum(w.values()) == 1
        for ((_, a), (_, b)), c in w.items():
            assert a in g[i] and b in g[j] and a != b
        for r, x in enumerate((i, j)):
            assert all(sum(c for m, c in w.items() if m[r][1] == h) ==
                       int(h == min(g[x])) for h in g[x])
    print("oversubscribed pairs", len(laws)-11, "largest variation",
          max(sum(map(abs, w.values())) for w in laws.values()))


def inversion():
    # All {-1,1}-valued errors on three inputs. Apply finite differences
    # directly and verify all coefficient bounds and evaluations.
    sets = list(subsets(range(3)))
    for values in product((-1, 1), repeat=8):
        f = dict(zip(sets, values))
        a = {t: sum((-1)**len(t-u)*f[u] for u in subsets(t)) for t in sets}
        for t in sets:
            assert abs(a[t]) <= 2**len(t)
            assert sum(a[u] for u in subsets(t)) == f[t]


if __name__ == '__main__':
    stats = Counter()
    neighborhoods = [x for x in subsets(range(4)) if 1 <= len(x) <= 3]
    for k in range(1, 5):
        for g in combinations(neighborhoods, k):
            audit(g, stats)
    print("up to four rows", dict(stats))
    assert stats["unclosed failures"] > 0
    for count in (3, 4):
        d = Counter()
        g = [frozenset((3*i, 3*i+j)) for i in range(count) for j in (1, 2)]
        w = audit(g, d)
        assert sum(map(abs, w.values())) == 3**count
        print("independent pairs", count, dict(d))
    d = Counter()
    audit([frozenset((i,)) for i in range(7)], d)
    assert d["records"] == 1
    print("disjoint", dict(d))
    local_only()
    inversion()
