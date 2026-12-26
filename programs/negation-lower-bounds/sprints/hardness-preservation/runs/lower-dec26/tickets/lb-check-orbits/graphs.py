"""Independent clipped-degree construction. Graphs use symmetric bit rows."""

from itertools import product
from math import comb
from random import Random


def parameters(v):
    n = comb(v, 2)
    return n, (v+1)//2, v//32, 7*v//16, n//64


def room(v):
    n, k, h, s, b = parameters(v)
    w = v-k
    assert 2 <= s and s+h <= k-2 and 1 <= h < w
    assert (w-h)*s >= 2*b+2
    low = comb(k, 2) + h*(s+h) + 2 + b
    top = comb(k, 2) - 1 + w*s - b
    assert comb(k+1, 2) + b <= low
    assert comb(k+1, 2) - 2 + (w-1)*s - b >= top
    assert 3*low <= n and 2*n <= 3*top


def budgets(v):
    """Every middle weight and every low degree index, even beyond the cutoff."""
    n, k, h, s, b = parameters(v)
    w = v-k
    rows = 0
    for t in range((n+2)//3, 2*n//3+1):
        need = t - (comb(k+1, 2) + b)
        assert 0 <= need <= (w-1)*s-2*b-2
        rows += 1
        for j, f in product(range(h*h+1), range(2)):
            need = t - (comb(k, 2) - (1-f) + h*s + j + 2 + b)
            assert 0 <= need <= (w-h)*s-2*b-2
            rows += 1
    return rows


def fixture(v, t, j, f, tag):
    """None for j denotes the high rejecting row."""
    n, k, h, s, b = parameters(v)
    assert 0 <= tag < 1 << b
    high = j is None
    assert (not high or not f) and (high or 0 <= j <= h*h)
    g = [0]*v

    def edge(i, u):
        assert i != u and not g[i] >> u & 1
        g[i] |= 1 << u
        g[u] |= 1 << i

    size = k+int(high)
    holes = {(0, 1), (2, 3)} if high else (set() if f else {(0, 1)})
    for i in range(size):
        for u in range(i+1, size):
            if (i, u) not in holes:
                edge(i, u)
    if not high:
        for i in range(h):
            add = min(h, max(0, j-i*h))
            for u in range(s+add):
                edge(k+i, u)

    # Two compulsory slots and the tag pairs are identical in all rows.
    slots = [(i, u) for i in range(k+h, v) for u in range(s)]
    for e in slots[:2]:
        edge(*e)
    for i in range(b):
        edge(*slots[2+2*i+((tag >> i) & 1)])
    free = slots[2+2*b:]
    if high:
        free.extend((i, u) for i in range(k+1, k+h) for u in range(s))
    left = t - sum(map(int.bit_count, g))//2
    assert 0 <= left <= len(free)
    for e in free[:left]:
        edge(*e)
    for i in range(b):
        pair = slots[2+2*i:4+2*i]
        state = [int(g[u] >> a & 1) for u, a in pair]
        assert sum(state) == 1 and state[1] == (tag >> i & 1)
    return g


def check_graph(g, t, j, f):
    v = len(g)
    _, k, h, s, _ = parameters(v)
    deg = [row.bit_count() for row in g]
    assert sum(deg) == 2*t
    eligible = [i for i, d in enumerate(deg) if d >= k-1]
    assert len(eligible) == k+(j is None)
    # Only the planted k or k+1 candidates can appear. Inspect their holes.
    holes = [(i, u) for i in eligible for u in eligible if i < u and not (g[i] >> u & 1)]
    if j is None:
        assert not f and len(holes) == 2 and len(set(sum(holes, ()))) == 4
    else:
        assert len(holes) == 1-f
        total = sum(sum(d >= s+r for r in range(1, h+1)) for d in deg)
        assert total-k*h == j


def relabel(g, perm):
    out = [0]*len(g)
    for i, row in enumerate(g):
        while row:
            low = row & -row
            out[perm[i]] |= 1 << perm[low.bit_length()-1]
            row ^= low
    return out


def examples():
    rng = Random(71302)
    checked = 0
    for v in (160, 161, 192, 193, 256, 257):
        n, k, h, s, b = parameters(v)
        cases = [(j, f) for j in (0, 1, h*h//2, h*h-1, h*h) for f in (0, 1)]
        cases.append((None, 0))
        for t in ((n+2)//3, n//2, 2*n//3):
            for j, f in cases:
                for tag in (0, rng.getrandbits(b), (1 << b)-1):
                    g = fixture(v, t, j, f, tag)
                    check_graph(g, t, j, f)
                    perm = list(range(v))
                    rng.shuffle(perm)
                    check_graph(relabel(g, perm), t, j, f)
                    checked += 1
    return checked


if __name__ == "__main__":
    orders = range(160, 100001)
    for v in orders:
        room(v)
    print("Capacity orders", len(orders))
    print("All row budgets at v=160,161", budgets(160)+budgets(161))
    print("Graphs before and after permutation", examples())
