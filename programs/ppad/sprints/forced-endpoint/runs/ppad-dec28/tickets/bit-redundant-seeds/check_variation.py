"""Exact nonzero event tests, including gaps with many distinct counts."""
from fractions import Fraction
from itertools import combinations
from math import prod


def sandwich():
    pairs = 0
    for k in range(6):
        for values in combinations((1,2,3,6,99,10**9,2**80-1), k):
            for z in [*range(100), 10**9, 2**80-1, 2**101+1]:
                r = prod((1-Fraction(z,v))**2 for v in values)
                lo, hi = 1-r, 1+(z-1)*r
                assert lo <= bool(z) <= hi
                if not z or z in values:
                    assert lo == hi
                pairs += 1
    print("sandwich pairs", pairs)


def matching_counts(d):
    # Barycentric interpolation annihilates every polynomial through
    # degree d for d+2 distinct nodes. Split by sign and normalize.
    nodes = [0]+[16**i for i in range(d+1)]
    weights = [Fraction(1, prod(x-y for y in nodes if x != y)) for x in nodes]
    pos = [max(w,0) for w in weights]
    neg = [max(-w,0) for w in weights]
    assert sum(pos) == sum(neg) > 0
    for j in range(d+1):
        assert sum(w*x**j for w,x in zip(weights,nodes,strict=True)) == 0
    assert sum(w*x**(d+1) for w,x in zip(weights,nodes,strict=True)) == 1
    gap = abs(pos[0]-neg[0])/sum(pos)
    assert gap > Fraction(9,10)
    return gap


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    sandwich()
    gaps = [matching_counts(d) for d in range(1,21)]
    print(f"matched orders 1..20 minimum nonzero gap={float(min(gaps)):.8f}")
