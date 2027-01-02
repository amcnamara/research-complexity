"""Exact checks for integer histograms and decision cells in history.md."""
from fractions import Fraction as F
from math import ceil, comb, prod
from itertools import product
from histogram import gram


def integer_counts(t):
    m = 2048*t**2
    size = 2**18*m**4
    base = size//512
    h = [2048*i*i for i in range(1, t+1)]
    counts = {0: -base, 2: size//2}
    counts.update({j: ceil(F(base, j**3)) for j in h})
    counts[1] = size-sum(counts.values())
    assert counts[1] >= size//2
    loss = sum(n*((j-1)*(j-2)//2) for j, n in counts.items())
    assert 1024*loss < -size
    for l in range(1, 20):
        for sign in [-1, 0, 1]:
            assert 2*(1 << l)*loss+sign < -1
    pos = [1, 2]+h
    lag = {j: prod(F(a, a-j) for a in pos if a != j) for j in pos}
    counts[h[t//2-1]] -= t
    assert min(map(abs, counts.values())) >= 256*m
    assert base*sum(lag[j]**2/counts[j] for j in pos) <= F(3, 4)
    assert 49*comb(t, 2) <= 256*m//3
    return counts


def cell_check():
    """Adaptive local queries. Test expansion into squares with unequal cells."""
    assignments = list(product([0, 1], repeat=6))
    cells = {}
    for x in assignments:
        # First and second query choose one bit using the reply to another.
        names = {0, 1+x[0], 3, 4+x[3]}
        view = tuple((i, x[i]) for i in sorted(names))
        cells.setdefault(view, []).append(x)
    assert len(cells) == 16
    count = 0
    for x in assignments:
        for c, support in cells.items():
            indicator = prod(x[i] if bit else 1-x[i] for i, bit in c)
            assert indicator == int(x in support)
            v = 3*x[0]-4*x[1]+2*x[5]
            assert indicator*v*v == (indicator*v)**2
            count += 1
    return count


if __name__ == "__main__":
    for t in (4, 7, 12, 20, 32, 64):
        n = integer_counts(t)
        if t == 4:
            print("Integer residual draws and pivots", gram(n))
    print("Six integer histograms, 342 scaled signs")
    print("Adaptive cell identities", cell_check())
