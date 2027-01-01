"""Exact controls on fixed subset laws. All weights share one implicit denominator."""
from collections import defaultdict
from functools import cache
from itertools import combinations, product
from math import comb, isqrt, lcm


def loss(j):
    return 1 - j + comb(j, 2)


def leaf_checks():
    # Overlapping triples with very unequal masses. Each term below is
    # scaled by the same total weight, so no floating point is needed.
    ground = range(9)
    masks = ((0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 2, 4), (0, 2, 6), (2, 5, 8))
    weights = (10**83, 1, 7, 3, 10**17, 5)
    law = list(zip(map(frozenset, masks), weights, strict=True))
    p = [sum(w for a, w in law if i in a) for i in ground]
    y = [[sum(w for a, w in law if i in a and j in a) for j in ground] for i in ground]
    count = zero = paid = extra = 0
    for state in product(range(3), repeat=9):
        U = {i for i in ground if state[i] == 1}
        D = {i for i in ground if state[i] == 2}
        F = sum(weights) - sum(p[i] for i in U) + sum(y[i][j] for i, j in combinations(U, 2))
        G = sum(w for a, w in law if len(U & a) >= 3)
        unhit = [(a & D, w) for a, w in law if not U & a]
        assert F == sum(w * loss(len(U & a)) for a, w in law)
        assert F >= sum(w for _, w in unhit) + G
        for s in (1, 2, 3, 7):
            # Give all subsets of the chosen size the same mass per trace.
            terms = [(z, w, min(s, len(z)), comb(len(z)-1, s-1) if len(z) > s else 1)
                     for z, w in unhit]
            den = lcm(*(b for _, _, _, b in terms))
            x = defaultdict(int)
            for z, w, size, b in terms:
                for small in combinations(z, size):
                    x[frozenset(small)] += w * (den // b)
            assert all(v >= 0 and S <= D and len(S) <= s for S, v in x.items())
            for i in D:
                received = sum(v for S, v in x.items() if i in S)
                assert received == den * sum(w for z, w in unhit if i in z)
                assert received >= den * (p[i] - sum(y[i][j] for j in U))
            for i, j in combinations(D, 2):
                assert sum(v for S, v in x.items() if i in S and j in S) <= den * y[i][j]
            T = sum(w * len(z) for z, w in unhit if len(z) > s)
            fits = sum(x.values()) <= den * F
            assert fits or T > s * G
            assert s * sum(x.values()) == den * sum(w * max(s, len(z)) for z, w in unhit)
            count += 1
            zero += F == 0
            paid += T > 0 and T <= s * G
            extra += fits and T > s * G
    assert min(zero, paid, extra) > 0
    print("leaf cases, zero loss, oversized covered, feasible past threshold", count, zero, paid, extra)


def block_cases():
    # Three disjoint 12-sets, with U meeting them respectively in
    # zero, one or two labels as specified. Here s = 11.
    s = 11
    for tiny in (1, 0):
        w = (10**100, 10**67, tiny)
        hits = (1, 2, 0)
        F = sum(x * loss(j) for x, j in zip(w, hits))
        assert F == tiny
        # On the last block the necessary sum of 12 demands exceeds
        # s times the available mass exactly when the rare weight is positive.
        assert (12 * tiny > s * F) == bool(tiny)
    # One missed block of weight 11, one triple-hit block, one single hit.
    # Every 11-subset of the missed block gets weight one.
    for G in (0, 1, 12):
        T = 12 * 11
        F = 11 + G
        assert (T == s * G) == (G == 12)
        assert (comb(12, 11) <= F) == (G >= 1)
        assert comb(11, 10) == 11 and comb(10, 9) <= 11
    print("rare trace, zero mass, equality and strict converse controls passed")


def fixed_depth_cases():
    # A fixed law on three disjoint blocks, one mask per block.
    # All labels in a block are interchangeable. Each pass below is
    # simultaneous and uses the old optional counts for every child.
    r, k = 12, 36
    weights = (1, 10**20, 10**85)
    start = (0, 0, 0)
    full = (r, r, r)

    def leaf(s, u, d):
        # Necessary for feasibility, hence a permitted source of extra
        # acceptances. Sum the positive singleton demands in each block.
        F = sum(w * loss(j) for w, j in zip(weights, u))
        demand = sum(w * t for w, j, t in zip(weights, u, d) if j == 0)
        extra = (u == start and d == full) or u == (1, 0, 0)
        return demand <= s * F or extra

    def change(x, a, delta):
        return tuple(t + delta * (a == i) for i, t in enumerate(x))

    @cache
    def review(s, h, u, d):
        assert all(0 <= j <= j+t <= r for j, t in zip(u, d))
        if h == 0:
            return leaf(s, u, d), d
        for _ in range(k):
            before = d
            d = tuple(0 if t and review(s, h-1, change(u, i, 1),
                                         change(before, i, -1))[0] else t
                      for i, t in enumerate(before))
            if d == before:
                break  # all remaining passes have exactly this input
        assert all(not review(s, h-1, change(u, i, 1), change(d, i, -1))[0]
                   for i, t in enumerate(d) if t)
        return leaf(s, u, d), d

    s = 11
    assert review(s, 0, start, full)[0]
    assert review(s, 1, start, full) == (False, (0, r, r))
    h = (7*k + s-1) // s
    assert h == 23 < k-s
    cases = (1, 6, 10, 11, 12, 34)
    for s in cases:
        h = (7*k + s-1) // s
        assert review(s, h, start, full)[0]
    print("depth zero accepts, depth one rejects after twelve removals")
    print("caps at prescribed depth", cases, "distinct states", review.cache_info().currsize)


def rounding():
    total = 0
    for r in range(3, 513):
        k = 3*r
        for s in range(1, k-1):
            h = (7*k + s-1) // s
            assert (h-1)*s < 7*k <= h*s
            total += 1
        s = isqrt(k-1) + 1
        h = (7*k + s-1) // s
        assert 1 <= s <= k-2 and (s-1)**2 < k <= s*s
        assert (s+h-2)**2 <= 64*k
    print("rounding pairs", total)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    leaf_checks()
    block_cases()
    fixed_depth_cases()
    rounding()
