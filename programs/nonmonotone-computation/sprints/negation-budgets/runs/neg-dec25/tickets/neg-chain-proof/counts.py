"""Small exact checks of the counting arguments, independent of the compiler."""
from collections import Counter
from fractions import Fraction as F
from itertools import product


def subs(s):
    t = s
    while True:
        yield t
        if not t:
            break
        t = (t-1) & s


def exponents():
    # H(2^-j) <= (j+2) 2^-j since exp(1) < 4.
    assert 17**25 > 4*16**25
    logbeta = F(2, 25)
    ell, eps, zeta = 8192, F(1, 2**16), F(1, 2**12)
    c = eps*zeta/2
    d = F(1, 320*ell**2)
    assert 2*d*ell**2 == F(1, 160)
    # gamma uses the extra 1 in its exponent for n>=32.
    rates = (logbeta/80 - 19*eps,
             (logbeta*ell/320 - 1 - F(1, 32))/ell**2,
             (logbeta/8 - 14*zeta)*eps/2,
             c*logbeta/8)
    xi = F(1, 2**39)
    assert min(rates) >= 4*xi
    # With L=2^(xi*n)>=8, (5) would require
    # 1/(8L) <= 3/L^4 + 1/L^3. Multiply by L.
    assert F(1, 8) > F(3, 8**3) + F(1, 8**2)
    print("decays at least", 4*xi, "common exponent", xi)


def run(n, edges):
    full = (1 << n) - 1
    words = range(full+1)
    size = int.bit_count
    neigh = [0]*n
    for u, v in edges:
        neigh[u] |= 1 << v
        neigh[v] |= 1 << u
    assert all(1 <= size(q) <= 4 for q in neigh)
    open_neigh = [0]*(1 << n)
    for x in words:
        for i in range(n):
            if x >> i & 1:
                open_neigh[x] |= neigh[i]
    dom = [x | open_neigh[x] for x in words]
    high = [bool(x & open_neigh[x]) for x in words]
    independent = [x for x in words if not high[x]]
    maximal = [x for x in independent if dom[x] == full]

    def extend(x):
        for i in range(n):
            if not dom[x] >> i & 1:
                x |= 1 << i
        return x

    mu = Counter(map(extend, independent))
    assert set(mu) == set(maximal)
    for mask in words:
        observed = Counter()
        for a, count in mu.items():
            observed[mask & a] += count
        p = F(observed[0], len(independent))
        assert p <= F(16, 17)**size(mask)
        for value in subs(mask):
            p = F(observed[value], len(independent))
            assert p**8 <= F(16, 17)**size(mask)

    def balanced(mask):
        return n <= 3*size(mask) <= 2*n

    def hits(removed, cut):
        return not (open_neigh[cut & ~removed] & ~cut & ~removed)

    sigma = min(size(z) for z in words for cut in words
                if balanced(cut) and hits(z, cut))
    grids = 0
    for u, w in product(words, repeat=2):
        if min(size(dom[u]), size(dom[w])) * 3 < n:
            continue
        grids += 1
        deleted = (u & open_neigh[w]) | (w & open_neigh[u])
        left = u & ~w & ~deleted
        right = w & ~u & ~deleted
        assert left & dom[w] == right & dom[u] == 0
        cuts = [a for a in words if balanced(a) and not (left & ~a or right & a)]
        missing = (full ^ (u | w)) | deleted
        assert cuts and all(hits(missing, t) for t in cuts)
        assert size(missing) >= sigma

    # An oriented proof is specified by its word and the two sets of
    # vertices appearing on either side. Repeated vertices are allowed.
    traces = []
    for x in maximal:
        for row in words:
            if balanced(dom[row & x]):
                for rep in subs(row):
                    traces.append((x, row, (full ^ row) | rep, rep))

    def splice(a, b):
        x, row = a[:2]
        y, ctx = b[0], b[2]
        ones = (x & row) | (y & ctx)
        coll = row & ctx & (x ^ y)
        return (row | ctx) == full, ones, coll

    pairs = marks = noisy = 0
    for a, b in product(traces, repeat=2):
        fwd, ij, first = splice(a, b)
        rev, ji, second = splice(b, a)
        if not (fwd and rev and (first or not high[ij]) and (second or not high[ji])):
            continue
        pairs += 1
        noisy += int(bool(first and high[ij]))
        x, row, ctx, rep = a
        y, s, t, other = b
        assert ((row & s) | (ctx & t)) == full
        owner_row = row & s
        assert first & x == first & ~y
        assert not ((x ^ y) & other & owner_row & ~first)
        assert not ((x ^ y) & rep & ~owner_row & ~first)
        assert not (first & ~(rep | other))
        if rep == other and not ((x ^ y) & rep):
            marks += 1
            assert first == second == 0
            assert not high[ij] and not high[ji]
        if not high[ij] and not high[ji]:
            u = (row & x) | (s & y)
            w = (ctx & x) | (t & y)
            assert open_neigh[u] & w == 0
            omitted = full ^ (u | w)
            assert hits(omitted, dom[row & x]) and size(omitted) >= sigma
    print(n, "vertices, max sets", len(maximal), "sigma", sigma, "grids", grids,
          "traces", len(traces), "sound pairs", pairs, "equal marks", marks,
          "forward collision with edge", noisy)


if __name__ == "__main__":
    exponents()
    for n in (4, 5, 6):
        path = [(i-1, i) for i in range(1, n)]
        run(n, path)
        run(n, path + [(0, n-1)])
    run(6, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5),
            (2, 5), (5, 1), (1, 3), (3, 0), (0, 4)])
