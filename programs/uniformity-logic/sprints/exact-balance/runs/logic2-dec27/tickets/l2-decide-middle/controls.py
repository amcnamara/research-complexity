"""Finite controls for three levels on one common population.

All inputs are label sets, prefix cutoffs or integer counts. No source
execution is used. Run with Python's assertions enabled.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from math import ceil, comb, isqrt


def parts(mask):
    sub = mask
    while True:
        yield sub
        if not sub:
            break
        sub = (sub-1) & mask


def members(mask):
    return [i for i in range(mask.bit_length()) if mask >> i & 1]


def indices(T):
    return sum(1 << x for x in T)


def buckets(f):
    bins = defaultdict(int)
    for i, y in enumerate(f):
        bins[y] |= 1 << i
    return list(bins.values())


def signed(U, n):
    return [indices(i for i in members(U) if (i >> t) & 1 == side)
            for t in range(n) for side in (0, 1)]


def collisions(C, U):
    return sum(bucket & U for bucket in C if (bucket & U).bit_count() >= 2)


def finite():
    n, h, d = 3, 4, 5
    N, E, T = 1 << n, 2, 8
    I = (1 << N)-1
    maps = [buckets([i//4 for i in range(N)])]
    for step in (4, 5, 6):
        maps.append(buckets([min(i, i ^ step) for i in range(N)]))
    cells = [U for C in maps for U in C]
    q, M, W = 13, 8, 104
    b = (q+M-1)//M
    R = W//(b*q)
    w = q*R
    assert T > 2*E and w >= 8*E
    assert (2*n+1)*len(cells)*T <= M*W
    copies = []
    for k in range((2*n+1)*len(cells)):
        c, offset = divmod(k, W//T)
        assert c < M
        copies.append(indices(range(offset*T, (offset+1)*T)))
    # One affine code. A given label i has distinct agreement points
    # -i-j against different other labels j.
    pools, positions = [], []
    for i in range(N):
        col, offsets = [], []
        for j, x in product(range(R), range(q)):
            y = (i*i+i*x) % q
            z, c = (j*q+x)*b+y//M, M+y % M
            assert z < W and c < 2*M
            assert divmod(z//b, q) == (j, x) and (z % b)*M+c-M == y
            offsets.append(z)
            col.append(indices(k for k in range(N) if (k*k+k*x) % q == y))
        assert len(set(offsets)) == w
        assert all(sum(P >> k & 1 for P in col) == R for k in range(N) if k != i)
        pools.append(col)
        positions.append(indices(offsets))
    masks = 0
    for j in range(E+1):
        for corrupt in combinations(range(W), j):
            mask = indices(corrupt)
            assert all(2*(P & mask).bit_count() < T for P in copies)
            assert all((P & mask).bit_count() <= E for P in positions)
            masks += 1
    # Enumerate every local reply after majority. This includes arbitrary
    # choices at every free side and either choice at every free flag.
    case = Counter()
    @lru_cache(None)
    def local(U, H, A, B):
        sides = signed(U, n)
        labels = members(U)
        required = indices(t for t, P in enumerate(sides) if P & H)
        permitted = indices(t for t, P in enumerate(sides) if P & A)
        names = {i: indices(2*t+((i >> t) & 1) for t in range(n)) for i in labels}
        must, may = U, 0
        for free in parts(permitted & ~required):
            replies = free | required
            hit = indices(i for i in labels if replies & names[i] == names[i])
            case["phantom"] += bool(hit & ~B)
            for flag in range(int(A.bit_count() >= 2), int(B.bit_count() >= 2)+1):
                read = 0 if flag else hit
                assert not read & ~A
                assert not H & ~read or B.bit_count() >= 2
                must &= read
                may |= read
                case["local"] += 1
        assert not must & ~may
        return must, may

    @lru_cache(None)
    def residual(U):
        Y = [collisions(C, U) for C in maps]
        forced, possible = 0, 0
        for i, col in enumerate(pools):
            votes = [sum(bool(P & y) for y in Y) for P in col]
            # Extremize all free votes, then change at most E positions
            # against the tested label. Distinct offsets make this exact.
            if 2*(votes.count(h)-E) > w:
                forced |= 1 << i
            if 2*(sum(4*v > h for v in votes)+E) > w:
                possible |= 1 << i
            if (U >> i) & 1 == 0:
                assert sum(votes) <= R*sum(y.bit_count() for y in Y)
        return forced, possible

    for S in parts(I):
        if S.bit_count() > d:
            continue
        upper = residual(S)[1]
        for B in parts(S):
            lower = residual(B)[0]
            for A in parts(B):
                for H in parts(A):
                    must = may = 0
                    for U in cells:
                        p, r = local(U, U & H, U & A, U & B)
                        must |= p
                        may |= r
                    assert not H & ~(must | lower)
                    assert not (may | upper) & ~S
                    case["worlds"] += 1
                    case["middle"] += H != S
                    case["four"] += bool(H and H != A and A != B and B != S)
                    case["hidden"] += bool(H & ~must)
    assert case["worlds"] == sum(comb(N, k)*4**k for k in range(d+1))
    assert all(case[k] for k in ("hidden", "phantom", "four"))
    print("position masks, signed or flag blocks, trials per label", masks, len(copies), w)
    print("finite", dict(case))


def prefix_counts():
    # Enumerate correlated activation of all labels on one sequence.
    Q, t, k = 8, 4, 3
    cut = (0, 1, 3, 4, 5, 6, 7, 8)
    hist = Counter()
    for values in product(range(Q), repeat=t):
        active = indices(i for i, a in enumerate(cut) if sum(x < a for x in values) >= k)
        hist[active] += 1
    tests = 0
    for step in (1, 2, 4, 7):
        f = [min(i, i ^ step) for i in range(8)]
        C = buckets(f)
        for P in range(256):
            limit = max((min(cut[i], cut[j]) for i in members(P) for j in range(8)
                         if j != i and f[j] == f[i]), default=0)
            tally = 0
            for U, num in hist.items():
                yes = bool(collisions(C, U) & P)
                assert yes == bool(U & (1 << cut.index(limit)))
                tally += num*yes
            assert tally == tail(t, k, Q, limit)
            tests += 1
    print("shared sequences, distinct masks, pair events", Q**t, len(hist), tests)


@lru_cache(None)
def tail(t, k, Q, j):
    """Return the binomial tail numerator over Q**t by exact recurrence."""
    if j == Q:
        return Q**t
    if not j:
        return 0
    term = comb(t, k)*j**k*(Q-j)**(t-k)
    total = term
    for s in range(k, t):
        term = term*(t-s)*j//((s+1)*(Q-j))
        total += term
    return total

def backgrounds():
    # A scaled test of the old and new implications. Use a small family
    # with enough nonprivate sides and labels outside all center buckets.
    # Use exact independent counts and allow a 1/48 discrepancy each way.
    n, N, d, q = 9, 512, 33, 73
    maps = [[(i >> (2*g)) & 3 for i in range(N)] for g in range(4)]
    h = len(maps)
    sides = [P for f in maps for U in buckets(f) for P in signed(U, n)]
    assert len(sides) < N
    z = next(i for i in range(N) if (1 << i) not in sides)
    D = {min(j for j in members(P) if j != z) for P in sides if (P >> z) & 1}
    outside = [i for i in range(N) if all(f[i] != f[z] for f in maps)]
    assert len(D) <= n*h and not D.intersection(outside)
    assert len(outside) >= d and d > 1+len(D)
    Q = 1 << 20
    old, new = 2304, 5184
    assert Q >= 32*old

    def target(a):
        return tail(old, 7*old//12, Q, a)

    den = Q**old
    lo, hi = 0, Q
    while hi-lo > 1:
        mid = (lo+hi)//2
        if 8*target(mid) < 3*den:
            lo = mid
        else:
            hi = mid
    assert 8*target(lo) < 3*den <= 8*target(hi) and 32*target(hi) <= 13*den
    assert 9*hi > 5*Q and 3*hi < 2*Q
    print("cluster cutoff and ideal probability", hi, Q, target(hi)/den)

    # A single score per partner and map, computed on nested prefixes.
    def partners(a):
        return [[min(r, max((a[j] for j in active if j != i and f[i] == f[j]),
                             default=0)) if r else 0 for i, r in enumerate(a)]
                for f in maps]

    def mixed(limits, pool, fn):
        return sum(fn(max((row[i] for i in pool), default=0)) for row in limits)

    def strict_common(u, v, answer, scale):
        assert u <= v
        # A true reply needs actual probability strictly above 1/3.
        # A false one needs actual probability strictly below 2/3.
        assert (48*u > 17*scale) if answer else (48*v < 31*scale)

    groups = []
    for x in range(q):
        col = [[] for _ in range(q)]
        for i in range(N):
            col[(i % q + (i//q)*x) % q].append(i)
        groups.extend(col)
    assert all(sum(i in P for P in groups) == q for i in (z, N-1))

    for s in (0, d-1-len(D)):
        active = sorted({z} | D | set(outside[:s]))
        a = [0]*N
        for i in D:
            a[i] = hi
        for j, i in enumerate(outside[:s], 1):
            a[i] = Q*(s+1+j)//(3*(s+1))
            assert Q < 3*a[i] < 2*Q
        assert len(set(a[i] for i in outside[:s])) == s
        b = a.copy()
        b[z] = Q
        C, F1 = partners(a), partners(b)
        old_positive = changes = 0
        for P in sides:
            pool = members(P)
            u = target(max((a[i] for i in pool), default=0))
            v = target(max((b[i] for i in pool), default=0))
            answer = (P >> z) & 1 or 8*u > 3*den
            strict_common(u, v, answer, den)
        total = h*den
        # Membership in the center bucket will force the calibrated flag
        # in the full source, since both labels are above 5/9.
        scale = Q**new
        for f in maps:
            assert any(f[i] == f[z] for i in D)
            assert 48*tail(new, new//2, Q, hi) >= 33*scale
        def bottom(j):
            return tail(new, 7*new//18, Q, j)
        maybe = [0]*N
        guaranteed = 0
        for P in groups:
            u, v = mixed(C, P, target), mixed(F1, P, target)
            assert 32*v <= 13*total+19*u
            answer = (8*u > 3*total) if s else False
            strict_common(u, v, answer, total)
            old_positive += answer
            changes += u != v
            # Maximize all free positives independently on source zero.
            if 48*mixed(C, P, bottom) > 15*h*scale:
                for i in P:
                    maybe[i] += 1
            if z in P and 48*mixed(F1, P, bottom) >= 33*h*scale:
                guaranteed += 1
        ceiling = max(maybe[i] for i in range(N) if not a[i])
        # One sweep, three common changes. Every high vote is forced
        # before edits on source one, and every absent vote loses on zero.
        assert guaranteed == q and 2*(ceiling+3) < q and changes
        print("background, center, witnesses, old yes, changed probabilities, "
              "new forced at center, absent maximum", s, z, len(D), old_positive,
              changes, guaranteed, ceiling)


def checks():
    for t in range(1, 11):
        for Q in (3, 4, 7, 13, 25):
            for k in range(1, t+1):
                F0 = 0
                for j in range(Q+1):
                    p = tail(t, k, Q, j)
                    assert p == sum(comb(t, s)*j**s*(Q-j)**(t-s) for s in range(k, t+1))
                    assert 0 <= Q*(p-F0) <= t*Q**t
                    F0 = p
    sigma, eta, xi, beta = F(1, 8), F(1, 2), F(1, 8), F(1, 32)
    a, u, r, kappa, v = F(3, 125), F(13, 25), 42, F(5627, 10000), F(5624, 10000)
    assert sigma+beta == F(5, 32) < 2*eta/5
    assert 25*a+u == F(28, 25) < 1+sigma
    assert F(25, 24)*kappa-a < v < F(9, 16) < kappa < F(3519, 6250)
    assert a*r <= 1+a == F(128, 125) < 1+xi and 2*v < 1+eta
    assert 16*18**2 == 5184 and 3*F(1, 36) == F(1, 12)
    # Check layout inequalities at worst endpoints of both prime
    # intervals. The small n failures are expected, even at unit error cost.
    costs = []
    for n in (100, 1000, 10000, 100000, 250000):
        W, M = 8*2**n, 2**(ceil(sigma*n)-1)
        h, J = 2**ceil(a*n), 2**ceil(kappa*n/24)
        ptop, qlow = 2*h, 2**ceil(v*n)
        qtop, dtop = 2*qlow, 2**ceil(kappa*n)
        T, E = 2**int(u*n), 2**ceil(F(51, 100)*(n+3))
        tests = [
            T > 2*E and (2*n+1)*h*ptop**24*T <= M*W,
            2*qtop*qtop <= M*W and 32*qtop*E <= M*W,
            128*dtop*(r-1)*(J-1)*24 <= h*qlow,
            2*n*h*ptop**24 < 2**n and n*h < dtop//2 and
            2**n//ptop-h > dtop,
        ]
        costs.append((n, tests.count(False)))
    assert costs[0][1] > 0 and costs[-1][1] == 0
    print("layout conditions missed at block exponents", costs)
    # Move the calibrated intervals toward the high endpoint.
    delta = F(1, 20)
    assert 16*delta < 1 and 2*delta+xi < eta
    passed = []
    for n in (256, 1024, 4096, 16384):
        N = 1 << n
        scale = 1 << ceil(delta*n)
        t = 192*n*scale**2
        cuts = [F(2, 3)-F(j, scale) for j in range(4)]
        assert cuts[-1] >= F(1, 3)
        assert all(((a+b)*t/2).denominator == 1 for a, b in zip(cuts, cuts[1:]))
        B = 1 << (8*t-1).bit_length()
        M = 2*N//B
        H = M//B
        if H:
            assert H*B*B == 2*N and 2*N+2*(t-1)*(2*M+H.bit_length()-1) <= 4*N
            # exp(-12 n) <= N^-12. Check the two terms at 1/(72 N).
            if 72*N <= N**12 and 144*N*t*(t+1)*(B-1)**2 <= H**2:
                passed.append(n)
    assert 16384 in passed
    print("shrinking-gap arithmetic passed", passed)
    # Deadline rounding and the all-times square control
    for i in range(8192):
        for f, g in ((1, 8), (1, 2)):
            p = (i+1)**(f+g)
            H = 1 << ((p.bit_length()-1)//g)
            assert H**g <= p < (2*H)**g
    for c in (1, 5, 13):
        easy = {2*c*(t+1)**2 for t in range(256)}
        for n in range(65536):
            z, rem = divmod(n, 2*c)
            assert (n in easy) == (not rem and z > 0 and isqrt(z)**2 == z)


def timer():
    # Arithmetic only. Inverting a size identifies a proposed payload.
    # This check says nothing about acceptance of the payload.
    def outer(c, r, j):
        return 2*c*(2*j+4+(j+2)**r)**2

    def invert(c, r, n):
        left, right = 1, n+1
        while left < right:
            mid = (left+right)//2
            if outer(c, r, mid) < n:
                left = mid+1
            else:
                right = mid
        if outer(c, r, left) == n:
            return left
        return None

    cases = 0
    for c, r in product((1, 3, 17), (1, 2, 7)):
        assert invert(c, r, 0) is None
        for j in range(1, 513):
            n = outer(c, r, j)
            assert invert(c, r, n) == j
            assert all(invert(c, r, n+e) is None for e in (-2, -1, 1, 2))
            cases += 5
    print("timer inverse and neighbor checks", cases)


if __name__ == "__main__":
    finite()
    prefix_counts()
    backgrounds()
    checks()
    timer()
