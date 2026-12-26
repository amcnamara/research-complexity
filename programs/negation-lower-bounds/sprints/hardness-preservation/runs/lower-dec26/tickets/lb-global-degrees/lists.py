"""Check the neighbourhood degree lists and one-round support filter."""
from itertools import chain, combinations, product
from math import comb
from random import Random


def bits(word):
    while word:
        bit = word & -word
        yield bit.bit_length()-1
        word -= bit


def put(g, a, b):
    assert a != b and not (g[a] >> b) & 1
    g[a] |= 1 << b
    g[b] |= 1 << a


def ndl(g):
    deg = [s.bit_count() for s in g]
    return [sorted(deg[i] for i in bits(s)) for s in g]


def frame(v, h, t, seed):
    k = (v+1)//2
    a, d = k-2, k-1
    core = range(k)
    bulk = range(h, k-2)
    p, u, y = (range(k+i*h, k+(i+1)*h) for i in range(3))
    p0, z = k+3*h, k+3*h+1
    w = range(z+1, v)
    g = [0]*v
    for i, j in combinations(core, 2):
        if (i, j) != (a, d):
            put(g, i, j)
    for i in [*p, p0]:
        for j in bulk:
            put(g, i, j)
    for j in w[:h]:
        put(g, p0, j)

    def anchors(i, n, last):
        r = n//2
        ds, ws = (bulk[-r:], w[-(n-r):]) if last else (bulk[:r], w[:n-r])
        assert len(ds)+len(ws) == n
        for j in chain(ds, ws):
            put(g, i, j)

    for i in u:
        anchors(i, k-1, False)
    for i in y:
        anchors(i, k-2-h, True)
    anchors(z, k-2, False)
    switches = [(((i, y[j]), (u[i], p[j])), ((i, p[j]), (u[i], y[j])))
                for i, j in product(range(h), repeat=2)]
    ans = (((a, p0), (d, z)), ((a, d), (p0, z)))
    total = comb(k, 2) + (3*h+2)*k - 5*h - 3
    assert sum(s.bit_count() for s in g) == 2*(total-2*h*h-2)
    cap = len(w)*len(bulk) + comb(len(w), 2)
    assert 0 <= t-total <= cap
    selected = set(Random(seed).sample(range(cap), t-total))
    for l, (i, j) in enumerate(chain(product(bulk, w), combinations(w, 2))):
        if l in selected:
            put(g, i, j)
    return g, switches, ans, (*u, *y, z, *w)


def check(v, h, t, seed):
    k = (v+1)//2
    base, switches, ans, outside = frame(v, h, t, seed)
    full = base.copy()
    for sw in switches+[ans]:
        for i, j in chain(*sw):
            put(full, i, j)
    # The union gives an upper bound valid for every switch pattern.
    cutoff = k-h-3
    max_bad = max((full[i] & full[j]).bit_count() for i in outside for j in bits(full[i]))
    if max_bad >= cutoff:
        return max_bad-cutoff, 0
    z0 = comb(k, 2)+(h+1)*(k-h-2)
    rows = 0
    same = None
    for s, f in product(sorted({0, 1, h*h//2, h*h}), range(2)):
        g = base.copy()
        for l, sw in enumerate(switches):
            for i, j in sw[l < s]:
                put(g, i, j)
        for i, j in ans[f]:
            put(g, i, j)
        assert sum(x.bit_count() for x in g) == 2*t
        current = ndl(g)
        if same is None:
            same = current
        assert same == current
        filtered = [0]*v
        # Edges at outsiders all fail by the union check, so inspect the rest.
        inner = set(range(v)).difference(outside)
        for i, j in combinations(sorted(inner), 2):
            if ((g[i] >> j) & 1) and (g[i] & g[j]).bit_count() >= cutoff:
                put(filtered, i, j)
        assert sum(x.bit_count() for x in filtered) == 2*(z0+s)
        eligible = [i for i in inner if filtered[i].bit_count() >= k-1]
        assert len(eligible) <= k
        assert (len(eligible) == k and all((filtered[i] >> j) & 1
                                          for i, j in combinations(eligible, 2))) == f
        rows += 1
    return max_bad-cutoff, rows


if __name__ == "__main__":
    for v, h in ((128, 2), (257, 3), (512, 4), (1025, 6), (1536, 7), (2049, 8)):
        n = comb(v, 2)
        weights = ((n+2)//3, n//2, 2*n//3) if v <= 1025 else (2*n//3,)
        for t in weights:
            print(v, h, t, *check(v, h, t, 8181+v+t), flush=True)
