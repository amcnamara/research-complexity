"""Exact checks for i20-depend. Log weights use bits. All parity counts
suppress a common factor of four per block. No floating point tests.
"""
from itertools import permutations, product
from math import comb


def plateau(r, h):
    w = [max(4**k, 4**h * 2**(k % 2)) for k in range(r + 1)]
    z = sum(comb(r, k) * v for k, v in enumerate(w))
    a, b = 5**r, 2**r * 4**h
    assert a <= z <= a + 2*b
    overlap = sum(comb(r, k)*min((2**r)*v, z) for k, v in enumerate(w))
    assert overlap >= min(b, z)
    for k in range(r):
        lo, hi = sorted(w[k:k+2])
        assert 2*lo <= hi <= 4*lo  # contrast, atom floor
    for k in range(r-1):
        if k > h:
            assert w[k]*w[k+2] == w[k+1]**2
    # For k <= h+2, the product weight 4^k is at most 16 times the floor.
    bad = sum(comb(r, k)*w[k] for k in range(min(h+2, r)+1))
    assert bad <= 16*b


def tent(r, h):
    # Relative log weight for an exact 000 match, another even, or odd.
    def value(d, a, b):
        return 2*((a != 2)+(b != 2)) + max(0, h-d-(a != 0)-(b != 0))

    def mixed(d):
        return max(abs(value(d, a, b)-value(d, c, b)
                       -value(d, a, e)+value(d, c, e))
                   for a,b,c,e in product(range(3), repeat=4))

    assert max(mixed(d) for d in range(r-1)) == 1
    assert all(not mixed(d) for d in range(h, r-1))
    for d in range(r):
        log = [2*(a != 2) + max(0,h-d-(a != 0)) for a in range(3)]
        assert max(log) - min(log) <= 3
        assert log[0] + 3*log[1] - 4*log[2] >= 8


def paths():
    """Recompute local differences along accepted moves on a parity table.
    Exhaust all ordered 3-site sections, anchors and requests. The constants
    exercise both skip reasons, independently of the asymptotic regime.
    """
    n, B, delta = 5, 10, 1
    def f(x):
        a,b,c,d,e = x
        return 12*sum(x) + 4*a*b*c - 3*a*d*e + 2*c*d + b*e

    def setbit(x, j, v):
        return x[:j]+(v,)+x[j+1:]

    def change(x, j, v):
        return f(setbit(x,j,v))-f(x)

    def mixed(x, i, j):
        if i == j:
            return 0
        return abs(change(x,i,1-x[i])-change(setbit(x,j,1-x[j]),i,1-x[i]))

    states = list(product(range(2), repeat=n))
    rows = {(x,i): [mixed(x,i,j) for j in range(n)] for x in states for i in range(n)}
    D = max(sum(sum(rows[x,i]) for i in range(n)) for x in states)
    L = max(abs(change(x,i,1-x[i])) for x in states for i in range(n))
    tests = heavy = loaded = 0
    for anchor, order, wants in product(states, permutations(range(n),3), product(range(2),repeat=3)):
        x = target = anchor
        budget = [0]*n
        skips = linear = 0
        for t,(i,v) in enumerate(zip(order,wants)):
            assert sum(budget) <= t*B
            unused = set(range(n)).difference(order[:t])
            forbidden = {j for j in unused if sum(rows[x,j]) > B or budget[j] > delta}
            assert len(forbidden)*B*delta <= D*delta+t*B*B
            diff = change(anchor,i,v)
            assert abs(change(x,i,v)-diff) <= budget[i]
            linear += diff
            target = setbit(target,i,v)
            if i in forbidden:
                skips += 1
                heavy += sum(rows[x,i]) > B
                loaded += budget[i] > delta
            else:
                budget = [a+b for a,b in zip(budget,rows[x,i])]
                x = setbit(x,i,v)
        assert abs(f(target)-f(anchor)-linear) <= len(order)*delta+2*L*skips
        tests += 1
    assert heavy and loaded
    return tests, heavy, loaded


if __name__ == "__main__":
    for size in range(2,65):
        for level in range(size+1):
            plateau(size, level)
            if 0 < level < size:
                tent(size, level)
    print("plateau and tent checks passed through 64 blocks")
    print("paths, degree flags, load flags:", *paths())
