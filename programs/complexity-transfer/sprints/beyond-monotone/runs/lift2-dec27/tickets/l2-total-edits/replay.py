"""Structural checks of upper.md and lower.md, using integer subsets."""

from collections import Counter
from functools import cache
from itertools import combinations
from math import factorial


def subsets(s):
    x = s
    while True:
        yield x
        if not x:
            break
        x = (x - 1) & s


def atoms(s):
    while s:
        x = s & -s
        yield x
        s -= x


def graph(n, pairs):
    edges = [1 << u | 1 << v for u, v in pairs]
    assert len(edges) == len(set(edges))
    assert all(e.bit_count() == 2 and e < 1 << n for e in edges)
    incidences = [sum(1 << i for i, e in enumerate(edges) if e >> v & 1) for v in range(n)]
    assert max(map(int.bit_count, incidences)) <= 4
    return edges, incidences


def excess(n, pairs, exhaustive):
    edges, _ = graph(n, pairs)
    m = len(edges)
    vertices = range(1 << n)
    induced = [sum(1 << i for i, e in enumerate(edges) if e & s == e) for s in vertices]
    sizes = [s.bit_count() for s in vertices]

    def value(f, s):
        return (induced[s] & f).bit_count() - sizes[s]

    @cache
    def rank(f):
        return max(value(f, s) for s in vertices)

    @cache
    def support(f):
        vs = 0
        for i, e in enumerate(edges):
            if f >> i & 1:
                vs |= e
        return vs.bit_count()

    @cache
    def breaks(f):
        j = rank(f)
        return sum(rank(f ^ sum(p)) == 0 for p in combinations(atoms(f), j))

    def core(f):
        j = rank(f)
        x = (1 << n) - 1
        for s in vertices:
            if value(f, s) == j:
                x &= s
        assert value(f, x) == j
        options = f & induced[x]
        assert all(rank(f ^ e) == j - 1 for e in atoms(options))
        return options

    counts = Counter()
    hosts = range(1 << m) if exhaustive else [(1 << m) - 1]
    for g in hosts:
        budgets = range(1, n + 1) if exhaustive else [n]
        for b in budgets:
            small = [s for s in vertices if sizes[s] <= b]
            d = max(value(g, s) for s in small)
            t = max(small, key=lambda s: b * value(g, s) - 2 * d * sizes[s])
            assert 2 * sizes[t] <= b
            residual = g
            while rank(residual & induced[t]):
                choices = core(residual & induced[t])
                residual ^= choices & -choices
            assert (g ^ residual).bit_count() <= d
            assert all(b * value(residual, s) <= 2 * d * sizes[s] for s in small)
            counts["hosts and budgets"] += 1
            if not exhaustive:
                assert (d, sizes[t], (g ^ residual).bit_count(), rank(residual)) == (6, 5, 4, 2)
            for f in subsets(residual) if exhaustive else [residual]:
                if support(f) > b:
                    continue
                j = rank(f)
                assert j <= d
                if j:
                    assert 2 * d * core(f).bit_count() >= b * j
                count = breaks(f)
                assert count * (2 * d) ** j >= b ** j
                # Exact probability numerator with denominator (2b)^|F|.
                num = count * factorial(j) * (2 * b - d) ** (f.bit_count() - j)
                assert num * 81 ** d >= (2 * b) ** f.bit_count()
                counts["free graphs"] += 1
                counts["positive excess"] += int(j > 0)
                if not exhaustive:
                    print("residual edges, unordered deletions", f.bit_count(), count)
    print("excess", n, dict(counts))


def crossing(edges, inc, active, c):
    """One correction edge per exterior component."""
    todo = set(range(len(inc))) - active
    offset = 0
    components = 0
    while todo:
        components += 1
        root, start = next((w, e) for w in sorted(todo) for e in atoms(inc[w])
                           if any(inc[v] & e for v in active))
        order = [root]
        parent = {root: start}
        todo.remove(root)
        for w in order:
            for e in atoms(inc[w]):
                z = (edges[e.bit_length() - 1] ^ (1 << w)).bit_length() - 1
                if z in todo:
                    parent[z] = e
                    order.append(z)
                    todo.remove(z)
        for w in reversed(order):
            if ((offset & inc[w]).bit_count() ^ (c >> w)) & 1:
                offset |= parent[w]
    rhs = c ^ sum(((offset & ids).bit_count() % 2) << w for w, ids in enumerate(inc))
    assert rhs.bit_count() % 2 and all(w in active for w in range(len(inc)) if rhs >> w & 1)
    return offset, components, rhs


def extraction(n, pairs, u, w):
    edges, inc = graph(n, pairs)
    assert all(ids.bit_count() == 4 for ids in inc)
    assert u.isdisjoint(w) and any(inc[x] & inc[y] for x in u for y in w)
    vs = range(n)
    ports = [set(subsets(ids)) for ids in inc]

    def induced(piece):
        mask = sum(1 << v for v in piece)
        return sum(1 << i for i, e in enumerate(edges) if e & mask == e)

    wu = induced(w)
    price = sum((1 << (inc[v] & wu).bit_count()) - 1 for v in w)
    assert price <= n
    counts = Counter()

    def alice(active, a, saved):
        rows = [{(a | saved) & ids} for ids in inc]
        if active == u:
            for v in w:
                rows[v] = set(subsets(inc[v] & wu))
        assert all(((a | saved) & ids) in row for ids, row in zip(inc, rows, strict=True))
        assert sum(len(row) - 1 for row in rows) == (price if active == u else 0)
        return rows

    for charged in vs:
        c = 1 << charged
        for active in (u, w):
            fixed, components, rhs = crossing(edges, inc, active, c)
            counts["two components"] += int(components == 2)
            f = induced(active)
            assert not f & fixed
            for saved in ([0] if active == u else subsets(induced(u))):
                exterior = alice(active, 0, saved)
                previous = alice(u, saved, 0)
                for slopes in subsets(f):
                    for offset in subsets(f):
                        all_offsets = offset | fixed
                        bob = [{t for t in ports[v] if
                                ((all_offsets & inc[v]) ^ (slopes & t)).bit_count() % 2
                                == (c >> v) & 1} for v in vs]
                        assert all(bob[v] == ports[v] for v in vs if v not in active)
                        neg = [bob[v] & set(subsets(inc[v] & f)) if v in active
                               else exterior[v] for v in vs]
                        assert all(neg[v] <= bob[v] for v in vs)
                        if active == w:
                            assert all(neg[v] <= previous[v] for v in vs)
                            counts["second negatives"] += 1
                        for a in subsets(f):
                            pos = alice(active, a, saved)
                            defects = {v for v in active if
                                       (((offset ^ (slopes & a)) & inc[v]).bit_count() % 2)
                                       != (rhs >> v) & 1}
                            assert defects and {v for v in vs if pos[v] - neg[v]} == defects
                            counts["active pairs"] += 1
    if n == 11:
        assert counts["two components"] == n
    print("extraction", n, "price", price, dict(counts))


if __name__ == "__main__":
    k5 = list(combinations(range(5), 2))
    excess(5, k5, True)
    # The full 16-vertex graph has both a dense exceptional set and excess outside it.
    chain = [(v, v + 1) for v in range(5, 12)]
    diamond = list(combinations(range(12, 16), 2))[:-1]
    excess(16, k5[1:] + [(0, 5)] + chain + diamond, False)
    extraction(5, k5, {0, 1}, {2, 3})
    joined = k5[1:] + [(i + 5, j + 5) for i, j in k5[1:]]
    joined += [(v, 10) for v in (0, 1, 5, 6)]
    extraction(11, joined, {6, 7}, {0, 1, 5, 10})
