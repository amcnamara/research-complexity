"""Finite controls for the restricted pattern-list lower bound."""
from collections import Counter
from functools import cache
from itertools import combinations, product
from math import comb, isqrt
from axes import bits


def sets(n, k):
    return [sum(1 << i for i in s) for s in combinations(range(n), k)]


def check(k, half, counts):
    r, d = k+3, (k+4)*k-1
    m = 1 << d
    n = 2*half
    a = m // 4
    q = m-a-r*(n+1)
    b = r*(n-k)+r+q-k
    assert r == 2 + isqrt(d) and d // r == k
    assert q >= k and m == a+b+1+d
    full, lo = (1 << n)-1, (1 << half)-1
    hi = full ^ lo

    @cache
    def residue(x):
        return sum((bit.bit_length()-1) % half for bit in bits(x)) % half

    words = sets(n, k)
    rho, size = Counter(residue(x) for x in words if x & lo == x).most_common(1)[0]
    assert half*size >= comb(half, k)

    def yes(x):
        assert x.bit_count() == k
        return ((x & lo == x and residue(x) == rho) or
                (x & hi == x and residue(x) != rho))

    # Positive subset recurrence on a single half.
    def residues(x):
        assert 0 <= x <= lo
        reached = [{0}] + [set() for _ in range(k)]
        for i in range(half):
            if x & (1 << i):
                for j in range(k, 0, -1):
                    reached[j].update((z+i) % half for z in reached[j-1])
        return reached[k]

    left = [x for x in words if yes(x)]
    right = [full ^ x for x in words if not yes(x)]
    assert all(i & j for i in left for j in right)
    counts["support_pairs"] += len(left)*len(right)
    for x in range(1 << n):
        high = x.bit_count() > k
        expected = high or (x.bit_count() == k and yes(x))
        red = residues(x & lo)
        blue = residues(x >> half)
        positive = high or rho in red or bool(blue-{rho})
        guard = (x.bit_count() >= k and
                 bool(red-{rho} or rho in blue or (x & lo and x & hi)))
        source = high or (x.bit_count() >= k and not guard)
        assert positive == expected == source
        assert (high or any(i & x == i for i in left)) == expected
        assert ((not high) and any(not j & x for j in right)) != expected
        counts["raw_words"] += 1

    for side, mask in [(True, lo), (False, hi)]:
        special = [x for x in words if x & mask == x and residue(x) == rho]
        assert len(special) == size
        for x, y in combinations(special, 2):
            assert yes(x) == side == yes(y)
            for i, j in product(bits(x & ~y), bits(y & ~x)):
                z = x ^ i ^ j
                assert not (x & y) & ~z and not z & ~(x | y)
                assert yes(z) != side
                counts["swaps"] += 1

    @cache
    def forced(weight, budget, depth):
        # Evaluate the pruning on the oversized shortcut alone. All disabled
        # deletions and all enabled deletions respectively have the same size.
        if weight <= budget:
            return False
        if not depth:
            return True
        hits = ((m-weight)*forced(weight, budget, depth-1) +
                weight*forced(weight-1, budget, depth-1))
        return hits >= m-budget

    for copies in range(1, r+1):
        for added in range(1+(r-copies)*k):
            weight = a+copies*k+added
            for depth in range(k):
                assert forced(weight, a, depth) and forced(m-weight, b, depth)
                counts["anchor_depths"] += 1
    assert not forced(a+k, a, k)
    assert not forced(b+k, b, k)
    counts["list_floor_both"] += size


if __name__ == "__main__":
    assert __debug__
    counts = Counter()
    for k in (2, 3, 4):
        check(k, 6, counts)
    print(dict(counts))
