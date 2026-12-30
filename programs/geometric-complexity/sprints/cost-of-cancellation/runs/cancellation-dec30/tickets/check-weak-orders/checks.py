"""Adverse finite tests for the whole-word inequality. Run with python3 -B."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import exp, log, prod


def chains(t):
    """All weak orders with ties on pairs (selector, single bit).

    Carry a common denominator. With m pairs, U=m/2. The rational
    multiplier (16/15)^m dominates exp(U/8) and still has E[y] <= 1/s^2.
    """
    n = 2*t
    s = [16**m * 15**(n-m) for m in range(n+1)]
    prior = list(product((-1, 0, 1), repeat=t))
    weight = {a: 2**a.count(-1) for a in prior}
    assert sum(weight.values()) == 4**t
    record = {a: tuple(int(x == -1) for x in a for _ in range(2)) for a in prior}
    # Coalesce constant records. An all-low tie and an all-high tie agree.
    record = {a: tuple(x-min(v) for x in v) for a, v in record.items()}
    law = Counter()
    for a in prior:
        law[record[a]] += weight[a]
    joint = 0
    n_orders = 0
    for rank in product(range(n), repeat=n):
        if set(rank) != set(range(max(rank)+1)):
            continue
        n_orders += 1
        levels = []
        for r in range(max(rank), -1, -1):
            counts = [sum(v >= r for v in rank[2*i:2*i+2]) for i in range(t)]
            m = sum(counts)
            assert prod(8-c for c in counts)*s[m]**2 <= 8**t*s[0]**2
            levels.append((r, m))
        expectation = 0
        for a in prior:
            old = s[0]
            cover = best = old * 2**t
            hits = [rank[2*i+x] for i, x in enumerate(a) if x != -1]
            for r, m in levels:
                y = 2**(t-sum(v >= r for v in hits))
                cover += (s[m]-old)*y
                old = s[m]
                best = max(best, s[m]*y)
            assert best <= cover
            expectation += weight[a]*cover
            if rank == record[a]:
                joint += weight[a]*law[rank]*best
        assert expectation*s[n] <= 4**t*2**t*s[0]*(2*s[n]-s[0])
    # Adaptive chain and adaptive cutoff, with the class mass in the moment.
    assert 0 < joint <= 2*4**(2*t)*2**t*s[0]
    return n_orders, F(joint, 4**(2*t)*2**t*s[0])


def probe(cell, L):
    """All centering and covariance checks are exact. Log tests use floats."""
    size, h = len(cell), len(cell[0])
    deficit = 0
    for u in range(h):
        buckets = defaultdict(list)
        for row in cell:
            buckets[row[:u]].append(row[u])
        # Different irregular grids in [1-delta,1+delta], min step delta/L.
        def value(z):
            return F(127, 128) + F(z + int(z > u % (L-1)), 128*L)
        H, M, diag = 0.0, F(0), F(0)
        for values in buckets.values():
            mult = Counter(values)
            n = len(values)
            xi = {x: F(sum((int(x > y)-int(x < y))*b for y, b in mult.items()), n)
                  for x in mult}
            assert all(abs(v) <= 1 for v in xi.values())
            assert sum(a*xi[x] for x, a in mult.items()) == 0
            H += sum(a*log(n/a) for a in mult.values())/size
            cov = sum(a*xi[x]*value(x) for x, a in mult.items())
            assert 2*n*cov == sum(a*b*abs(value(x)-value(y))
                                  for x, a in mult.items() for y, b in mult.items())
            M += F(sum(a*b*abs(x-y) for x, a in mult.items() for y, b in mult.items()), n*size)
            diag += cov/size
        deficit += log(L)-H
        assert H <= 1 + log(1+2*M) + 1e-12
        assert diag >= M / (256*L)
        if exp(H) >= 2*exp(1):
            assert float(diag)+1e-12 >= exp(H-1)/(1024*L)
    assert abs(deficit-log(L**h/size)) <= 1e-11


def cells():
    small = list(product(range(3), repeat=2))
    for mask in range(1, 1 << len(small)):
        probe([x for i, x in enumerate(small) if mask >> i & 1], 3)
    grid = list(product(range(16), repeat=3))
    probe(grid, 16)
    groups = defaultdict(list)
    for x, y, z in grid:
        groups[(x+3*y+z) % 5, x == 0 and z < 2].append((x, y, z))
    for cell in groups.values():
        probe(cell, 16)
    return (1 << len(small)) + len(groups)


def visible():
    """One exact physical factorization with incompatible bad quarters.

    t=1, p=2, q=4. Q is the unit segment on the selector coordinate.
    Entries of X and word losses are in units of 1/256. P=2^18.
    Each distinct price is its own row. On any visible column v use
    g(v)[w] = (2P - w.v)/scale[w] and f(w) = scale[w] e_w.
    """
    unit, P = 256, 2**18
    half = P*unit//2
    blocks = range(4)
    subsets = range(4)
    # A nonstar subset is encoded by its two bits. A star has price type 0.
    def bit(s, a):
        return s >> a & 1
    def slack(X, A, S, U):
        return sum(X[4*a+j]*(bit(U, j) if bit(A, a) else bit(S, a))
                   - X[4*a+j]*bit(U, j)*bit(S, a)
                   for a in range(2) for j in blocks)
    count, negative, dropped = 0, 0, 0
    for level, X in enumerate(product((255, 257), repeat=8)):
        for A in subsets:
            # At selector zero the word loss is P minus the crossing sum.
            assert sum(X) < P*unit
            loss = {(S, U): slack(X, A, S, U) for S in subsets for U in range(16)}
            assert min(loss.values()) == 0
            scale = F(2)**(200 if (level+A) % 2 else -200)
            for label in range(2):
                # The label of an observed price may be parity of its type
                # plus the first level bit. Test every row at BOTH labels.
                accumulated = 0
                for j in blocks:
                    U = 15 ^ (1 << j)
                    margins = [loss[S, U] for S in subsets]
                    assert margins[A] == 0
                    if A == 0:
                        assert margins == [sum(X[4*a+j]*bit(S, a) for a in range(2))
                                           for S in subsets]
                    # Translation is 0 or 1/2. The bad subset at pair j is j.
                    translation = (label+j) % 2
                    extra = (2-translation)*half
                    gap = min(margins[S] for S in subsets if S != j)
                    assert (gap > 0) == (A == j)
                    # Insert a rare, very large positive residual.
                    D = -F(gap, 2) if A == j else (
                        F(half) if level == 0 and j == 3 else F(label, 2**40))
                    offset = (extra-D)/unit/scale
                    assert isinstance(offset, F) and offset >= 0
                    for S in subsets:
                        col = F(margins[S]+extra, unit)/scale
                        b = max(0, col-offset)
                        assert (col < offset) == (A == j == S)
                        assert scale*col*unit == margins[S]+extra
                        if S != j:
                            assert scale*b*unit == margins[S]+D
                        if S == A:
                            assert scale*b*unit == max(0, D)
                        count += 1
                    negative += A == 0 and D < 0
                    accumulated += max(0, D)
                if label == (A+int(X[0] > unit)) % 2:
                    dropped += accumulated > 8*unit
    assert negative > 0 and 0 < dropped < 1024
    return count, negative, dropped


def scale_checks():
    # Sufficient numerical inequalities in the count and final absorption.
    assert 2**20*3*2*128 > F(11, 4)**20
    assert F(1, 2**18)+F(3, 2**16)+F(1, 2**16) < F(1, 8192)
    assert 512*256**2 < 8192**2
    assert F(1, 2048)+F(1, 256) < F(1, 64)
    assert F(10+2, 1024) <= F(1, 64)  # log 2 >= 1/2
    assert F(6*2, 256)+F(1, 64) <= F(1, 8)
    assert 2**7 * 5**8 > 8**8  # 2^(-7/8) < 5/8
    assert F(1, 192*3**5) - F(1, 2**32) > F(1, 2**16)
    assert 2**100 + F(1, 2**47) < 2**101


if __name__ == "__main__":
    for t in (1, 2, 3):
        print("weak orders and adaptive moments", t, chains(t))
    print("conditional cells", cells())
    print("column tests, negative star shifts, dropped prices", visible())
    scale_checks()
    print("constant checks passed")
