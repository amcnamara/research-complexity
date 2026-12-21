"""Finite algebra controls for the local RBM covering comparison."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import prod
from random import Random


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def normalized(row):
    return [x/sum(row) for x in row]


def law(n, h, seed):
    random = Random(seed)
    parameter = lambda: Q(2)**random.randrange(-4, 5)
    u = [parameter() for _ in range(n)]
    v = [parameter() for _ in range(h)]
    w = [[parameter() for _ in range(n)] for j in range(h)]
    values = []
    for y in product([0, 1], repeat=n):
        visible = prod(a**b for a, b in zip(u, y))
        activations = [a*prod(c**b for c, b in zip(r, y)) for a, r in zip(v, w)]
        marginal = visible * prod(1+a for a in activations)
        assert marginal == visible*sum(prod(a**b for a, b in zip(activations, z))
                                       for z in product([0, 1], repeat=h))
        assert sum(y)+sum(1+sum(y) for _ in activations)+1 <= (n+1)*(h+1)
        values.append(marginal)
    assert normalized(values) == normalized([2*a for a in values])
    return normalized(values)


def check_cap(n):
    words = list(product([-1, 1], repeat=n))
    feats = [tuple(prod(v) for v in combinations(x, 3)) for x in words]
    base = normalized([Q(2)**sum(x) for x in feats])
    score = [Q(3)**x[0] for x in feats]
    p = normalized([a*b for a, b in zip(base, score)])
    laws = [law(n, j, i) for i in range(3) for j in range(4)]
    excess = sum(max(0, a-n*b) for a, b in zip(p, base))
    assert excess <= sum(a*a/(n*b) for a, b in zip(p, base))
    count = 0
    for q, r in product(laws, repeat=2):
        cq = [min(a, n*b) for a, b in zip(q, base)]
        cr = [min(a, n*b) for a, b in zip(r, base)]
        center = [a+(1-sum(cr))*b for a, b in zip(cr, base)]
        assert sum(center) == 1
        loss = sum(min(a, b)-min(a, c) for a, b, c in zip(p, q, center))
        l1 = sum(abs(a-b) for a, b in zip(cq, cr))
        assert loss <= excess+l1
        prob = 0
        for a, b, z in zip(q, r, base):
            grid = sorted({0, n, min(a/z, n), min(b/z, n)})
            for lo, hi in zip(grid, grid[1:]):
                threshold = (lo+hi)*z/2
                if (a > threshold) != (b > threshold):
                    prob += z*(hi-lo)/n
                count += 1
        assert prob*n == l1
    return count


def widths(n):
    # Greedy fresh rows over an exact Gram frame.
    rows = [tuple(prod(t) for t in combinations(x, 3))
            for x in product([-1, 1], repeat=n)]
    d = len(rows[0])
    for j in range(d//2):
        squares = [dot(x, x) for x in rows]
        assert sum(squares) == (d-j)*len(rows)
        pivot = min((i for i, v in enumerate(squares) if 8*v >= d),
                    key=squares.__getitem__)
        v = rows[pivot]
        assert 1024**2 * squares[pivot]/Q(d) >= 1024**2//8
        for i, row in enumerate(rows):
            factor = Q(dot(row, v), squares[pivot])
            rows[i] = tuple(a-factor*b for a, b in zip(row, v))
    return d//2


if __name__ == "__main__":
    if not __debug__:
        raise ValueError("Need assertions")
    print("subgraph intervals", sum(check_cap(n) for n in (3, 4, 5)))
    print("conditional variances", sum(widths(n) for n in (5, 6, 7)))
