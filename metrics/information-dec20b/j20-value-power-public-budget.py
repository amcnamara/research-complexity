"""Exact checks for support rounding and the one-fold squared bound."""
from fractions import Fraction as F
from math import isqrt, sqrt
from itertools import product


def rounding(weights):
    k = len(weights)
    p = [F(w,sum(weights)) for w in weights]
    b = isqrt(32*k-1)+1
    counts = [int(z*b*b) for z in p]
    for j in range(b*b-sum(counts)):
        counts[j] += 1
    table = [s for s,c in enumerate(counts) for _ in range(c)]
    assert len(table) == b*b
    assert sum(abs(z-F(c,b*b)) for z,c in zip(p,counts))/2 <= F(1,32)
    cost = [i*i+2 for i in range(k)]
    row = sum(sum(cost[s] for s in table[i:i+b]) for i in range(0,b*b,b))
    col = sum(sum(cost[s] for s in table[i::b]) for i in range(b))
    mean = sum(F(c,b*b)*w for c,w in zip(counts,cost))
    assert F(row,b) == F(col,b) == b*mean


def fold(weights):
    p = [F(w,sum(weights)) for w in weights]
    loss = []
    for h in [(0,0,1,1), (0,1,0,1), (0,1,1,0)]:
        c = [sum(p[j] for j in range(4) if i!=j and h[i]==h[j]) for i in range(4)]
        loss.append(sum(z*x for z,x in zip(p,c)))
        gap = sum(z*(sqrt(z+x)-sqrt(z)) for z,x in zip(p,c))
        assert gap**2 <= float(loss[-1])+1e-12
    assert sum(loss) == 1-sum(z*z for z in p)


if __name__ == "__main__":
    for k in range(1, 65):
        rounding([1]*(k-1)+[k*k])
    for weights in product(range(4), repeat=4):
        if sum(weights):
            fold(weights)
    print("64 skew seeds, 255 folded laws")
