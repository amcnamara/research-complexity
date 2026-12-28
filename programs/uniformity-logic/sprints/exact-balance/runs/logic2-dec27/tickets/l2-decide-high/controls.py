"""Finite checks, not a construction of the asymptotic machines.

Run from the checkout root with python3 -B and assertions enabled.
The separate clock controls check prescribed histories.
"""
from collections import Counter, defaultdict
from itertools import combinations, product


def subsets(m):
    s = m
    while True:
        yield s
        if not s:
            break
        s = (s-1) & m


def masks():
    # One observation is the first 2N letters of the actual 4N-bit seed.
    N = 4
    T = 1 << (4*N)
    words = [1 << (N+i) for i in range(N)]
    top = [(2*b+2)//3 for b in words]
    assert all(b < 3*(x-1) < 2*b < 3*x for b, x in zip(words, top))
    projected = Counter()
    for w in range(T):
        value = [w >> (4*N-N-i) for i in range(N)]
        full = sum((x < t) << i for i, (x, t) in enumerate(zip(value, top)))
        floor = sum((x < t-1) << i for i, (x, t) in enumerate(zip(value, top)))
        projected[full, floor] += 1
    for i, b in enumerate(words):
        assert sum(h for (x, y), h in projected.items() if (x ^ y) >> i & 1) == T//b
    assert 6*sum(h for (x, y), h in projected.items() if x != y) < T

    def true(f, x):
        return (f >> x) & 1

    # All monotone Boolean functions of the four observed success bits.
    F = [f for f in range(1 << (1 << N)) if all(
        not true(f, x) or true(f, x | (1 << i))
        for x in range(1 << N) for i in range(N))]
    assert len(F) == 168
    trials = 0
    for J in range(1 << N):
        allowed = (1 << N)-1
        needed = 0
        for D in subsets(J):
            for f in F:
                total = live = 0
                for (x, y), count in projected.items():
                    total += count * true(f, x & J)
                    live += count * true(f, (y & J) | (x & D))
                assert 0 <= 6*(total-live) < T
                assert 3*live > T if 2*total >= T else 3*live < 2*T
                trials += 1
            if D.bit_count() <= 1:
                # Any output on the shared report must meet all these tests.
                allowed &= J
                needed |= D
                assert needed & ~allowed == 0
        assert needed == allowed == J
    print("4N seeds, monotone functions, mask/restoration checks", T, len(F), trials)


def weighted():
    # A fixed choice of the deleted word can fail for nonuniform probes.
    # Construct true certificates on the full mask then choose light words.
    N, cells, B, W = 16, 8, 3, 512
    size = (2*(1 << N)+2)//3
    assert 6*N*cells*B < size
    counts = [Counter() for _ in range(N)]
    uses = {}
    for c, w in product(range(cells), range(W)):
        # The first cell always requires exactly the last word on label zero.
        seq = {(0, size-1)} if not c else {
            ((w+z*c) % N, (17*w+c*z) % size) for z in range(B)}
        uses[c, w] = seq
        for i, x in seq:
            counts[i][x] += 1
    assert all((0, size-1) in uses[0, w] for w in range(W))
    drop = {(i, min(range(size), key=count.__getitem__)) for i, count in enumerate(counts)}
    assert len(drop) == N
    harm = [sum(bool(drop & uses[c, w]) for w in range(W)) for c in range(cells)]
    assert max(harm)*6 < W
    print("fixed deletion loss, largest selected loss, seeds", W, max(harm), W)


def positions():
    # Exhaustive small two-column distance and common edit balls.
    W, m, E = 3, 2, 1
    V = W*m
    def dist(a, b):
        return sum(bool(((a ^ b) >> j) & 3) for j in range(0, V, m))
    balls = [{y for y in range(1 << V) if dist(x, y) <= E} for x in range(1 << V)]
    pairs = 0
    for x, y in product(range(1 << V), repeat=2):
        assert bool(balls[x] & balls[y]) == (dist(x, y) <= 2*E)
        pairs += 1
    # Chain attainment including runs split between adjacent columns.
    trials = 0
    for W, m in [(3, 2), (4, 2), (5, 3)]:
        t, L = 2*E+1, m*W//(2*E+1)
        for left in (0, 2*L+1):
            for k in range(L+1):
                # First k-1 bits may be free at every occurrence. k is high
                # when k>0, and higher-numbered tests are forced to zero.
                for bad in range(W):
                    for old in range(1 << (t*max(0, k-1))):
                        word = old | (((1 << t)-1) << (t*(k-1)) if k else 0)
                        for edits in range(1 << m):
                            got = word
                            for c in range(m):
                                got ^= ((edits >> c) & 1) << (c*W+bad)
                            positive = [j+1 for j in range(L)
                                        if ((got >> (j*t)) & ((1 << t)-1)).bit_count() > E]
                            assert left + max(positive, default=0) == left+k
                            trials += 1
    print("pairs of common-position balls, edited chain reports", pairs, trials)


def example(N, q, h):
    # Scaled layouts with a few deliberately private labels on every
    # complete slope. The proof uses no algebraic property of the maps.
    X = set(range(N))
    maps, buckets = [], []
    U = set()
    for g in range(h):
        def bucket(i):
            s, u = divmod(i, q)
            if u == (s*s+g*3) % q:
                return ("private", i)
            return ("ordinary", (u*(g+1)+3*s) % (g+2))
        assignments = [bucket(i) for i in range(N)]
        by = defaultdict(set)
        for i, a in enumerate(assignments):
            by[a].add(i)
        maps.append(assignments)
        buckets.append(by)
        for C in by.values():
            U.update(sorted(C)[:2])
            for bit in range((N-1).bit_length()):
                for side in (0, 1):
                    S = {i for i in C if (i >> bit) & 1 == side}
                    if S:
                        U.add(min(S))
    full = N//q
    d, e = sorted(range(full), key=lambda j: (sum(i//q == j for i in U), j))[:2]
    A, B = [{i % q for i in U if i//q == j} for j in (d, e)]
    L = 2*len(U)//full+1
    assert max(len(A), len(B)) <= L
    exc = set()
    for a, b in product(A, B):
        x = (b-a)*pow(d-e, -1, q) % q
        exc.add((x, (a+d*x) % q))
    assert exc == {(x, y) for x, y in product(range(q), repeat=2)
                   if (y-d*x) % q in A and (y-e*x) % q in B}
    pools = defaultdict(set)
    for i in X:
        s, u = divmod(i, q)
        for x in range(q):
            pools[x, (u+s*x) % q].add(i)
    R = U | {i for i in X if i//q in (d, e)}
    before = len(R)
    for p in sorted(exc):
        candidates = pools[p]-U
        if candidates:
            R.add(min(candidates))
    free = sorted(X-R)
    assert free and len(R) <= len(U)+2*q+L*L
    assert all(not P-R or P & (R-U) for P in pools.values())

    # Equality on R and X gives every intermediate set by monotonicity.
    checks = 0
    for passing in (R, R | {free[0]}, R | set(free[::2]), X-{free[-1]}):
        for f, by in zip(maps, buckets):
            for C in by.values():
                assert (len(C & passing) >= 2) == (len(C) >= 2)
                for bit in range((N-1).bit_length()):
                    for side in (0, 1):
                        S = {i for i in C if i >> bit & 1 == side}
                        assert bool(S & passing) == bool(S)
            for P in pools.values():
                full_bit = any(len(by[f[i]]) > 1 for i in P)
                live_bit = any(len(by[f[i]] & passing) > 1 for i in P & passing)
                assert full_bit == live_bit
                checks += 1
    print("geometry N,q,U,exceptional,extra,R,free,residual checks",
          N, q, len(U), len(exc), len(R)-before, len(R), len(free), checks)
    return len(R)-before


def lists():
    count = 0
    for N in range(2, 13):
        for L in range(1, N):
            for k in range(L+1):
                for xs in combinations(range(N), k):
                    a = xs+(N,)*(L-k)
                    left, right = -1, L
                    steps = 0
                    while right-left > 1:
                        mid = (left+right)//2
                        if a[mid] == mid:
                            left = mid
                        else:
                            right = mid
                        steps += 1
                    assert steps <= L.bit_length()
                    assert right < N and right not in xs
                    assert all(i in xs for i in range(right))
                    count += 1
    print("sorted address lists and their omitted labels", count)


def main():
    masks()
    weighted()
    positions()
    assert sum(example(*args) for args in
               [(256, 19, 2), (512, 29, 3), (1024, 37, 4)]) > 0
    lists()


if __name__ == "__main__":
    main()
