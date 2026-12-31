"""Checks of the fixed-count scheme. Exact arithmetic throughout."""
from collections import Counter
from itertools import product
from math import comb, prod

# Entry names are their two indices. Put the minus sign on the fifth A form.
TERMS = (
    ({11: 1, 12: 1}, {21: 1, 11: 1}, {11: 1}),
    ({11: 1, 13: 1}, {31: 1}, {11: 1, 21: -1}),
    ({11: 1, 22: 1}, {21: 1, 12: -1}, {12: 1}),
    ({11: 1, 23: 1}, {31: 1, 12: 1}, {12: 1, 21: 1}),
    ({11: -1}, {21: 1, 31: 1}, {11: 1, 12: 1}),
)


def check_surplus():
    triples = product((11, 12, 13, 22, 23), (11, 12, 21, 31), (11, 12, 21, 22))
    surplus = {}
    coeff = {}
    for a, b, c in triples:
        i, j = divmod(a, 10)
        h, k = divmod(b, 10)
        l, r = divmod(c, 10)
        val = sum(x.get(a, 0)*y.get(b, 0)*z.get(c, 0) for x, y, z in TERMS)
        coeff[a, b, c] = val
        if (i, j, k) == (r, h, l):
            assert val == 1
        elif val:
            assert 2*((h == 1)-(j == 1))+(l == 2)-(k == 2) > 0
            surplus[a, b, c] = val
    assert surplus == {(12, 11, 11): 1, (13, 31, 21): -1, (22, 12, 12): -1,
                       (23, 31, 21): 1, (23, 12, 12): 1, (23, 12, 21): 1}
    # Insert one surplus term at the true proportions M=m+2d. All other
    # factors are matching triples, so the desired trace coefficient is zero.
    for d, mult in product((1, 2, 9), (8, 10)):
        rest = [(11, 12, 21)]*d + [(11, 11, 11)]*d + [(12, 21, 11)]*(mult*d-1)
        for bad in ((12, 11, 11), (13, 31, 21)):
            factors = [bad]+rest
            assert len(factors) == (mult+2)*d
            assert prod(coeff[triple] for triple in factors) == surplus[bad]
            j = sum(a % 10 == 1 for a, _, _ in factors)
            h = sum(b // 10 == 1 for _, b, _ in factors)
            k = sum(b % 10 == 2 for _, b, _ in factors)
            l = sum(c // 10 == 2 for _, _, c in factors)
            assert (j, h, k, l) == (2*d, 2*d+(bad[0] == 12), d, d+(bad[0] == 13))
    print("80 base coefficients, six surplus terms, twelve one-restriction failures")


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


def check_tiles(prune):
    forms = list(small_forms(prune))
    assert len(forms) == 125-int(prune)
    # Each coefficient of the contraction, after both inverse maps.
    for b, h, r, v, w in product(range(2), range(2), range(2), range(6), range(6)):
        assert sum(x[r, v]*y[w]*z[b, h] for x, y, z in forms) == (
            2**b if (h, v) == (r, w) else 0)
    # Two 2-row slices and six columns per tile. u=7 has two ragged ends.
    u = 7
    queries = [[0]*u, [3]*u, [0, 1, 2, 3, 2, 1, 0], [3, 0, 3, 0, 3, 0, 3]]
    queries += [[2**b if i == h else 0 for i in range(u)] for b in range(2) for h in range(u)]
    negative = shared = False
    for a in queries:
        padded = a+[0]
        slots = {}
        for row, col, leaf in product((0, 4), (0, 6), range(len(forms))):
            addr = forms[leaf][2]
            y = tuple(sum(c*((padded[row+2*r+h] >> b) & 1)
                          for (b, h), c in addr.items()) for r in range(2))
            assert all(abs(v) <= 32 for v in y)
            negative |= min(y) < 0
            slots[row, col, leaf] = y
        assert len(slots) == 4*len(forms)
        got = Counter()
        for (row, col, leaf), y in slots.items():
            left, right, _ = forms[leaf]
            reading = {(row+2*r+h, col+v): y[r]*c for (h, v), c in left.items()
                       for r in range(2) if row+2*r+h < u and col+v < u and y[r]*c}
            dec = {col+w: c for w, c in right.items() if col+w < u and c}
            shared |= bool(reading) and len(dec) > 1
            for (i, j), c in reading.items():
                for e, d in dec.items():
                    got[i, j, e] += c*d
        for i, j, e in product(range(u), repeat=3):
            assert got[i, j, e] == (a[i] if j == e else 0)
    assert negative and shared
    print(len(forms), "leaves, 288 contraction coefficients and 18 queries on every W coordinate")


def check_pruning():
    # A non-one column index needs a term other than the last at that position.
    for M in range(1, 7):
        hist = Counter()
        for lam in product(range(5), repeat=M):
            active = sum(any(a % 10 != 1 for a in TERMS[s][0]) for s in lam)
            hist[active] += 1
        assert all(hist[i] == comb(M, i)*4**i for i in range(M+1))
    for d in range(1, 101):
        M, m = 12*d, 10*d
        terms = [comb(M, i)*4**i for i in range(m, M+1)]
        assert all(5*b < 4*a for a, b in zip(terms, terms[1:]))
        assert terms[0] <= sum(terms) <= 5*terms[0]
    print("surviving-term counts through M=6 and geometric bounds through d=100")


def counts(u, prune):
    # Exact ceilings via bit lengths. The cap applies to the actual parameters.
    t = (u**4-1).bit_length()
    d = (2*t-1).bit_length()
    M = (12 if prune else 10)*d
    m = M-2*d
    R = 2**(m-1)
    J = comb(M, m)*2**m
    N = sum(comb(M, i)*4**i for i in range(m, M+1)) if prune else 5**M
    if prune:
        assert 2*R*J <= N <= 10*R*J
    H = t*R*2**M
    base = 2*H+1
    g = u.bit_length()//(base.bit_length()-1)
    while base**g > u:
        g -= 1
    assert base**g <= u < base**(g+1)
    assert 2**(t-1) < u**4 <= 2**t and 2**(d-1) < 2*t <= 2**d
    assert comb(2*d, d) >= 2*t
    # Sufficient for existence. This does not instantiate enormous maps.
    span = (2*J).bit_length() <= min(R, t)
    s = ((u+g*R-1)//(g*R))*((u+J-1)//J)*N if g else u**2
    fast = span and g > 0 and s < u**2
    stored, used = (s*base**g, s) if fast else (u**2, u**2)
    assert stored+1 <= u**3
    return t, d, g, fast, (10000*used)//(u**2)


if __name__ == "__main__":
    assert __debug__, "enable assertions"
    check_surplus()
    check_pruning()
    for prune in (False, True):
        check_tiles(prune)
        for u in range(2, 4097):
            counts(u, prune)
        for exp in (4096, 8192, 16384, 32768):
            for step in (-1, 0, 1):
                ans = counts(2**exp+step, prune)
                if exp >= 16384:
                    assert ans[3]
                print(f"u=2^{exp}{step:+d}, (t,d,g,fast,floor(10000 reads/u²))={ans}")
