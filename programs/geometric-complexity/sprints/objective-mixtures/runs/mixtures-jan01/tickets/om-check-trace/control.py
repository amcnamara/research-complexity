"""Exact finite controls for the conditional trace comparison at r=3.

The trace arrays and the clearance polytope are separate controls. No
procedure for constructing the assumed systems or finding certificates
is used. All feasibility and contradiction witnesses below are explicit.
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb

K = frozenset(range(9))
E = tuple(combinations(range(9), 2))
LAWS = tuple(frozenset(t) for t in combinations(range(9), 3))
MASKS = tuple(frozenset(t) for t in [(0, 6, 7), (0, 1, 6), (2, 3, 8), (6, 7, 8)])
BIG = 10**70
H0 = 12*len(E)
C = 16*H0+2
FULL = (BIG*C**3, C**2, C, 1)
EARLY = (BIG*C, 1)


def vector(A):
    return tuple(int(i in A and j in A) for i, j in E)


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def norm(a):
    return max(map(abs, a))


def loss(j):
    return 1-j+comb(j, 2)


def words():
    result = []
    for s, t, *g in product((0, 1), repeat=11):
        V = frozenset(i for i in K if g[i])
        b = tuple(2*t*(1-s)+3*(s-t)*(g[i]+g[j])+6*g[i]*g[j] for i, j in E)
        assert sum(map(abs, b)) <= H0
        result.append((s, t, V, b))
    return result


def trace(all_words, length, adverse=False):
    # Work with the unnormalized price. The first multiplier is not integral.
    weights = FULL if length == 4 else EARLY
    atoms = list(map(vector, MASKS[:length]))
    if adverse:
        assert length == 4
        atoms[-1] = vector({4, 7})  # one unit edge instead of a triangle
    u = tuple(dot(e, weights) for e in zip(*atoms))
    templates = [tuple(BIG*v for v in atoms[0]), *atoms[1:]]
    bits = [1]*length
    if length == 2:
        templates.extend(vector(A) for A in MASKS[2:])
        bits.extend([F(1, 3), F(2, 7)])
    decoded = [tuple(bit*v for v in a) for bit, a in zip(bits, templates)]
    residual = u
    digits = []
    for i, digit in enumerate(decoded):
        scale = norm(residual)
        if scale == 0:
            break
        assert bits[i] == 1
        digits.append(digit)
        q = F(BIG*C+1, C) if i == 0 else 1
        residual = tuple(q*v-scale*a for v, a in zip(residual, digit))
        assert C*norm(residual) == (scale if i+1 < length else 0)
        # The earlier multipliers are C^(i-j). Check the whole box.
        center = tuple(sum(C**(i-j)*digits[j][e] for j in range(i+1))
                       for e in range(len(E)))
        y = tuple(F(v, C**(length-1-i)) for v in u)
        delta = tuple(x-v for x, v in zip(y, center))
        assert delta == tuple(v/scale for v in residual)
        assert C*norm(delta) <= 1
    assert norm(residual) == 0
    assert len(digits) == length
    assert all(0 < p < 1 for p in bits[length:])

    histogram = [0]*(length+1)
    negative = []
    for s, t, V, b in all_words:
        readings = [dot(b, v) for v in digits]
        first = next((i for i, a in enumerate(readings) if a), length)
        histogram[first] += 1
        actual = dot(b, u)
        if first == length:
            assert actual == 0
        else:
            assert actual*readings[first] > 0
        if actual < 0:
            negative.append(V)
            assert adverse and (s, t) == (0, 1) and first == 3 and len(V) > 2
        if (s, t) == (0, 1):
            if V == frozenset(range(6)):
                assert actual == (-1 if adverse else (6 if length == 4 else 0))
            if V == frozenset(range(1, 6)):
                assert first == 0 and readings[0] == 6*BIG
    if adverse:
        assert min(map(len, negative)) == 3
    print("length, adverse, first digits then zero, negatives",
          length, adverse, histogram, len(negative))


def subsets(D, bound):
    for size in range(min(len(D), bound)+1):
        yield from map(frozenset, combinations(sorted(D), size))


def primal(y, U, D, ell, lam):
    # Directly check the projected rows and every sign they imply.
    assert not U & D and min(y) >= 0
    assert all(S <= D and len(S) <= ell and m >= 0 for S, m in lam.items())
    p = [F(sum(a for a, e in zip(y, E) if i in e), 2) for i in range(9)]

    def value(W):
        return F(sum(y), 3)-sum(p[i] for i in W)+dot(y, vector(W))

    assert sum(lam.values()) <= value(U)
    for i in D:
        need = p[i]-sum(a for a, e in zip(y, E) if i in e and U.intersection(e))
        assert sum(m for S, m in lam.items() if i in S) >= need
    for e, a in zip(E, y):
        assert sum(m for S, m in lam.items() if set(e) <= S) <= a
    for W in subsets(D, len(D)):
        lower = sum(m*loss(len(S & W)) for S, m in lam.items())
        assert value(U | W) >= lower >= 0
    return 1


def contradiction(center, U, ell):
    # At prefix one, D is the complement of U, and U is empty or one
    # label outside the first mask. Add ell copies of the mass row and
    # one of each enabled demand row. Pair bounds have multiplier zero.
    assert len(U) <= 1 and not U & MASKS[0] and ell in (1, 2)
    D = K-U
    for S in subsets(K, ell):
        coeff = ell-len(S & D)
        negative_lambda_weight = coeff
        assert negative_lambda_weight >= 0
        assert coeff-negative_lambda_weight == 0
    rhs = 0
    for e, digit in zip(E, center):
        constant = F(1, 3)-F(len(U.intersection(e)), 2)
        singles = sum(F(int(i in e), 2)-int(i in e and bool(U.intersection(e))) for i in D)
        coeff = singles-ell*constant
        assert coeff == (3-ell)*constant
        # Cancel y_e with nonnegative multiples of the two box rows.
        lower, upper = max(0, coeff), max(0, -coeff)
        assert coeff-lower+upper == 0
        rhs += lower*(F(1, C)-digit)+upper*(F(1, C)+digit)
    assert rhs < 0
    scale = -1/rhs
    assert scale > 0 and rhs*scale == -1
    return 1


def leaves():
    feasible = infeasible = 0
    y = tuple(BIG*v for v in vector(MASKS[0]))
    for ell in (1, 2):
        infeasible += contradiction(y, frozenset(), ell)
        # Exact simultaneous first round and exact second round.
        for i in K:
            if i in MASKS[0]:
                feasible += primal(y, {i}, K-{i}, ell, {})
            else:
                infeasible += contradiction(y, {i}, ell)
        left = K-MASKS[0]
        for i in left:
            feasible += primal(y, {i}, left-{i}, ell, {})
        feasible += primal(y, set(), set(), ell, {})
    # The largest permitted cutoff passes the whole family directly.
    feasible += primal(y, set(), K, len(K)-2, {MASKS[0]: BIG})
    # Prefix four: its exact center admits singleton mass despite the
    # two optional hits in the third mask of this representation.
    full = tuple(dot(e, FULL) for e in zip(*map(vector, MASKS)))
    assert {2, 3} <= MASKS[2]
    feasible += primal(full, set(), {2, 3}, 1, {frozenset([2]): C, frozenset([3]): C})
    print("explicit feasible and normalized infeasible leaves", feasible, infeasible)


def counts():
    def large(U, D, ell):
        return sum(not U & A and len(D & A) > ell for A in MASKS)

    for ell in (1, 2, 7):
        states = total = 0
        for U in subsets(K, len(K)):
            for D in subsets(K-U, len(K)):
                children = sum(large(U | {i}, D-{i}, ell) for i in D)
                misses = sum(len(D-A) for A in MASKS if not A & U and len(D & A) > ell)
                assert children == misses
                assert 9*children <= len(D)*(8-ell)*large(U, D, ell)
                states += 1
                total += children
        print("cutoff, disjoint states, total child count", ell, states, total)


def clearance(all_words):
    # An independent dilation test. The base has one upper inequality
    # per triple, lower bounds -tau on every edge and a free line.
    # Two segment coordinates add moving and tied support faces.
    idx = {e: j for j, e in enumerate(E)}
    triangles = [tuple(idx[e] for e in combinations(sorted(A), 2)) for A in LAWS]
    seg = [(idx[(7, 8)], idx[(4, 7)]), (idx[(2, 3)], idx[(1, 6)])]
    f = idx[(2, 8)]
    recip = 10**71
    gamma = 4*recip
    prices = []
    for weight in (EARLY, FULL):
        prices.append([(LAWS.index(A), m) for A, m in zip(MASKS, weight)])
    prices += [[(i, 1)] for i in range(len(LAWS))]
    prices.append(list(enumerate([1]*len(LAWS))))
    rows = []
    for weights in prices:
        w = [0]*len(E)
        for i, mass in weights:
            for e in triangles[i]:
                w[e] += mass
        slopes = [w[a]-w[b] for a, b in seg]
        rows.append((weights, w, slopes))
    assert rows[0][-1][0] == 0 and rows[1][-1][0] == 1

    winners = losers = max_f = 0
    for _, _, _, b in all_words:
        max_f = max(max_f, b[f])
        for short in (0, 1):
            # Six times the scaled translated base point, with both
            # segment coordinates retained and the line coordinate zero.
            moved = [-a for a in b]
            moved[f] -= 12*short
            assert min(moved) >= -24
            upper = [-sum(moved[e] for e in T) for T in triangles]
            assert min(upper) >= 0
            for bits in product((0, 1), repeat=2):
                segment_slacks = [(6*gamma*(1-s), 6*gamma*s) for s in bits]
                for weights, w, slopes in rows:
                    gap = 2*short*w[f]+gamma*sum(max(x, 0)-x*s for x, s in zip(slopes, bits))
                    assert gap >= 0
                    factored = sum(mass*upper[i] for i, mass in weights)
                    factored += sum(max(0, x)*p+max(0, -x)*q
                                    for x, (p, q) in zip(slopes, segment_slacks))
                    assert factored == dot(w, b)+6*gap
                    winners += gap == 0
                    losers += gap > 0
    assert max_f == 12 and -(gamma-1)-4*recip < -2*(gamma-1)
    print("prices, winning entries, strict losses", len(rows), winners, losers)


if __name__ == "__main__":
    tests = words()
    for length, altered in ((2, False), (4, False), (4, True)):
        trace(tests, length, altered)
    leaves()
    counts()
    clearance(tests)
