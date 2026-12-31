"""Exact signed composition checks. No floating point and no external packages."""
from collections import Counter
from itertools import product
from math import comb, prod


# The five forms and small binary bases come from CONSTRUCT's rectangular.py,
# revision 3c37c6027079c26f98b873eb820c34210e9ec46d.
# Entry names are their two indices. Put the minus sign on the fifth A form.
TERMS = (
    ({11: 1, 12: 1}, {21: 1, 11: 1}, {11: 1}),
    ({11: 1, 13: 1}, {31: 1}, {11: 1, 21: -1}),
    ({11: 1, 22: 1}, {21: 1, 12: -1}, {12: 1}),
    ({11: 1, 23: 1}, {31: 1, 12: 1}, {12: 1, 21: 1}),
    ({11: -1}, {21: 1, 31: 1}, {11: 1, 12: 1}),
)


def solve(p, q, v):
    """Return coefficients for v in the ordered binary basis p,q."""
    det = p[0]*q[1]-p[1]*q[0]
    assert abs(det) == 1
    a, b = (q[1]*v[0]-q[0]*v[1])*det, (p[0]*v[1]-p[1]*v[0])*det
    assert tuple(a*x+b*y for x, y in zip(p, q)) == v
    return a, b


def weight(lam, leg, row, col):
    return prod(TERMS[s][leg].get(10*i+j, 0) for s, i, j in zip(lam, row, col))


def small_forms(prune):
    # Toy size M=3. One non-one symbol per column. Each column sees two
    # rows and two weight-one digit labels. Use both dimensions in full.
    binary = list(product((1, 2), repeat=3))
    p = {i: (1, int(2 in i)) for i in binary}
    q = {(2, 1, 1): (1, 0), (1, 2, 1): (0, 1), (1, 1, 2): (1, 1)}
    columns = [j for j in product((1, 2, 3), repeat=3) if j.count(1) == 2]
    assert len(columns) == 6
    for lam in product(range(5), repeat=3):
        if prune and lam.count(4) > 2:
            continue
        left, right, addr = {}, {}, {}
        for v, j in enumerate(columns):
            rows = [i for i in p if all(r == 1 or s != 1 for r, s in zip(i, j))]
            pos = [k for k in q if all(r == 1 or s == 1 for r, s in zip(k, j))]
            assert len(rows) == len(pos) == 2
            for h, unit in enumerate(((1, 0), (0, 1))):
                amps = solve(p[rows[0]], p[rows[1]], unit)
                left[h, v] = sum(w*weight(lam, 0, i, j) for w, i in zip(amps, rows))
            amps = solve(q[pos[0]], q[pos[1]], (1, 2))
            right[v] = sum(w*weight(lam, 1, j, k) for w, k in zip(amps, pos))
        for b, h in product(range(2), repeat=2):
            addr[b, h] = sum(q[k][b]*p[i][h]*weight(lam, 2, k, i) for k in q for i in p)
        assert sum(abs(v) for v in addr.values()) <= 2*2*2**3
        yield left, right, addr


def active():
    """Remove only terms with an identically zero leg, independently of a."""
    terms = list(small_forms(True))
    assert len(terms) == 124
    result = []
    for term in terms:
        x, y, z = [{k: w for k, w in leg.items() if w} for leg in term]
        if x and y and z:
            assert sum(map(abs, z.values())) < 16
            result.append((x, y, z))
    assert len(result) == 30
    return result


def pair(z, a, p):
    # p-th two-bit window of each signed magnitude.
    return sum(c*((abs(a[i]) >> (2*p+b)) & 1)*(-1 if a[i] < 0 else 1)
               for (b, i), c in z.items())


def lift(forms, a, p):
    """Generate both signed intermediate values. Index rows as (i,r)."""
    return [tuple(pair(z, a[r::2], p) for r in range(2)) for _, _, z in forms]


def paths(forms):
    # Each stage has two rows, six outputs. Expand the first address from
    # four signed magnitude bits using two copies of the second stage.
    for l, (x, v, _) in enumerate(forms):
        for k, (xx, vv, zz) in enumerate(forms):
            D = {(2*i+r, 6*j+s): x[i, j]*xx[r, s] for i, j in x for r, s in xx}
            for p in (0, 1):
                V = {6*e+f: v[e]*vv[f]*4**p for e in v for f in vv}
                yield (l, k, p), D, V, zz


def direction_tests(forms, fixed):
    # All independent two-bit inputs to the first level. This also tests
    # cancellation off the output diagonal on all 4 x 36 matrix units.
    addresses, separate = {}, {}
    negative = large = shared = False
    for a in product(range(4), repeat=4):
        c = lift(forms, a, 0)
        negative |= min(map(min, c)) < 0
        large |= max(abs(x) for row in c for x in row) >= 4
        got = Counter()
        h = {}
        for key, D, V, z in fixed:
            l, k, p = key
            h[key] = y = pair(z, c[l], p)
            assert -16 < y < 16
            if y:
                shared |= len(V) > 1
                for (i, j), w in D.items():
                    for e, v in V.items():
                        got[i, j, e] += y*w*v
        for i, j, e in product(range(4), range(36), range(36)):
            assert got[i, j, e] == (a[i] if j == e else 0)
        if a[0] < 2 and a[2] < 2 and a[1::2] == (0, 0):
            addresses[a[::2]] = h
        if a[0] < 2 and a[1] < 2 and a[2:] == (0, 0):
            separate[a[:2]] = h
    assert negative and large and shared
    # The first pairing across different intermediate inputs is additive.
    assert all(separate[1, 1][key]-separate[1, 0][key]
               -separate[0, 1][key]+separate[0, 0][key] == 0 for key, *_ in fixed)
    # Test an actual four-corner failure of affine dependence on raw bits.
    def defect(key):
        return (addresses[1, 1][key]-addresses[1, 0][key]
                -addresses[0, 1][key]+addresses[0, 0][key])
    bad = next(key for key, *_ in fixed if defect(key))
    print("256 queries, every coefficient. Nonlinear path and difference:", bad, defect(bad))


def tiled(forms, fixed):
    # A toy forced schedule. The real size test below uses the actual (4).
    u = 37
    K = u**4
    windows = range(((K-1).bit_length()+1)//2)
    rows, cols = range(0, u, 8), range(0, u, 36)
    queries = [[K-1]*u, [(i**5+K-1-19*i) % K for i in range(u)],
               [0]*(u-1)+[K-1]]
    expected = len(rows)*len(cols)*len(windows)*len(fixed)
    # After right multiplication by I+11^T each entry has magnitude at most
    # twice the absolute row mass. A single paid constant matrix suffices.
    offset = 1+2*15*max(sum(map(abs, D.values())) for _, D, _, _ in fixed)
    different = False
    for a in queries:
        padded = a+[0]*3
        got = Counter()
        constant, shift = Counter(), Counter()
        charged = 0
        for row, p in product(rows, windows):
            c = [lift(forms, padded[r:r+4], p) for r in (row, row+4)]
            for key, D, V, z in fixed:
                l, k, digit = key
                y = tuple(pair(z, block[l], digit) for block in c)
                assert len(y) == 2 and max(map(abs, y)) < 16
                different |= y[0] != y[1]
                for col in cols:
                    # One labeled index per path and tile, before looping over e.
                    charged += 1
                    nonzero = {(row+4*r+i, col+j): y[r]*w
                               for (i, j), w in D.items() for r in (0, 1)
                               if y[r] and row+4*r+i < u and col+j < u}
                    assert all(2*abs(v)*sum(map(abs, D.values())) < offset for v in y)
                    for e, v in V.items():
                        if col+e < u:
                            v *= 4**p
                            shift[col+e] += v*offset
                            constant[col+e] -= v  # coefficient of the common reading
                            for (i, j), w in nonzero.items():
                                got[i, j, col+e] += w*v
        assert charged == expected
        # Evaluate the right mix and common reading on every matrix unit.
        # The constant added to each measurement has total coefficient
        # -constant[e]. Test its cancellation and the inverse output map.
        for i in range(u):
            totals = [sum(got[i, j, e] for j in range(u)) for e in range(u)]
            for j in range(u):
                mixed = []
                for e in range(u):
                    raw = got[i, j, e]
                    assert raw == (a[i] if j == e else 0)
                    shifted = raw+totals[e]+shift[e]
                    mixed.append(shifted+constant[e]*offset)
                assert all((u+1)*mixed[e]-sum(mixed) == (u+1)*got[i, j, e]
                           for e in range(u))
    assert different
    print("Full labels at u=37, ragged in both directions,", expected,
          "toy paths plus common offset per query (forced off schedule)")


def schedule(u):
    t = (u**4-1).bit_length()
    assert 2**(t-1) < u**4 <= 2**t
    R = J = N = 1
    lengths = []
    while t >= 65536:
        lengths.append(t)
        d, m = (2*t-1).bit_length(), t//64
        M = m+2*d
        r = 2**m-(2*M+2)
        j = comb(M, m)*2**m
        assert 16*d < m and 32*M <= t and r > 0
        assert comb(2*d, d) >= 2*t
        assert 4*j <= 2**(2**m-r) and 4*j <= 2**t
        assert t*r*2**M < 2**(t//2)
        terms = [comb(M, h)*4**h for h in range(m, M+1)]
        assert terms[0] == j*2**m
        assert all(y*(m+1) <= x*8*d for x, y in zip(terms, terms[1:]))
        R *= r
        J *= j
        N *= sum(terms)
        t //= 2
    assert len(lengths) == len({k.bit_length() for k in lengths})
    g = (u.bit_length()-1)//(t+1)
    alphabet = 2**(t+1)-1
    assert alphabet**g <= u
    s = ((u+g*R-1)//(g*R))*((u+J-1)//J)*N if g else u*u
    fast = s < u*u
    reads, stored = (s, s*alphabet**g) if fast else (u*u, u*u)
    assert reads <= stored and stored+1 <= u**3
    return len(lengths), t, g, fast, (10000*reads)//(u*u)


if __name__ == "__main__":
    assert __debug__, "enable assertions"
    stages = active()
    fixed = list(paths(stages))
    direction_tests(stages, fixed)
    tiled(stages, fixed)
    for u in range(2, 4097):
        assert not schedule(u)[3]
    for exp in (16384, 32768, 65535, 65536, 131072, 262144):
        for shift in (-1, 0, 1):
            ans = schedule(2**exp+shift)
            print(f"u=2^{exp}{shift:+d}, depth,final,g,fast,floor(10000 reads/u²)={ans}")
