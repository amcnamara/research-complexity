"""Check active-span decoding with nuisance coordinates. Exact arithmetic."""
from fractions import Fraction
from itertools import product
from math import comb


def rref(rows):
    a = [list(map(Fraction,row)) for row in rows]
    n = 0
    for j in range(len(a[0])):
        k = next((i for i in range(n,len(a)) if a[i][j]),None)
        if k is None:
            continue
        a[n],a[k] = a[k],a[n]
        a[n] = [x/a[n][j] for x in a[n]]
        for i,row in enumerate(a):
            if i != n and row[j]:
                a[i] = [x-row[j]*y for x,y in zip(row,a[n])]
        n += 1
    return a[:n]


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def check():
    # Order of coordinates: common kernel, dummy pairs, cells, prefixes.
    r,z,n,p = 2,2,5,3
    h = 2*p
    def unit(k,i):
        return [int(i==j) for j in range(k)]
    count = 0
    maps = set()
    for lengths in product(range(1,p+1),repeat=n):
        M = [[int(k//p == a%2 and k%p < l) for k in range(h)] for a,l in enumerate(lengths)]
        # The D part of a through column carries a minus in the pairing.
        columns = []
        for a,row in enumerate(M):
            columns.append([(3*a+l+count)%7-3 for l in range(r)]
                           +[(a+l+count)%2 for l in range(z)]+unit(n,a)+[-x for x in row])
        for j in range(z):
            columns.append([j+count,1-j]+unit(z,j)+[0]*(n+h))
        # All graph rows vanish. Add rows with arbitrary kernel readings.
        pure = [[0]*(r+z)+[row[k] for row in M]+unit(h,k) for k in range(h)]
        rows = list(pure)
        for i in range(r):
            extra = unit(r,i)+[-col[i] for col in columns[n:]]
            rows.append(extra+[-dot(extra,col) for col in columns[:n]]+[0]*h)
        # Mix the spanning list, with duplicates and zero rows.
        for i in range(len(rows)):
            rows[i] = [x+3*y for x,y in zip(rows[i],rows[(i+1)%len(rows)])]
        assert not any(dot(row,col) for row in rows for col in columns)
        reduced = rref(rows+rows[:2]+[[0]*len(rows[0])])
        assert len(reduced) == h+r
        zero_last = [row for row in reduced if not any(row[:r])]
        assert zero_last == rref(pure)
        maps.add(tuple(map(tuple,zero_last)))
        count += 1
    assert len(maps) == count == p**n
    print(count,"distinct decoded maps")


def marks():
    for g in range(1,9):
        for cap in range(1,g+1):
            assert sum(2**m*comb(g,m) for m in range(1,cap+1)) == sum(
                0 < sum(a != 0 for a in labels) <= cap for labels in product((-1,0,1),repeat=g))
    print("slot counts through 8 labels")


if __name__ == "__main__":
    check()
    marks()
