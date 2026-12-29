"""Finite synthetic checks for detached.md. Uses only Python's standard library."""
from functools import lru_cache
from itertools import product
from collections import Counter


def tuple_of(colours, edges):
    """Crossings and exact rational rank by integer row operations."""
    a = d = 0
    rows = {}
    for u, v in edges:
        if colours[u] == colours[v]:
            continue
        if colours[u] == 0:
            a += 1
            i, j, sign = u, v, 1
        else:
            d += 1
            i, j, sign = v, u, -1
        row = rows.setdefault(i, Counter())
        row[j] += sign
    variation = sum(abs(t) for row in rows.values() for t in row.values())
    pivots = {}
    for row in rows.values():
        z = {i: x for i, x in row.items() if x}
        while z:
            j = min(z)
            if j not in pivots:
                pivots[j] = z
                break
            p = pivots[j]
            z = {k: val for k in z.keys() | p.keys()
                 if (val := p[j] * z.get(k, 0) - z[j] * p.get(k, 0))}
    return a, d, variation, len(pivots)


@lru_cache(None)
def cycle(colours):
    return tuple_of(colours, [(i, (i+1) % len(colours)) for i in range(len(colours))])


def add(a, b, times=1):
    return tuple(u + v*times for u, v in zip(a, b))


def small(h, out):
    pad = (0,)*4
    for v in range(h, 2*h):
        missing = v not in out
        reciprocal = not missing and out.get(out[v]) == v
        if not reciprocal:
            pad = add(pad, cycle((0, 1)))
            pad = add(pad, cycle((0, 0, 1, 1)))
        if missing or reciprocal:
            pad = add(pad, cycle((0, 1, 1)))
        if reciprocal:
            pad = add(pad, cycle((0, 1, 1)))
    return pad


@lru_cache(None)
def expanded(colours, w):
    """Actual colours in order, omitting the head hub on each step."""
    if w is None:
        return cycle(colours)
    values = []
    for c, d in zip(colours, colours[1:] + colours[:1]):
        values.append(c)
        values.extend(c ^ ((j+1) % 2) for j in range(w+1))
        values.extend(d ^ ((j+1) % 2) for j in reversed(range(w+1)))
    return cycle(tuple(values))


def inspect(h, edges):
    out = dict(edges)
    inc = {v: u for u, v in edges}
    assert len(out) == len(inc) == len(edges)
    assert all((x < h) != (y < h) for x, y in edges)
    base = tuple_of([0]*h + [1]*h, edges)
    delta = base[0] - base[1]
    start = add(base, small(h, out))
    assert start[:3] == (3*h+delta, 3*h, 4*h+delta)
    L, Q = 4*h, 8*h
    W, J = L*Q, L*(Q-1)
    states = list(product(range(2*h), (1, -1), range(Q)))
    widths = (None, 1, 2, 6)
    total = dict.fromkeys(widths, start)
    overlaps = 0
    for x, mode in product(range(h), ("min", "start")):
        def event(v):
            if mode == "min":
                return v < x or v not in out
            return x not in inc and v >= h and v not in out

        def move(v, sign):
            port = out if sign == 1 else inc
            return (port[v], sign) if v in port else (v, -sign)

        def fwd(a):
            v, sign, z = a
            return (*move(v, sign), (z+event(v)) % Q)

        def back(a):
            v, sign, z = a
            u, reverse = move(v, -sign)
            return u, -reverse, (z-event(u)) % Q

        assert all(back(fwd(a)) == fwd(back(a)) == a for a in states)
        kinds = Counter()
        seed = (x, 1, 0)
        for a in states:
            b = a
            colours = []
            for j in range(2*L):
                mark = (j == 0 and b == seed) or (j == L and b[-1] != 0)
                colours.append(int(mark or j % 2))
                b = fwd(b) if j < L else back(b)
            assert b == a
            kinds[tuple(colours)] += 1
        assert sum(c[0]*n for c,n in kinds.items()) == 1
        assert sum(c[L]*n for c,n in kinds.items()) == J
        overlap = sum(c[0]*c[L]*n for c,n in kinds.items())
        overlaps += overlap
        for w in widths:
            length = 1 if w is None else 2*w+3
            D = L*W*length-1-J
            got = (0,)*4
            for colours, count in kinds.items():
                got = add(got, expanded(colours, w), count)
            assert got == (D, D, 2*D, D-W+1+J-overlap)
            total[w] = add(total[w], got)
    assert overlaps == h + base[3] - base[1]
    for w, result in total.items():
        length = 1 if w is None else 2*w+3
        D = L*W*length-1-J
        assert result == (3*h+2*h*D+delta, 3*h+2*h*D, 4*h+4*h*D+delta,
                          2*h*(1 + L*W*length-W))
    return delta, overlaps


def half(h):
    return [[(i, j) for i,j in enumerate(f) if j >= 0]
            for f in product([-1, *range(h, 2*h)], repeat=h)
            if len(set(f) - {-1}) == sum(j >= 0 for j in f)]


def checks():
    for h in (1, 2):
        results = Counter(inspect(h, a + [(v,u) for u,v in d])
                          for a,d in product(half(h), repeat=2))
        print(h, "per side,", sum(results.values()), "crossing graphs,",
              len(results), "distinct (difference, overlap) pairs")
    fixtures = [
        [], [(0,4)], [(4,0)], [(0,4),(4,0),(2,7),(7,2)],
        [(0,4),(4,1),(1,5),(5,2),(2,6),(6,3),(3,7)],
        [(0,4),(4,1),(1,5),(5,2),(2,6),(6,3),(3,7),(7,0)],
        [(2,4),(4,0),(0,7),(7,2),(5,3),(3,6)],
        [(4,2),(2,5),(5,0),(3,7)],
        [(0,7),(7,0),(1,5),(5,3),(3,4),(4,1),(2,6)],
        [(0,6),(1,5),(3,7),(2,4)],
    ]
    print("four per side, targeted (difference, overlap)",
          [inspect(4, edges) for edges in fixtures])
    # Every binary unary-clock word with its proposed parity, including failures.
    cases = 0
    for w in range(1, 10):
        for v in product((0,1), repeat=w):
            bits = (1, *v, 0)
            for parity in (0,1):
                valid = all(b >= c and (b == c or parity == j%2)
                            for j,(b,c) in enumerate(zip(bits,bits[1:])))
                assert valid == (v == (1,)*sum(v) + (0,)*(w-sum(v))
                                 and parity == sum(v)%2)
                cases += 1
    print("clock and parity cases", cases, "all checks passed")


if __name__ == "__main__":
    checks()
