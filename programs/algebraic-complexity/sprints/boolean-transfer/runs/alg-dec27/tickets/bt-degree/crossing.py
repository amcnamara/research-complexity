"""Small formal tensor checks for crossing.md, over the binary field."""
from itertools import combinations, product
from math import comb
from random import Random


def rank(rows):
    # Row-span dimension of a binary flattening, with each row packed as bits.
    base = {}
    for entry in rows:
        while entry:
            i = entry.bit_length()
            if i not in base:
                base[i] = entry
                break
            entry ^= base[i]
    return len(base)


def widths(bits):
    t, e = divmod(bits, 2)
    n = 1 << bits
    R = [[0] * (n*n) for _ in range(t+1)]
    S = [[0] * (n*n) for _ in range(t+1)]
    for x, y, u, v in product(range(n), repeat=4):
        # Coefficients of the product of (A + z B), as bits.
        c = 1
        for j in range(t):
            a, b, p, q = [(s >> (2*j)) & 3 for s in (x, y, u, v)]
            A = a == b and p == q
            B = A ^ (a == q and b == p)
            c = (c if A else 0) ^ (c << 1 if B else 0)
        if e and ((x ^ v) | (y ^ u)) >> (2*t):
            c = 0
        assert c.bit_count() % 2 == (x == v and y == u)
        for h in range(t+1):
            if (c >> h) & 1:
                R[h][n*x+y] |= 1 << (n*u+v)
                S[h][n*x+u] |= 1 << (n*y+v)
    out = []
    for h, (r, s) in enumerate(zip(R, S)):
        a, b = rank(r), rank(s)
        assert a <= 4**e * comb(t, h) * 16**h
        assert b <= 4**e * comb(t, h) * 16**(t-h) * 6**h
        out.append((a, b))
    return out


def routing():
    rng = Random(229)
    for r in range(2, 20):
        pairs = list(combinations(range(r), 2))
        for trial in range(36):
            demand = {pair: rng.randrange(4*r+1) for pair in pairs}
            if trial < 2:
                demand = {pair: trial for pair in pairs}
            degree = [0]*r
            load = {pair: 0 for pair in pairs}
            direct = 0
            for (a, b), d in demand.items():
                degree[a] += d
                degree[b] += d
                for h in range(r):
                    width = d // r + int(h < d % r)
                    if h in (a, b):
                        direct += width
                        load[a, b] += width
                    else:
                        load[tuple(sorted([a, h]))] += width
                        load[tuple(sorted([b, h]))] += width
            assert sum(load.values()) == 2*sum(demand.values()) - direct
            for (a, b), w in load.items():
                assert r*w <= degree[a]+degree[b]+2*r*(r-1)
    print("routing cases", 18*36)


if __name__ == "__main__":
    for width in range(1, 5):
        print("bits", width, "ranks", widths(width))
    routing()
