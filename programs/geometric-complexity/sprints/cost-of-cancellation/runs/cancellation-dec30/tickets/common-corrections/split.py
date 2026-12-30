"""Finite tests of the signed split. This is a row system, not a circuit."""
from itertools import product, combinations
from collections import defaultdict
from fractions import Fraction
from math import prod


def rank(rows):
    piv = {}
    for row in rows:
        v = list(map(Fraction,row))
        for i, x in enumerate(v):
            if not x:
                continue
            if i in piv:
                v[:] = [a-x*b for a,b in zip(v,piv[i])]
            else:
                piv[i] = [a/x for a in v]
                break
    return len(piv)


def check(private):
    p, t, q = 3, 3, 2
    cells = list(product(range(t),range(q)))
    h = p*q
    def prefix(c,l):
        _,j = cells[c]
        return [int(a//p == j and a%p < l) for a in range(h)]
    # Column = shared edge readings, unit cell, and private edge readings.
    coords = sorted(private)
    def lift(c,l):
        x = prefix(c,l)
        return x+[int(u==c) for u in range(len(cells))]+[
            int(cells[c][0]==i)*x[a] for i,a in coords]
    def common(c,l):
        x = prefix(c,l)
        for i,a in coords:
            if cells[c][0] == i:
                x[a] = 0
        return tuple(x)

    parts = defaultdict(list)
    for array in product(range(1,p+1), repeat=len(cells)):
        parts[tuple(common(c,l) for c,l in enumerate(array))].append(array)
    checked = 0
    for key, arrays in parts.items():
        ref = arrays[0]
        readings = [[] for _ in range(t)]
        for c,(i,j) in enumerate(cells):
            for l in sorted({a[c] for a in arrays}):
                x = lift(c,l)
                base = lift(c,ref[c])
                diff = [u-v for u,v in zip(x,base)]
                payment = []
                for a in range(h):
                    hidden = sum(diff[h+len(cells)+k] for k,pair in enumerate(coords) if pair[1]==a)
                    # Each private slot subtracts its active reference offset.
                    hidden -= sum(diff[h+c0]*prefix(c0,ref[c0])[a]
                                  for c0,(i0,_) in enumerate(cells) if (i0,a) in private)
                    # A dense mixed sum and its negative have zero joint payment.
                    noise = sum((i+a+1)*v for i,v in enumerate(diff))
                    payment.append(hidden + noise - noise)
                    assert diff[a]-hidden-sum(key[c0][a]*diff[h+c0]
                                              for c0 in range(len(cells))) == 0
                assert payment == [v-w for v,w in zip(prefix(c,l),prefix(c,ref[c]))]
                readings[i].append(payment)
                checked += 1
        count = [len({a[c] for a in arrays}) for c in range(len(cells))]
        for i in range(t):
            assert sum(count[i*q+j]-1 for j in range(q)) == rank(readings[i])
        assert len(arrays) <= prod(count)
    print(len(parts), "classes,", max(map(len,parts.values())), "max size,", checked, "readings")


def triangular():
    for p in range(2,10):
        for m in range(2,p+1):
            for A in combinations(range(1,p+1),m):
                assert rank([[int(A[0] < k <= l) for k in range(1,p+1)]
                             for l in A[1:]]) == m-1


if __name__ == "__main__":
    triangular()
    check(set())
    check({(i,a) for i in range(3) for a in range(6) if (i+a)%2==0})
    check(set(product(range(3),range(6))))
