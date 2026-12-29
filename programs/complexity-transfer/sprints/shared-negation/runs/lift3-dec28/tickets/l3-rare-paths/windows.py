"""Tiny structural truth tables for sampling, guards and rectangular windows."""
from itertools import product
from random import Random
from collections import Counter
from functools import cache

from cuts import indices, span, systematic, sets


def evaluate(rows, x):
    return sum(((row & x).bit_count() & 1) << j for j, row in enumerate(rows))


def bilinear():
    # Three distinct nonzero forms in two unknowns, each pair of
    # nonzero input words touches a common one of the three sites.
    transforms = []
    for local in sets(3):
        rows = []
        for i in range(2):
            v = 0
            for j in indices(local):
                if (j+1) >> i & 1:
                    v ^= j+1
            rows.append(v)
        transforms.append(rows)
    for x in range(1, 4):
        assert Counter(evaluate(H, x) for H in transforms) == Counter({i: 2 for i in sets(2)})
        for y in range(1, 4):
            assert sum((evaluate(H, x) & y).bit_count() % 2 for H in transforms) == 4
    print("local bilinear choices", len(transforms), "all nonzero pairings fair")


def conversions():
    # One fixed collection of draws per width, shared across every
    # mask, weight window, matrix, and affine target. For uncertain
    # calls maximize and minimize each outcome separately.
    rng = Random(1741)
    n, g, samples = 9, 3, 95
    Hs = [[rng.randrange(1 << n) for _ in range(n + 4*g)] for _ in range(samples)]
    images = [[evaluate(H, z) for z in sets(n)] for H in Hs]
    cases = guards = uncertain = 0
    for rank in (1, 3, 5, 8, 9):
        # A triangular pivot table makes independence of the rows explicit.
        A = [(1 << j) | (rng.randrange(1 << (n-rank)) << rank) for j in range(rank)]
        dual = span(A)
        for S in sets(n):
            perms = [x for x in sets(n) if x & ~S == 0]
            rhs = {x: evaluate(A, x) for x in perms}
            target = {0, rng.randrange(1 << rank), rhs[rng.choice(perms)]}
            kernel = [x for x in perms if rhs[x] == 0]
            d = len(kernel).bit_length() - 1
            r = S.bit_count() - d
            comp = [x for x in dual if not x & S]
            assert len(comp) == 1 << (rank-r)
            a = S.bit_count() // g * g
            trials = []
            for q in range(0, a+1, g):
                T = rank-a+q+2*g
                if 1 <= T <= n:
                    gmin = gmax = 0
                    for img in images:
                        lo = hi = False
                        for j in range(T, n+1, g):
                            end = (1 << (j+2*g)) - 1
                            vals = [img[x] & end for x in comp]
                            if vals.count(0) == 1:
                                ok = any(v and v % (1 << (j-1)) == 0 for v in vals)
                                lo |= ok
                                hi |= ok
                            else:
                                hi = True
                                uncertain += 1
                        # Complement after majority dualizes the guard.
                        gmin += not hi
                        gmax += not lo
                    guard = gmin > samples//2, gmax > samples//2
                else:
                    guard = (T > n, T > n)
                assert not (r >= a-q-g and not guard[0])
                assert not (r <= a-q-2*g and guard[1])
                guards += 1
                trials.append((q, guard))

            for tau in target:
                sols = [x for x in perms if rhs[x] == tau]
                accept = [False, False]
                for q, guard in trials:
                    if not guard[1]:
                        continue
                    prefix = (1 << max(0, q-g)) - 1
                    full = (1 << (q+4*g)) - 1
                    lo = hi = 0
                    for img in images:
                        if any(x and img[x] & full == 0 for x in kernel):
                            hi += 1
                            uncertain += 1
                        else:
                            # All suffixes are tried, so this is exactly
                            # their disjunction on an independent query.
                            ok = any(img[x] & prefix == 0 for x in sols)
                            lo += ok
                            hi += ok
                    accept[0] |= guard[0] and lo > samples//2
                    accept[1] |= guard[1] and hi > samples//2
                assert accept == [bool(sols)] * 2
                cases += 1
    print("fixed-draw windows", cases, "guards", guards, "untrusted calls", uncertain)


def defects():
    def delta(K, n, t):
        size = min((W.bit_count() for W in sets(n)
                    if sum(v & ~W == 0 for v in K) >= 1 << t), default=n+1)
        return max(0, n - (len(K).bit_length()-1) - size)

    tests = 0
    for n in range(2, 6):
        for K in {K for K, _ in systematic(n)}:
            for t in (1, 2, 3):
                bound = delta(K, n, t)
                for j in range(n):
                    for zero in (False, True):
                        minor = {((v >> (j+1)) << j) | (v & ((1 << j)-1))
                                 for v in K if not zero or v >> j & 1 == 0}
                        assert delta(minor, n-1, t) <= bound
                        tests += 1
    print("generalized weights under coordinate minors", tests)


def rectangular():
    # Two independent surplus recursions. At a terminal the input has
    # the correct bit only if BOTH exterior counts match. Check with
    # both extremal settings for every other table entry.
    checks = 0
    for width in (1, 2):
        n = 3
        root = (1 << n)-1

        def children(U):
            bins = [1 << j for j in indices(U)]
            while len(bins) > width+1:
                bins.append(bins.pop(0) | bins.pop(0))
            return bins

        for S, T in product(sets(n), repeat=2):
            s, t = S.bit_count(), T.bit_count()
            for a in range(max(0, s-width), s+1):
                for b in range(max(0, t-width), t+1):
                    for value, off in product((False, True), repeat=2):

                        @cache
                        def rec(U, W, x, y):
                            if U.bit_count() > width:
                                bins, mask, rank = children(U), S, x
                                child = lambda C, j: rec(U ^ C, W, x-j, y)
                            elif W.bit_count() > width:
                                bins, mask, rank = children(W), T, y
                                child = lambda C, j: rec(U, W ^ C, x, y-j)
                            else:
                                matched = ((S & ~U).bit_count()+x == a and
                                           (T & ~W).bit_count()+y == b)
                                return value if matched else off
                            total = 0
                            for C in bins:
                                options = [j+1 for j in range(min(rank, (C & mask).bit_count())+1)
                                           if child(C, j)]
                                total += max([0] + options)
                            return total >= rank+width+1

                        if not value or (a == s and b == t):
                            assert rec(root, root, a, b) == value
                            checks += 1
                        rec.cache_clear()
    print("rectangular recurrence checks", checks)


if __name__ == "__main__":
    bilinear()
    conversions()
    defects()
    rectangular()
