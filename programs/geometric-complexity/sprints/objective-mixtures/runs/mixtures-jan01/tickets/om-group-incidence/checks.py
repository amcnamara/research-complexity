"""Exact local checks for levels.md and incidence.md. No optimization."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from math import comb


COUNT = Counter()
MODES = tuple(product(range(2), repeat=2))
TINY = 10**80


def bits(n):
    return product((0, 1), repeat=n)


def loss(j, s, t):
    return t*(1-s) + (s-t)*j + comb(j, 2)


def scaled_entry(r, v, s, t, i, j):
    return 2*t*(1-s) + r*(s-t)*(v[i]+v[j]) + r*(r-1)*v[i]*v[j]


def direct():
    for r in (2, 3):
        for v in bits(3*r):
            for s, t in MODES:
                for mask in combinations(range(3*r), r):
                    j = sum(v[i] for i in mask)
                    value = sum(scaled_entry(r, v, s, t, i, l)
                                for i, l in combinations(mask, 2))
                    assert value == r*(r-1)*loss(j, s, t) >= 0
                    COUNT["direct"] += 1


def det3(a, b, c):
    return sum(a[i]*(b[(i+1) % 3]*c[(i+2) % 3] - b[(i+2) % 3]*c[(i+1) % 3])
               for i in range(3))


def probes():
    # Signed minors give the orthogonality test on all full-rank restrictions.
    for rows in product(tuple(bits(4)), repeat=3):
        z = [(-1)**i * det3(*(a[:i]+a[i+1:] for a in rows)) for i in range(4)]
        if not any(z):
            COUNT["degenerate_probes"] += 1
            continue
        squares = [sum(a*b for a, b in zip(z, row))**2 for row in rows]
        norm = sum(x*x for x in z)
        assert squares == [0, 0, 0] and norm > 0
        # m times the unnormalized reading on a diagonal stage and additions.
        for delta, weights in [(0, (1,)*3), (1, (0,)*3), (TINY, (1, 2, TINY))]:
            val = delta*norm + 12*sum(a*b for a, b in zip(squares, weights))
            assert F(val, norm) == delta
            COUNT["probe_readings"] += 1


def tied_rows():
    # Actual direct r-masks at the filler anchor, no stage mass.
    r, t = 48, 16
    anchor = (1 << r)-1
    filler = (1 << (r-t-1))-1
    masks = [filler | (1 << (r+h)) |
             sum(1 << (r+4+2*i+((i >> h) & 1)) for i in range(t))
             for h in range(3)]
    assert all(a.bit_count() == r and a < 1 << (3*r) for a in masks)
    assert [((a >> r) & 15) for a in masks] == [1, 2, 4]
    for word in bits(t):
        v = 1 | sum(1 << (r+4+2*i+b) for i, b in enumerate(word))
        assert loss((v & anchor).bit_count(), 0, 1) == 0
        values = [loss((v & a).bit_count(), 0, 1) for a in masks]
        assert values == [comb(sum(b == ((i >> h) & 1)
                                   for i, b in enumerate(word)), 2) for h in range(3)]
        # Equal additions of weight 1/TINY. Compare all three faces separately.
        assert 0 < F(sum(values), TINY) <= F(3*comb(t, 2), TINY)
        COUNT["anchor_ties"] += 1
        COUNT["individual_zero_losses"] += values.count(0)


def list_scores(d, threshold5, unit, classes):
    """Evaluate the indicated subset of class names. Scores in units of 1/5."""
    s = [[threshold5-5*x for x in row] for row in d]
    c = [unit] + [-unit]*8
    first = []
    for i, row in enumerate(s):
        r = min((-x for x in row[:i]), default=unit)
        first.append([min(r, c[h], -c[h+1]) for h in range(8)])
        c = [unit]+[max(c[h+1], min(c[h], r)) for h in range(8)]
    return [max((min(s[i][j], a[h]) for i, a in enumerate(first) for h in classes),
                default=-unit) for j in range(len(d))]


def table(labels, weights, u, noise):
    # Integer readings divided by M. The implicit base has mass 2^18*u/M.
    # Error tests include tables outside the actual mixture family.
    M = max(1, sum(weights)+(u << 18))
    d = [[sum(w for h, w in enumerate(weights) if x[h] != y[h]) +
          (noise(i, j)*u if i != j else 0)
          for j, y in enumerate(labels)] for i, x in enumerate(labels)]
    values = sum(d, [])
    R = [max(values)]
    for _ in range(7):
        R.append(max(min(v, R[-1]-v) for v in values))
    last = None
    dropped = 0
    for h, w in enumerate(weights):
        if w > 2*sum(weights[:h])+8*u:
            last = h
        if last is None:
            dropped += w
            continue
        assert 0 < w <= 25*weights[last]
        keys = [x[last:] for x in labels]
        unique = list(dict.fromkeys(keys))
        if len(unique) == 1:
            f = [5*M*(2*labels[0][h]-1)]*len(keys)
        else:
            B = min(d[i][j] for i, x in enumerate(keys) for j, y in enumerate(keys)
                    if x != y)
            assert B > 7*u
            idx = next(i for i, r in enumerate(R) if B <= r < 2*B)
            COUNT["latest_index"] = max(COUNT["latest_index"], idx)
            threshold5 = (3 if 2*R[idx] < 3*B else 2)*R[idx]
            classes = [j for j, a in enumerate(unique) if a[h-last]]
            f = list_scores(d, threshold5, 5*M, classes)
        for a, score in zip(labels, f):
            assert (2*a[h]-1)*100*score >= w
            COUNT["margins"] += 1
    assert dropped <= 104*u <= 128*u
    COUNT["full_prefix_charge"] += bool(u and dropped == 104*u)
    COUNT["tables"] += 1


def levels():
    pts = list(bits(3))
    repeated = [pts[i] for i in [4, 2, 3, 4, 0, 7, 1, 6, 5, 3]]
    test_values = [0, 1, 2, 7, 8, 9, 23, 24, 25, 72, 73, 74, TINY, TINY*TINY]
    for w in combinations_with_replacement(test_values, 3):
        for u, noise in [(0, lambda i, j: 0), (1, lambda i, j: 1),
                         (1, lambda i, j: -1), (1, lambda i, j: (i+j) % 3-1)]:
            table(repeated, w, u, noise)
    for w in [(1, 1, 1), (1, TINY, TINY**2), (0, 0, 20)]:
        for pts in [[(1, 0, 1)]*3, [(0, 0, 0), (1, 1, 0)]]:
            table(pts, w, 0, lambda i, j: 0)


def reserve():
    # One exact triple of color coordinates, each of 64 joint bins used once.
    colors = list(product(range(4), repeat=3))
    for signs in bits(3):
        oriented = [tuple(3-c if e else c for c, e in zip(x, signs)) for x in colors]
        high = [x for x in oriented if min(x) >= 2]
        low = [x for x in oriented if max(x) < 2]
        assert len(high) == len(low) == 8
        assert F(len(high)*len(low), 64*63) >= F(4096, 2**20)
        COUNT["oriented_triples"] += 1
    for b in range(3, 257):
        assert 2048*(b-1)*(b-2) - 4*comb(b, 2) >= 512*(2*b-1)
        for j in range(b+1):
            assert b*loss(j, 0, 1) >= 3*comb(j, 3)
            COUNT["triple_bounds"] += 1


def columns():
    # Seven bits, last six in three selector pairs. These are local brackets
    # with arbitrary binary substitutions, including inconsistent columns.
    k = 7
    for partial in [False, True]:
        for a in [(1, 0, 1, 1, 1, 0, 0), (0, 1, 1, 0, 1, 1, 0)]:
            for choice in bits(1 if partial else k):
                y = choice+a[len(choice):]
                e = [int(i != j) for i, j in zip(a, y)]
                for v in bits(k):
                    selected = [i for i, x in enumerate(v) if x]
                    b = len({(i-1)//2 for i in selected if i})
                    j = sum(a[i] for i in selected)
                    l = sum(y[i] for i in selected)
                    pairs = [e[i]+e[h]+(a[i]*a[h]-y[i]*y[h])*v[i]*v[h]
                             for i, h in combinations(range(k), 2)]
                    for s, t in MODES:
                        singles = [e[i]+(s-t)*(a[i]-y[i])*v[i] for i in range(k)]
                        W = 2*b-1 if b >= 3 and (s, t) == (0, 1) else 0
                        extra = W if partial else 0
                        remainder = loss(l, s, t)+extra
                        if partial and b >= 3:
                            R = v[0]*y[0]
                            Y = l-R
                            coeff = R+s-t
                            base = loss(R, s, t)+W
                            if coeff < 0:
                                q = sum(v[1:])
                                assert base+coeff*Y == (2*b-q)+(q-Y) >= 0
                                COUNT["miss_cases"] += 1
                            assert base+coeff*Y+comb(Y, 2) == remainder
                        assert min(pairs+singles+[remainder]) >= 0
                        assert loss(j, s, t)+extra+k*sum(e) == remainder+sum(pairs)+sum(singles)
                        COUNT["columns"] += 1
                        COUNT["changed_columns"] += any(e)


def marked():
    # Direct y_V, one representative V per size. Verify the exposed segment
    # directions and that the common translated witnesses keep the margin.
    for r in (4, 5, 6, 8):
        u = r//2
        v = tuple(int(i < u) for i in range(3*r))
        layers = [Counter(), Counter()]
        sizes = [0, 0]
        for a in combinations(range(2*r), r):
            j = sum(v[i] for i in a)
            if j <= 1:
                sizes[j] += 1
                layers[j].update(combinations(a, 2))
        eta = (F((r-1)*(3*r-8), 3*(2*r-u)*(2*r-u-1)), F(4*(r-1), 3*u*(2*r-u)), F(0))
        mass = pairing = F(0)
        for i, j in combinations(range(3*r), 2):
            y = (4*F(layers[1][i, j], sizes[1])-F(layers[0][i, j], sizes[0]))/3
            assert y == (eta[v[i]+v[j]] if j < 2*r else 0)
            mass += y
            pairing += y*F(scaled_entry(r, v, 0, 1, i, j), r*(r-1))
            COUNT["bank_pairs"] += 1
        assert mass == comb(r, 2) and pairing == -F(1, 3)
        for c in eta:
            assert c-c*mass/comb(r, 2) == 0
            for gap in (0, 1, TINY):
                assert -pairing+F(gap, TINY) >= F(1, 3)
                COUNT["retained_margins"] += 1


if __name__ == "__main__":
    direct()
    probes()
    tied_rows()
    levels()
    reserve()
    columns()
    marked()
    for key, val in sorted(COUNT.items()):
        print(key, val)
