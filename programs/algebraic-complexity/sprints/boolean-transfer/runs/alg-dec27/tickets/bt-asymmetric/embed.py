"""Finite verification of padding and column additions for two models.

The small graphs are test instances only. The asymptotic sparse rank
input is the external theorem cited in sparse.md.
"""
from itertools import combinations
from factors import Space, edge, pairs, rejects


def cut(edges, subset):
    return frozenset((a, b) for a, b in edges if (a in subset) != (b in subset))


def odd_subsets(k):
    for size in range(1, k, 2):
        for u in combinations(range(k), size):
            yield frozenset(u)


def pair_list(start, size):
    assert size % 2 == 0
    return [edge(a, a+1) for a in range(start, start+size, 2)]


def relation(x, y, crossing, scale):
    # lambda=1/scale, t=1 or t=1/2. Check (2) with denominators
    # cleared. The same added weight must work in the whole column.
    b = len(y)-len(x)
    assert len(x-y) == crossing and len(y-x) == b+crossing
    added = []
    for T in (scale, scale//2):
        weight = T - 2*b
        assert weight >= 0
        raw = scale*len(x-y) + len(y-x) - T
        assert 2*raw + weight == 2*(scale+1)*crossing - T
        added.append(weight)
    return tuple(added)


def sparse(k):
    # A cycle and the matching of opposite vertices.
    E = {edge(i, (i+1) % k) for i in range(k)} | {edge(i, i+k//2) for i in range(k//2)}
    assert all(sum(i in e for e in E) == 3 for i in range(k))
    P = frozenset(pair_list(k, 4))
    rows = [M for M in pairs(tuple(range(k))) if M <= E]
    tests = 0
    mind, maxd = k, -k
    for U in odd_subsets(k):
        y = P | (E - cut(E, U))
        assert not cut(y, U)
        b = len(y) - (k+4)//2
        assert b <= k
        mind, maxd = min(mind, b), max(maxd, b)
        values = set()
        for M in rows:
            crossing = len(cut(M, U))
            assert crossing % 2
            values.add(relation(M | P, y, crossing, 4*k))
            tests += 1
        assert len(values) == 1
    print(f"sparse k={k}: {len(rows)} rows, {tests} entries, b in [{mind},{maxd}]")


def dense(k, second_extra, pad):
    # Inside the two cliques choose the remaining vertices in pairs.
    # These pairs will be present inside the row as well. The outside
    # pairs appear as isolated components of the column.
    count = 0
    E = frozenset(combinations(range(2*k+2+second_extra), 2))
    F = pair_list(k, k+2+second_extra)
    P = frozenset(pair_list(2*k+2+second_extra, pad))
    rows = list(pairs(tuple(range(k))))
    for U in odd_subsets(k):
        shore = set(U)
        for a, b in F[:(k+1-len(U))//2]:
            shore.update([a, b])
        y = P | (E - cut(E, shore))
        assert len(shore) == k+1 and not cut(y, shore)
        values = set()
        for M in rows:
            x = M | P | frozenset(F)
            assert len(y)-len(x) == k*k-1 + second_extra*(2*k+second_extra)//2
            values.add(relation(x, y, len(cut(M, U)), 4*(k+second_extra)**2))
            count += 1
        assert len(values) == 1
    print(f"cliques k={k}, size difference={second_extra}, outside={pad}: {count} entries")


def incidence():
    # The only extra cases needed for the pure incidence result on K6
    # at unit shift and lambda=1/3 have b=1 or b=2. Work in sixths.
    g = Space(6)
    counts = [0, 0, 0]
    for y in rejects(g):
        b = len(y)-3
        if not 1 <= b <= 2 or any(not y & star for star in g.star):
            continue
        weights = {f: 0 for f in g.E}
        half_units = 0
        for W in g.components(y):
            edges = {f for f in y if set(f) <= W}
            if len(W) == 3 and len(edges) == 2:
                v = next(v for v in W if edges <= g.star[v])
                half_units += 1
                for f in g.star[v]-edges:
                    weights[f] += 8
            else:
                for v in W:
                    for f in g.star[v]-edges:
                        weights[f] += 4
        const = 4*half_units + 2*b - 6
        assert const >= 0
        for f in g.star[0]:
            weights[f] += const
        for x in g.rows:
            assert sum(weights[f] for f in x) == 6*len(x-y)+2*len(y-x)-6
            counts[b] += 1
    assert counts[1] and counts[2]
    print(f"incidence K6: b=1 has {counts[1]} and b=2 has {counts[2]} entries")


if __name__ == "__main__":
    incidence()
    for k in (4, 6, 8, 10):
        sparse(k)
    for k in (4, 6, 8):
        dense(k, 0, 4)
        dense(k, 0, 0)
        dense(k, 2, 0)
