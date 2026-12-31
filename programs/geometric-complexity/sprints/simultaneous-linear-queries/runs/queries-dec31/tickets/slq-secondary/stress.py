"""Exact tests for secondary prices, the common row set and the grid reset."""

from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb


def controls():
    for u in (4, 8, 16, 32, 64, 128):
        h, K, L = u // 2, u**4, u**3
        assert u*u*u == L and comb(L, 3*u) >= K**u
        assert u*L**h*K**h < K**u
    u = 2
    grid = list(product(range(u**4), repeat=u))
    # All coordinates in a single column give a single output. Also test
    # the complete tabulation budget, using different queries for each block.
    tab = [tuple(a[i//u] * (i % u == j) for i in range(u*u))
           for a in grid[::71] for j in range(u)]
    assert len(tab) == u**3
    for k, a in enumerate(grid[::71]):
        for i, j in product(range(u), repeat=2):
            assert tab[2*k+j][2*i+j] == a[i]
    # Shift a right-mixed coordinate dictionary and pay the offset once.
    # The list is common to both outputs and fitted to the original cap.
    store = [[5 + (r == i)*(1 + (c == j))
              for r, c in product(range(u), repeat=2)]
             for i, j in product(range(u), repeat=2)]
    store.append([5]*(u*u))
    assert len(store) <= u**3 and min(map(min, store)) > 0
    for a in grid:
        ids = {2*i+j for i, j in product(range(u), repeat=2) if a[i]} | {4}
        for r, c in product(range(u), repeat=2):
            w = {slot: store[slot][2*r+c] for slot in ids}
            mixed = [sum(a[i]*(w[2*i+j]-w[4]) for i in range(u) if a[i])
                     for j in range(u)]
            assert all(3*mixed[j]-sum(mixed) == 3*a[r]*(j == c) for j in range(u))
    print("controls", 6, "sizes, dense", len(grid), "queries, paid", len(store))


def fold(width, p):
    if not width:
        assert p == 0
        return 0, 0
    n = 2**width-1
    r = min(p, n-p)
    value, bits = fold(width-1, r)
    choices = [c for c in (0, 1) if c <= p-r and 1-c <= n-p-r]
    assert len(choices) == 1
    return value+n*(p-r), n-bits if choices[0] else bits


def selectors():
    checked = fractional = 0
    for width in range(1, 11):
        for p in range(2**width):
            assert fold(width, p) == (p*p, p)
            checked += 1
    for n in (1, 3, 7, 15, 31):
        for x in range(4*n+1):
            for r in range(1+min(x, 4*n-x, 2*(n-1))):
                # Quarter-grid, costs multiplied by 16.
                gap = r*r + 4*n*(x-r) - x*x
                assert gap == (x-r)*(4*n-x-r) >= 0
                for a in range(n+1):
                    assert (8*a*x - r*r - 4*n*(x-r) == 16*a*a) == (
                        4*a == x and not gap)
                fractional += 1
    print("fold", checked, "binary choices,", fractional, "quarter-grid transitions")


def classify(tau, z):
    n = sum(map(abs, z))
    if not tau:
        return (0, (0, 0)), 5
    if n < tau or min(z) < 0 < max(z):
        return (1, (0, 0)), 0
    sign = tuple((v > 0)-(v < 0) for v in z)
    k = sum(map(abs, sign))
    return (k, sign), 4-k


def branches(tau, z):
    # Enumerate the entire half-grid of branch data. A zero coefficient
    # must not force a bit into the winning support.
    feasible = []
    for ordinary, plus, minus, guard in product(range(3), repeat=4):
        if ordinary+plus+minus+guard != 2:
            continue
        for P in product(range(plus+1), repeat=2):
            for N in product(range(minus+1), repeat=2):
                v = tuple(x-y for x, y in zip(P, N))
                res = sum(t*w for t, w in zip(v, z))-tau*(plus+minus+guard)
                assert res <= 0
                if res == 0:
                    score = 4*(plus+minus)+5*guard-sum(P)-sum(N)
                    feasible.append((score, ordinary+sum(P)+sum(N), v))
    (p, f), reward = classify(tau, z)
    expected = (2*reward, 2*p, tuple(2*y for y in f))
    assert max(a for a, _, _ in feasible) == 2*reward
    assert {row for row in feasible if row[0] == 2*reward} == {expected}
    return len(feasible)


def prices():
    # Every a on the complete u=2 grid. Two output bits, a spare and r=5.
    # Q is the convex hull of negatives of several scaled lifted words.
    # R is the sum of the true hull and that fixed Q. Optimize the two
    # summands separately when checking the reset's second preference.
    words = list(product((0, 1), repeat=5))
    negative = [(words[i], u, -b) for i, u, b in
                [(0, 7, 3), (31, 3, 1), (27, 21, 2), (8, 1, 5), (5, 12, 2)]]
    positive = [(x, u, 1) for x in words for u in range(32)]
    ps = [(sum(map(abs, z))+i, z)
          for z in product((-2, 0, 1), repeat=2) for i in (0, 1)]
    ps += [(2, (0, 2)), (3, (-1, -2)), (7, (0, -7))]
    total = sum(branches(*w) for w in ps)
    assert classify(2, (0, 2))[1] > classify(2, (1, 1))[1]
    # Arbitrary retained interactions, one product at either sign,
    # singleton ties and pure register terms. The two output signs move.
    tests = [(0, 4, 1, 0), (0, 4, -1, 0), (1, 0, 2, 1),
             (4, 2, -2, -1), (2, 1, 0, 1), (3, 3, 1, 2)]
    def read(record, test):
        x, u, scale = record
        k, b, t, c = test
        retained = c*(3*x[0]*x[3]-5*x[1]*x[4]+x[2]*x[3]-2*x[4])
        return scale*(retained+t*x[b]*((u >> k) & 1))

    sec = [[read(record, test) for record in positive+negative] for test in tests]
    n = len(positive)
    ties = changed = count = 0
    winner_codes = set()
    for a in product(range(16), repeat=2):
        data = [(a[0]*x[0]+a[1]*x[1]-u, x[2], x[3], scale)
                for x, u, scale in positive+negative]
        def score(tau, z):
            return [k*d*(z[0]*l+z[1]*r-tau*d) for d, l, r, k in data]
        cache = {}
        for tau, z in ps:
            w, _ = classify(tau, z)
            now = score(tau, z)
            winners = [i for i in range(n) if now[i] == 0]
            assert max(now[:n]) == 0 and len(winners) >= len(words)
            ties += len(winners) - len(words)
            if w not in cache:
                prior = score(*w)
                top = max(prior[n:])
                corr = [i for i in range(n) if prior[i] == 0]
                neg = tuple(i for i in range(n, len(prior)) if prior[i] == top)
                winner_codes.add(neg)
                answers = []
                for test, y in zip(tests, sec):
                    # c is integral. A common weight 1000 dominates the
                    # normalized secondary variation on either side.
                    norm = 11*abs(test[3])+abs(test[2])
                    value = [1000*norm*c+j for c, j in zip(prior, y)]
                    assert max(value[:n]) == max(y[i] for i in corr)
                    q = max(value[n:])
                    assert q == 1000*norm*top + max(y[i] for i in neg)
                    answers.append(max(value[:n])+q-q)
                cache[w] = corr, neg, answers
            corr, neg, answers = cache[w]
            assert winners == corr
            value = max(now[n:])
            changed += neg != tuple(i for i in range(n, len(now)) if now[i] == value)
            # Single-image guard: all values fit at u=2. Independently
            # check the unit slices and the origin high-bit guard.
            for j, y in enumerate(sec):
                assert answers[j] == max(y[i] for i in winners)
                if sum(a) == 1:
                    assert answers[j] == max(y[i] for i in winners
                                             if positive[i][1] in (0, 1, 2, 31))
                count += 1
    assert changed and ties and len(winner_codes) > 1
    print("branch witnesses", total, "secondary comparisons", count, "extra winners", ties,
          "canonical changes of negative face", changed, "negative faces", len(winner_codes))


def stars():
    # Two disjoint interaction penalties, with b fixed to 1. All masses
    # are in quarters. Complete each law with U equal to the true count.
    paired = [(a, a, c, c, 1) for a, c in product((0, 1), repeat=2)]
    for center in range(5):
        other = [(a, a, c, 1-c, 1) for a, c in product((0, 1), repeat=2)]
        if center in (2, 3):
            other = [(c, 1-c, a, a, 1) for a, c in product((0, 1), repeat=2)]
        assert all(sum(x[:4]) % 2 for x in other)
        for j in range(5):
            for f in (lambda x: x[j], lambda x: x[center]*x[j]):
                assert sum(map(f, paired)) == sum(map(f, other))
            assert sum(x[j]*(sum(x[:4]) % 2) for x in other) == (4 if j == 4 else 2)
    def first(x):
        return -2*x[1]-2*x[0]*x[2]+((x[0]+x[1]) % 2)*x[2]
    def match(x):
        a, b, c, d, spare = x
        return -2*((a-b)**2+(c-d)**2) + (sum(x[:4]) % 2)*spare
    assert max(map(first, product((0, 1), repeat=3))) == 0
    assert max(map(match, product((0, 1), repeat=5))) == 0
    print("one interaction and matching", "true 0, auxiliary 1, all five center laws agree on stars")



def rank(vectors):
    rows = {}
    for v in vectors:
        v = list(map(F, v))
        for i, row in sorted(rows.items()):
            if v[i]:
                v = [x-v[i]*y for x, y in zip(v, row)]
        if any(v):
            i = next(j for j, x in enumerate(v) if x)
            rows[i] = [x/v[i] for x in v]
    return len(rows)


def faces():
    # Three selectors and three payload bits on the base. The apex
    # coordinate is 1 on the apex and 0 at every base word.
    p, q = 3, 3
    words = list(product((0, 1), repeat=p+q))
    faces = set()
    for family in product(permutations(range(q)), repeat=p):
        def score(x):
            l, s = sum(x[:p]), sum(x[p:])
            return 10*(l-comb(l, 2))+s*s - sum(
                (2*r+1)*x[i]*x[p+j] for i, chain in enumerate(family)
                for r, j in enumerate(chain))
        winners = tuple(x for x in words if score(x) == 10)
        assert max(map(score, words)) == 10
        assert len(winners) == p*(q+1)+comb(p, 2)
        assert sum(sum(x[:p]) == 2 for x in winners) == 3
        assert rank([x+tuple(a*b for a, b in combinations(x, 2))+(-1,)
                     for x in winners]) == len(winners)
        faces.add(winners)
    assert len(faces) == 216

    # Check (15) with all choices of extra shared multipliers, then
    # eight copies of a split segment whose projected width is one.
    for s, t in product(range(9), repeat=2):
        positive = (s+1, s)
        negative = (t, t+1)
        assert positive[0]-positive[1] == 1 and negative[0]-negative[1] == -1
        assert positive[0] and negative[1]
    for j in range(8):
        for sign in (-1, 1):
            p = [F(1, 2)]*8
            p[j] += 9*sign
            q = [1-x for x in p]
            assert all(a+b == 1 for a, b in zip(p, q))
            assert sum(min(x, 0) < 0 for x in p+q) == 1
            assert not 0 <= sum(p)/8 <= 1
    print("joined faces", len(faces), "rank", len(winners), "split-ray violations", 16)


def cap(exponent):
    # Equation (21). No input pair is generated. Count the printed
    # overhead, with an explicitly reserved fraction of the cubic cap.
    u = 1 << exponent
    t0 = t = 4*exponent
    r = 5*exponent
    d = 5*u-r
    rows = cols = paths = 1
    levels = 0
    while t >= 65536:
        m, log = t//64, (2*t-1).bit_length()
        M = m+2*log
        assert 16*log < m and M*32 <= t
        R = (1 << m)-2*M-2
        J = comb(M, m) << m
        assert R > 0 and comb(2*log, log) >= 2*t
        assert t*R << M < (1 << (t//2))
        rows *= R
        cols *= J
        paths *= sum(comb(M, i) << (2*i) for i in range(m, M+1))
        levels += 1
        t //= 2
    g = exponent // (2*(t+1))
    assert g > 0 and g*rows <= u and cols <= d
    h = g*(t+1)
    assert 2*h <= exponent
    a = (u+g*rows-1)//(g*rows)
    b = (d+cols-1)//cols
    s, shared = a*b*paths, a*g*paths*rows
    bound = (2*s << h) + ((u*u+shared)*(t0+1)**5 << 20)
    cost = 6*bound+4
    limit = u**3
    assert cost + (limit >> 1) <= limit
    assert 2*(cost + (limit >> 2))+4 <= limit
    assert cost + limit > limit
    print("log2 u", exponent, "stages", levels, "g", g, "pattern bits", h,
          "log2 overhead rounded up", (cost-1).bit_length(),
          "log2 cubic cap", 3*exponent)


if __name__ == "__main__":
    assert __debug__, "keep assertions enabled"
    controls()
    selectors()
    prices()
    stars()
    faces()
    for exp in (131072, 262144):
        cap(exp)
