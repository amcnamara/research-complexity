"""Finite tests for projected intersections and actual selector positions."""
from itertools import product
from math import prod

from layout import grid, make, selected


def oriented(bit):
    k, p = 2, 4
    ans = set()
    for u in product(range(2), repeat=p):
        for free in product(range(2), repeat=2*p):
            a = list(make(k, u))
            for v in range(p):
                start = 5*v + (1 if bit else 3)
                a[start:start+2] = free[2*v:2*v+2]
            assert selected(k,a,bit)
            ans.add(tuple(a))
    return ans


def projections():
    # Factor by independent blocks instead of enumerating 2^48 data.
    E = [oriented(0), oriented(1)]
    both = E[0] & E[1]
    assert both == {make(2,u) for u in product(range(2),repeat=4)}
    assert len(E[0]) == len(E[1]) == 2**12
    selectors = list(product(range(2),repeat=2))
    pairs = 0
    for x,y in product(selectors,repeat=2):
        full, retained = [], []
        for a,b in zip(x,y):
            block = E[a] & E[b]
            full.append(len(block))
            retained.append(len(block if a != b else {d[-4:] for d in block}))
        diff = sum(a != b for a,b in zip(x,y))
        assert prod(full) == 2**(8+8*(2-diff))
        assert prod(retained) == 2**8
        pairs += 1
    # Extra words fail the first identity check, and are private to their tag.
    tags = 0
    for seed in product(range(2),repeat=8):
        block = list(make(2,seed[:4]))
        block[0] ^= 1
        assert not any(selected(2,block,e) for e in (0,1))
        assert sum(seed[:2] == b for b in selectors) == 1
        tags += 1
    return pairs,tags


def raw(k):
    # Symbolic tables. Nonnegative entries are independent input labels.
    p, m = k*k, k**3
    n, f = 16*m, 2*m+1
    start = n-6*m-k
    assert f <= start
    expected = list(range(f)) + [-1]*(start-f)
    for i in range(k):
        expected.extend(make(k,tuple(range(f+p*i,f+p*(i+1)))))
    expected += list(range(f+m,f+m+k))
    def route(x):
        if x < f:
            return x
        if x < start:
            return -1
        if x >= n-k:
            return f+m+x-(n-k)
        # Drop low bits and divide the high part by six.
        t = x-start
        b = (t//p)//6
        h = t-6*p*b
        if h >= 5*p:
            return f+b*p+h-5*p
        v,j = divmod(h,5)
        row,col = divmod(v,k)
        if j in (1,2):
            row = (row+2*col+j-1) & (k-1)
        if j in (3,4):
            col = (col+2*row+j-3) & (k-1)
        return f+b*p+row*k+col
    counts = [0]*(f+m+k)
    for x in range(n):
        result = route(x)
        assert result == expected[x]
        if result >= 0:
            counts[result] += 1
    assert counts == [1]*f+[6]*m+[1]*k
    return n


def occupancy(k):
    # Exercise the difference between selected splits and all-port splits.
    p = k*k
    rows = [grid(k,v) for v in range(p)]
    for b in (0,1):
        color = [v//k if b else v%k for v in range(p)]
        split = [{r[j] for v,r in enumerate(rows) if color[v] != color[r[j]]}
                 for j in range(5)]
        assert not set.union(*(split[j] for j in ((0,3,4) if b else (0,1,2))))
        assert set.union(*split) == set(range(p))
    return 2*p


if __name__ == "__main__":
    print("selector pairs and extra tags", projections())
    print("raw addresses", sum(raw(1 << d) for d in range(1,7)))
    print("source and orientation pairs", sum(occupancy(k) for k in range(2,65)))
