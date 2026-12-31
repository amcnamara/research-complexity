"""Finite checks of the coordinate-completion barrier, using integer tables."""

from itertools import combinations, product
from random import Random


SIGNS = (-1, 1)
EDGES = tuple(combinations(range(6), 2))
WORDS = tuple(product(SIGNS, repeat=6))


def mixed_test():
    rows = 0
    for v in product(range(5), repeat=5):
        a, b, *tail = sorted(v, reverse=True)
        terms = set()
        for t in product(SIGNS, repeat=3):
            s = abs(sum(x*y for x, y in zip(tail, t)))
            value = abs(s+a+b) + abs(s-a-b) - abs(s+a-b) - abs(s-a+b)
            assert value == 2 * (max(s, a+b) - max(s, a-b))
            terms.add(value)
        assert (len(terms) == 1) == (sum(x > 0 for x in v) <= 3 or a >= b+sum(tail))
        rows += 1
    return rows


def change(table, k, c, sparse):
    degrees = [sum(abs(table[e]) for e in EDGES if i in e) for i in range(6)]
    order = sorted(range(6), key=degrees.__getitem__, reverse=True)
    total = sum(map(abs, table.values()))
    if sparse:
        assert total <= c * degrees[order[k-1]]
    q = degrees[order[k-1]] - degrees[order[k]]
    cap = 4*c*q
    pool = sorted(order[:k])
    edges = list(combinations(pool, 2))
    local = {e: max(-cap, min(cap, table[e])) for e in edges}
    outside = total - sum(map(abs, local.values()))
    limit = 2*outside + 2*max(0, 2*total-cap)
    # One representative per global reversal, in label order.
    spin = [dict(zip(pool, (1,) + tail)) for tail in product(SIGNS, repeat=k-1)]
    value = [sum(local[i, j]*s[i]*s[j] for i, j in edges) for s in spin]
    high = max(value)
    deficit = [high-x for x in value]
    new = [0]*len(value)
    if k < 4:
        levels = sorted(deficit)
        for lo, hi in zip(levels, levels[1:]):
            for i, d in enumerate(deficit):
                new[i] += min(max(d-lo, 0), hi-lo, limit)
    else:
        length = {-1: 0, 1: 0}
        pieces = {-1: [], 1: []}
        for i, s in enumerate(spin):
            a, b, d, e = s.values()
            sign = a*b*d*e
            start = length[sign]
            length[sign] += deficit[i]
            pieces[sign].append((start, length[sign], i))
        assert length[1] == length[-1]
        for x, y, i in pieces[1]:
            for a, b, j in pieces[-1]:
                common = min(limit, max(0, min(y, b)-max(x, a)))
                new[i] += common
                new[j] += common
    assert all(min(limit, d) <= x <= d for d, x in zip(deficit, new))
    # Scale every output by the number of local representatives.
    n = len(value)
    gain = [d-x for d, x in zip(deficit, new)]
    correction = sum(gain)
    result = {e: n*x for e, x in table.items()}
    for i, j in edges:
        delta = sum(z*s[i]*s[j] for z, s in zip(gain, spin))
        assert abs(delta) <= n*2*cap
        result[i, j] += delta
    for s, z in zip(spin, gain):
        assert n*z == correction + sum((result[i, j]-n*table[i, j])*s[i]*s[j]
                                        for i, j in edges)
    if k < 4:
        for i in pool:
            after = sum(abs(result[e]) for e in EDGES if i in e)
            assert after >= n * min(degrees[i], outside) or cap <= total
    return result, n, correction


def values(t):
    return [sum(t[i, j]*s[i]*s[j] for i, j in EDGES) for s in WORDS]


def run_case(t, sparse):
    before = values(t)
    c = 3
    for k in (2, 3, 4):
        t, n, correction = change(t, k, c, sparse)
        after = values(t)
        assert all(x*n <= y+correction for x, y in zip(before, after))
        assert max(before)*n == max(after)+correction
        before = after
        c = 8*c*c
    if sparse:
        assert not any(t.values())


if __name__ == "__main__":
    print("mixed difference cases", mixed_test())
    rng = Random(27077)
    for _ in range(512):
        # Several scales on a four-vertex input, then arbitrary small outside entries.
        t = dict.fromkeys(EDGES, 0)
        for i, j in combinations(range(4), 2):
            t[i, j] = rng.randrange(-4, 5) * rng.choice((1, 19, 10000))
        run_case(t, True)
        run_case({e: v+rng.randrange(-3, 4) for e, v in t.items()}, False)
    print("512 four-vertex tables collapsed, 512 perturbed tables checked")
