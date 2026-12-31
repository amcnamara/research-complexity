"""Exact adverse tests for heights.md. No optimization library or random data."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb

SIGNS = tuple(product((-1, 0, 1), repeat=2))
WORDS = tuple(product(range(2), repeat=2))
PAIRS = tuple(combinations(range(3), 2))


def weights(t, reserve):
    b, slopes = [], []
    for j in range(t):
        b.append(2 * (1 << j) * sum(slopes) + reserve)
        slopes.append(2 * b[j])
    return b, slopes


def costs(g, pairs, b, slopes):
    return sum(b[j] * x for j, x in enumerate(g)) + sum(
        (1 << i) * slopes[j] * y for (i, j), y in pairs.items())


def code(digits):
    return sum((1 << i) * x for i, x in enumerate(digits))


def intervals(g):
    return [tuple(range(max(0, g[i] + g[j] - 4), min(g[i], g[j]) + 1))
            for i, j in PAIRS]


def fractional_digits():
    # Use quarter-mass units for the challenger. All admissible pair tables
    # are enumerated by the 11 entry once the means are fixed.
    b, slopes = weights(3, 1)
    n, inconsistent = 0, 0
    for g in product(range(5), repeat=3):
        for hh in product(*intervals(g)):
            pairs = dict(zip(PAIRS, hh))
            s = costs(g, pairs, b, slopes)
            # A missing probability for 111 shows no joint table exists.
            lo = max(0, hh[0] + hh[1] - g[0], hh[0] + hh[2] - g[1],
                     hh[1] + hh[2] - g[2])
            hi = min(*hh, 4 - sum(g) + sum(hh))
            inconsistent += lo > hi
            for e in product(range(2), repeat=3):
                exact = {(i, j): e[i] * e[j] for i, j in PAIRS}
                slope = sum(a * x for a, x in zip(slopes, e))
                excess = (s - 4 * costs(e, exact, b, slopes)
                          - slope * (code(g) - 4 * code(e)))
                margin = sum((1 + (1 << j) * sum(slopes[:j]))
                             * abs(g[j] - 4 * e[j]) for j in range(3))
                assert excess >= margin
                n += 1
    assert F(1 + 4 + 16, 2) < 6 * F(7, 2) - 9
    print("quarter digit comparisons", n, "inconsistent challengers", inconsistent)


def controls():
    for u in (4, 8, 16, 32, 64, 128):
        k, h, cap = u**4, u // 2, u**3
        assert u * u**2 == cap and u <= u**2
        assert comb(cap, 3*u) >= k**u
        assert u * cap**h * k**h < k**u
        assert u * (h+1) // u == h+1
    # Test the small-family control on the full 2-by-2 tabulation budget.
    queries = ((0, 1), (1, 0), (15, 15), (15, 0))
    store = [tuple(a[i//2] if i % 2 == j else 0 for i in range(4))
             for a in queries for j in range(2)]
    assert len(store) == 2**3
    for a, (left, right) in zip(queries, zip(store[::2], store[1::2])):
        for row, col in product(range(2), repeat=2):
            assert (left, right)[col][2*row+col] == a[row]
    print("three controls", "6 sizes and a full small tabulation")


# A small all-dense cancellation table. This tests the identities and
# outside-price reasoning. Its many alternatives exceed the tiny size cap.
# Each record is a left vector, a right vector, an address form, and the
# two endpoints of its address set. Matrices below are multiplied by 6.
GROUPS = tuple((left, (1, sign), addr, low, high)
               for left, addr, low, high in [
                   ((1, -1), (1, -2), -30, 15), ((2, 1), (1, 1), 0, 30)]
               for sign in (-1, 1)) + (((0, 0), (4, 0), (0, 0), 0, 0),)
K0 = 128
M = 1 + 2 * (2 * K0 * 4 * 21 + (2*31 + 2*15) * 8)
# One-norm of each digit address, including both signs.
C1 = 4 * M * 2 * (45**2 + 30**2)
# Bound the sum of absolute cross coefficients using the unreduced square.
C3 = 2 * M * 2 * (45**2 + 30**2)
H = C1 + M + C3
B, L = weights(4, H)
INDICES = tuple(product(range(2), range(4)))
EDGES = tuple(combinations(INDICES, 2))


def matrix6(group, h):
    left, right, _, lo, hi = group
    assert lo <= h <= hi
    offset = -66 if lo == hi else 66
    return tuple(offset + h * left[i] * right[j] for i, j in product(range(2), repeat=2))


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def address(group, a):
    return dot(group[2], a)


def six(v):
    return tuple(6*x for x in v)


def form(matrix, x, y):
    return sum(c * x[k//2] * y[k % 2] for k, c in enumerate(matrix))


def bits(a):
    return {(p, j): (a[p] >> j) & 1 for p, j in INDICES}


def totals(g):
    return tuple(code(g[p, j] for j in range(4)) for p in range(2))


def reference(beta, table):
    """Pseudo-expectation of F(e)-t(e).a(e), and the two mean slopes."""
    intercept = sum(B[j] * beta[p, j] for p, j in INDICES)
    intercept -= sum(L[j] * (1 << j) * beta[p, j] for p, j in INDICES)
    intercept -= sum((1 << j) * L[i] * table[(p, i), (q, j)]
                     for (p, i), (q, j) in EDGES if p == q)
    for group in GROUPS:
        coef = {(p, i): group[2][p] * (1 << i) for p, i in INDICES}
        square = sum(coef[k]**2 * beta[k] for k in INDICES)
        square += 2 * sum(coef[k]*coef[l]*table[k, l] for k, l in EDGES)
        intercept += 2*M*square
    return intercept, tuple(sum(L[j] * beta[p, j] for j in range(4)) for p in range(2))


def digit_cost(g, pair):
    return (sum(B[j] * g[p, j] for p, j in INDICES) +
            sum((1 << i)*L[j]*pair[(p, i), (q, j)]
                for (p, i), (q, j) in EDGES if p == q))


def translate(a, tau, z):
    """Compare all entries of the two selected matrices to the target."""
    xmatrix, ymatrix = [], []
    for v, out in ((tuple(tau*x for x in a), xmatrix), (z, ymatrix)):
        terms = []
        for group in GROUPS:
            b = dot(group[1], v)
            h = address(group, a)
            assert not tau or abs(b) < K0*tau
            terms.append(tuple(b*d for d in matrix6(group, h)))
        out.extend(sum(row) for row in zip(*terms))
        assert tuple(out) == six(a[i] * v[j] for i, j in product(range(2), repeat=2))
    return xmatrix, ymatrix


def leak(a):
    # Remove balanced mass and place half on each neighbor, leaving the
    # original signed total at the true address in both copies. Verify
    # hidden and native contributions and strict objective increase.
    for group in GROUPS:
        h = address(group, a)
        if group[3] < h < group[4]:
            for v in (a, (1, 0), (0, -1)):
                b = dot(group[1], v)
                entries = [(h, F(1, 2), b), (h-1, F(1, 4), 0), (h+1, F(1, 4), 0)]
                assert all(abs(d) < K0*m for _, m, d in entries)
                assert sum(m for _, m, _ in entries) == 1
                assert sum(k*m for k, m, _ in entries) == h
                assert sum(d for _, _, d in entries) == b
                for j in range(4):
                    assert sum(matrix6(group, k)[j]*d for k, _, d in entries) == b*matrix6(group, h)[j]
                assert sum(M*k*k*m for k, m, _ in entries) - M*h*h == F(M, 2)
            return 1
    return 0

def selected():
    count = ties = same = 0
    for group in GROUPS:
        for h in range(group[3], group[4]+1):
            assert all(0 < abs(c) <= 6*21 for c in matrix6(group, h))
    for a in product(range(16), repeat=2):
        e = bits(a)
        pair = {(i, j): e[i] * e[j] for i, j in EDGES}
        cost = digit_cost(e, pair) + 2*M*sum(address(group, a)**2 for group in GROUPS)
        intercept, slopes = reference(e, pair)
        assert intercept + dot(slopes, a) == cost
        same += leak(a)
        for z, extra in product(SIGNS, (0, 1)):
            norm = sum(map(abs, z))
            tau = norm + extra
            l = int(extra == 0)
            v = tuple((1 + l)*j for j in z)
            assert tau*cost + norm == tau*(intercept + dot(slopes, a) - l) + dot(v, z)
            assert (l == 0) == (extra > 0)
            for j, sign in product(range(2), (-1, 1)):
                assert (1 + l - sign*v[j] == 0) == (sign*z[j] > 0)
            xx, xy = translate(a, tau, z)
            for x, y in product(WORDS, repeat=2):
                val = dot(a, x)
                out = dot(z, y)
                block = form(xy, x, y) - form(xx, x, x)
                assert block == 6 * val * (out - tau*val)
                for reg in range(32):
                    d = val-reg
                    score = -tau*d*d + d*out
                    assert score <= 0
                    assert 6*score == block + 6*reg*(2*tau*val-tau*reg-out)
                    if not score and d:
                        assert not extra
                        ties += int(tau != 0)
            count += 1
    print("selected tests", count, "extra nonzero boundary winners", ties,
          "queries with price-preserving leakage", same)
    assert same and ties


def outside():
    # Both signs of each output and lambda_0 have positive mass at once.
    # lambda_0=1/4, (+,-) masses (1/4,1/8) and (1/8,1/4).
    z, outmass = (F(1, 8), F(-1, 8)), F(3, 4)
    count = positive = 0
    beta = {k: F(1, 2) for k in INDICES}
    bpair = {edge: 0 for edge in EDGES}  # inconsistent even on three bits
    intercept, slopes = reference(beta, bpair)
    for case, vals in enumerate(product((0, F(1, 2), 1), repeat=4)):
        for flip in (False, True):
            g = {(p, j): vals[j] if not p else (1-vals[3-j] if flip else vals[(j+1) % 4])
                 for p, j in INDICES}
            pair = {(i, j): max(0, g[i] + g[j] - 1) for i, j in EDGES}
            c = totals(g)
            bound = digit_cost(g, pair) + outmass
            mat = [[0]*4, [0]*4]
            for it, group in enumerate(GROUPS[:-1]):
                lo, hi = group[3:]
                frac = F(address(group, c)-lo, hi-lo)
                assert 0 <= frac <= 1
                bound += 2*M*(lo**2*(1-frac)+hi**2*frac)
                for side, arg in enumerate((c, z)):
                    b = dot(group[1], arg)
                    # Opposite endpoint signs can distort the price despite
                    # exact total signed mass and exact address moment.
                    shift = (-1)**(case+it+side)*64*frac*(1-frac)
                    right = frac*b + shift
                    left = b-right
                    assert abs(left) <= K0*(1-frac) and abs(right) <= K0*frac
                    for j in range(4):
                        mat[side][j] += (matrix6(group, lo)[j]*left + matrix6(group, hi)[j]*right)/6
            for side, arg in enumerate((c, z)):
                # Offset group at address zero.
                for j in range(4):
                    mat[side][j] -= 11*dot(GROUPS[-1][1], arg)
            maximum = 0
            for x, y in product(WORDS, repeat=2):
                square = form(mat[0], x, x)
                mixed = form(mat[1], x, y)
                tilt = 2*dot(c, x)-dot(z, y)
                maximum = max(maximum, max(reg*(tilt-reg) for reg in range(32)) + mixed - square)
            positive += maximum > 0
            # The unit-mass lambda surplus cancels on both sides here at
            # l=0, v=0. Each bit pays expected mismatch 1/2.
            assert bound - intercept - dot(slopes, c) - 2*maximum >= outmass + 4
            count += 1
    print("outside mixtures", count, "with positive correlation support", positive)
    assert positive


def physical_gap():
    triangle = ((0, 0), (1, 0), (1, 1))
    rectangle = tuple(product((-123, 123), repeat=2))
    for shape, expected in ((triangle, 1), (rectangle, 0)):
        def h(v):
            return max(dot(x, v) for x in shape)
        assert h((-1, 0)) + h((0, 1)) - h((-1, 1)) == expected


def dense_at_cap():
    u = 4
    common = (1,) * u**2
    dense = [tuple(1 + int(i == j) for j in range(u*u)) for i in range(u*u)] + [common]
    assert len(dense) <= u**3 and all(all(row) for row in dense)
    for a in product((0, 1, u**4-1), repeat=u):
        for j in range(u):
            coeff = [a[k//u] if k % u == j else 0 for k in range(u*u)] + [-sum(a)]
            assert all(dot(coeff, col) == coeff[k] for k, col in enumerate(zip(*dense)))
    print("dense cubic-cap example", len(dense), "rows on one list,", 3**u, "queries")

def retained():
    # Retained points need not be correlation points. Use entries of both
    # signs, and values outside [0,1], to test low-register compensation.
    x = (F(2, 5), F(-3, 2), F(-3, 2), F(7, 3))
    y = (F(-1, 2), F(6), F(-2, 3), F(1, 5))
    count = 0
    for a in product(range(16), repeat=2):
        low = -form(x, a, a)
        lowy = tuple(form(y, a, v) for v in ((1, 0), (0, 1)))
        for z, extra in product(SIGNS, (0, 1)):
            tau = sum(map(abs, z)) + extra
            xx, xy = translate(a, tau, z)
            assert dot(xy, y) - dot(xx, x) - 6*(tau*low + dot(z, lowy)) == 0
            count += 1

    # Triangle on the retained side. Give doubled upper or lower endpoints
    # of each local pair for every vector of half-integral singleton means.
    assignments = tuple(product((0, 1), repeat=3))
    balanced = gaps = 0
    for signs in product((-1, 0, 1), repeat=3):
        switch = any(all(s*flip[i]*flip[j] >= 0 for s, (i, j) in zip(signs, PAIRS))
                     for flip in product((-1, 1), repeat=3))
        for singles in product((-1, 0, 1), repeat=3):
            local = max(dot(singles, v) + sum(
                s*(min(v[i], v[j]) if s > 0 else max(0, v[i]+v[j]-2))
                for s, (i, j) in zip(signs, PAIRS)) for v in product(range(3), repeat=3))
            true = max(dot(singles, v) + sum(
                s*v[i]*v[j] for s, (i, j) in zip(signs, PAIRS)) for v in assignments)
            assert local >= 2*true
            if switch:
                assert local == 2*true
                balanced += 1
            gaps += local > 2*true
    assert gaps
    actual_cuts = [tuple(int(w[i] != w[j]) for i, j in PAIRS) for w in assignments]
    for vectors, expected in ((actual_cuts, 1), (actual_cuts + [(1, 1, 1)], 0)):
        assert (max(x+z for x, _, z in vectors) + max(y for _, y, _ in vectors)
                - max(map(sum, vectors))) == expected
    print("compensated prices", count, "balanced comparisons", balanced,
          "strict gaps on other signs", gaps)


if __name__ == "__main__":
    controls()
    dense_at_cap()
    fractional_digits()
    selected()
    outside()
    physical_gap()
    retained()
