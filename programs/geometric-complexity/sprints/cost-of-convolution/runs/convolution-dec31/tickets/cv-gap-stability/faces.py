"""Exact checks of the prescribed prefix losses and their collision identity."""

from itertools import combinations, permutations
from math import factorial


def chains(m):
    # Relative to one fixed reference order. Only relative positions matter.
    count = 0
    identity = tuple(range(m))
    for order in permutations(identity):
        pos = {j: k for k, j in enumerate(order)}
        changes = 0
        squared = 0
        before = 0
        for k in range(m+1):
            a = set(identity[:k])
            b = set(order[:k])
            r = len(a-b)
            assert len(b-a) == r
            assert len(a & b) == k-r and len(a | b) == k+r
            changes += 2*r
            squared += r*r
            loss = sum(2*j+1 for j in b) - k*k
            assert loss >= 0
            assert (loss == 0) == (a == b)
            if k:
                assert loss-before == 2*(order[k-1]+1-k)
            before = loss
            count += 1
        assert changes == sum(abs(pos[j]-j) for j in identity)
        assert changes**2 <= 4*(m+1)*squared
    assert count == factorial(m)*(m+1)
    return count


def unions(m):
    # No support maximization. Test the equality behind the bound for
    # whole sets at equal size and prescribed coefficients in the price box.
    count = 0
    weight = tuple(-(j*j % (2*m+1)) for j in range(m))

    def value(a):
        return len(a)**2 + sum(weight[j] for j in a)

    for k in range(m+1):
        sets = [set(t) for t in combinations(range(m), k)]
        for a in sets:
            for b in sets:
                assert value(a | b)+value(a & b)-value(a)-value(b) == 2*len(a-b)**2
                count += 1
    return count


def prices():
    for n in range(2, 1001):
        t = n//2
        m = n-t
        pairs = t*m
        P = m*m+1
        outside = t*P**2 + 4*P**2*t*(t-1)//2 + m + 4*m*(m-1)//2
        assert outside + (2*m)**2*pairs <= (2*n**3)**2
        assert t*(m+1) <= n*n and t*(m+1) <= 2*pairs


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions must be enabled.")
    print("chain comparisons", sum(chains(m) for m in range(1, 9)))
    print("equal-length pairs", sum(unions(m) for m in range(1, 10)))
    prices()
    print("price bounds through n=1000")
