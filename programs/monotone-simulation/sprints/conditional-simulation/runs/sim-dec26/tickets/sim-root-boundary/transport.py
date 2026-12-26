"""Small independent finite checks for the column and interpolation claims."""
from itertools import combinations_with_replacement, permutations, product
from math import comb


def le(x, y):
    return not x & ~y


def matchings():
    # Columns use bit order X,Y,R,F,T,U,V. Branches R and T are incomparable.
    types = (0, 3, 15, 19, 31, 63, 127)
    sub = [set(u for u in types if u >> 6 & 1 or (i >> types.index(u) & 1))
           for i in range(0, 64, 2)]
    cuts = [u for u in sub if all(not le(x, y) or y in u for x in u for y in types)]
    tests = good = gain = unbalanced = 0
    for n in range(1, 5):
        words = list(combinations_with_replacement(types, n))
        hist = {w: [sum(t in cut for t in w) for cut in cuts] for w in words}
        for x in words:
            rows = set(permutations(x))
            for y in words:
                if 63 in y:  # V=U on negatives
                    continue
                tests += 1
                t = min(b-a for a, b in zip(hist[x], hist[y]))
                fits = [z for z in rows if all(le(v, w) for v, w in zip(z, y))]
                assert (t >= 0) == bool(fits)
                if not fits:
                    continue
                good += 1
                direct = max(sum(a == 0 and b == 127 for a, b in zip(z, y)) for z in fits)
                assert direct == t
                d = min(sum((v >> i) & 1 for v in y)-sum((v >> i) & 1 for v in x)
                        for i in range(7))
                gain += t < d
                unbalanced += t == 0 < d
                a = x.count(127)
                minimum = comb(a+t, t)
                for cut in cuts:
                    labels = {tuple(v in cut for v in z) for z in fits}
                    assert len(labels) >= minimum
                # Terminal projection count. Redundant completions are identified.
                assert len({tuple(v == 127 for v in z) for z in fits}) == comb(y.count(127), a)
    print("profile pairs, compatible, stricter, zero versus positive", tests, good, gain, unbalanced)


def interpolate():
    m, r, k = 10, 3, 2
    s = r-1
    v, w = 3, 1 | 4 | 8 | 16
    assert v.bit_count() == k and w.bit_count() == k+s
    h = lambda x: le(v, x)
    starts = []
    for p in range(4, 7):
        filler = ((1 << (p-k))-1) << 5
        starts.append((p, v | filler, w | filler | (1 << (5+p-k))))
    marked = {(v, m-k): v, (v, m-k+1): v, (w, m-k+1): w}
    for p, x, y in starts:
        marked[x, m-p] = v
        marked[y, m-p] = w
        assert (x.bit_count(), y.bit_count()) == (p, p+r)
    # Vector of output bits. The address is unary, and head values use b=0,1.
    def encode(z, a, b0, b1):
        return z | ((1 << a)-1) << m | int(b0) << (2*m+s) | int(b1) << (2*m+s+1)

    def decode(t):
        a = (t >> m) & ((1 << (m+s))-1)
        assert a == (1 << a.bit_count())-1
        assert (t >> (2*m+s)) in (0, 2, 3)
        return t & ((1 << m)-1), a.bit_count(), t >> (2*m+s)

    full = (1 << (2*m+s+2))-1

    def patch(x, u):
        base = encode(x, min(2*u, m+s), h(x), h(x))
        lo, hi = 0, full
        for (y, a), z in marked.items():
            target = encode(z, m-k, 0, 1)
            if le(y, x) and a <= u:
                lo |= target
            if le(x, y) and u <= a:
                hi &= target
        return (lo | (base & hi)) & (x | ~((1 << m)-1))

    pairs = tests = steps = 0
    tab = {(x, u): patch(x, u) for x, u in product(range(1 << m), range(m+r+1))}
    for (x, u), bits in tab.items():
        z, a, head = decode(bits)
        assert le(z, x)
        for j in range(m+1):
            y = (x | (1 << j), u) if j < m else (x, min(m+r, u+1))
            assert le(bits, tab[y])
            pairs += 1
        if u == m-x.bit_count() + (0 if h(x) else r):
            q = z.bit_count() + a
            child = q > m+s or q >= m and h(z)
            assert bool((head >> child) & 1) == h(x)
            tests += 1
    for p, x, y in starts:
        for row, exp in ((x, v), (y, w)):
            u = m-p
            for _ in range(2*(r+1)):
                row, a, head = decode(tab[row, u])
                u = a+1
                assert row == exp and head == 2
                assert row.bit_count()+u == (m+1 if exp == v else m+r)
                steps += 1
    print("patched points, ordered comparisons, required tests, replayed steps",
          len(marked), pairs, tests, steps)


if __name__ == "__main__":
    matchings()
    interpolate()
