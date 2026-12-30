"""Finite controls for neutral.md. Integers and exact rational counts only."""
from collections import defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import comb


def subsets(items):
    items = sorted(items)
    for r in range(len(items)+1):
        for s in combinations(items,r):
            yield frozenset(s)


def geometry(m,k):
    # Small examples use k >= 3 independently of floor(m/8).
    pool = set(range(1,m+1))
    h = m+1
    n = 2*m
    # M=n lets us use integer coordinates.
    M = n
    edges = list(combinations(sorted(pool),2))
    splits = {i:(pool-{i})|{h} for i in pool}
    groups = {i:defaultdict(list) for i in pool}
    corners = rows = valid = priced = 0
    for xs in combinations(sorted(pool),k):
        x = frozenset(xs)
        xe = list(combinations(xs,2))
        single = {j:(k-2)*int(j in x) for j in pool}

        def balance(v):
            a = {j:-n*single[j] for j in pool}
            for (j,l),c in v.items():
                a[j] += c
                a[l] -= c
            return a

        def vertex(i):
            return {(j,l):M*(int(i==j)-int(i==l)) for j,l in xe}

        a = {i:balance(vertex(i)) for i in x|{0}}
        maxima = {y: -10**6 for y in subsets(pool)}
        for signs in product((-M,M),repeat=len(xe)):
            sums = balance(dict(zip(xe,signs)))
            assert sum(max(0,z) for z in sums.values()) <= M
            for y in maxima:
                maxima[y] = max(maxima[y],sum(sums[j] for j in y))
            corners += 1
        for i in x:
            # g_i=M and all other auxiliary variables zero cover this
            # entire interval between the central and marked displays.
            v = vertex(i)
            for values in product(*[(0,b) if b else (0,) for b in v.values()]):
                sums = balance(dict(zip(xe,values)))
                assert all(value<=M*(i==j) for j,value in sums.items())
                valid += 1
        for y in maxima:
            common = len(y&x)
            assert maxima[y]==M*(2*common-common**2)
            if not y:
                continue
            for i in x|{0}:
                slack = M-sum(a[i][j] for j in y)
                actual = (1+(k-2)*common if i==0 else
                          1-int(i in y)+(k-1)*len((x-{i})&y))
                assert slack==M*actual
                if not common:
                    assert all(int(j in y)==int(l in y) for j,l in xe)
                    assert slack==M
                    priced += 1
                if common==1 and i in y:
                    assert not slack
                rows += 1
        for i in x|{0}:
            v = vertex(i)
            for label,b in splits.items():
                total = tuple(single[j] for j in sorted(b-{h})) + tuple(
                    v.get((j,l),0) for j,l in edges if j in b and l in b)
                groups[label][total].append((x,i))
    same = 0
    for i,g in groups.items():
        for group in g.values():
            if len(group)>1:
                (x,j),(y,r) = group
                assert x==y and {j,r}=={0,i}
                same += 1
    assert same == k*comb(m,k)
    return corners, rows, valid, priced, same


def rectangles(d):
    # Enumerate all support rectangles on three labels and restrict
    # each to disjoint pairs when it has no singleton intersection.
    sets = list(subsets(range(d)))
    masks = range(1<<len(sets))
    families = [[i for j,i in enumerate(sets) if a>>j&1] for a in masks]
    good = largest = 0
    for left in families:
        for right in families:
            counts = [len(x&y) for x in left for y in right]
            if 1 in counts:
                continue
            good += 1
            largest = max(largest,counts.count(0))
    assert largest == 2**d
    return good,largest


def fillers():
    cases = 0
    for m in range(24,201):
        k = m//8
        for t in range(1,k+1):
            left = Fraction(comb(m,k-t)*2**(m-k+t),comb(m,k)*2**(m-k))
            right = Fraction(2**t * comb(k,t),comb(m-k+t,t))
            assert left == right <= Fraction(2,7)**t
            cases += 1
    # A concrete polynomial-width budget with small exception probability.
    m = 8192
    k = m//8
    n = 2*m
    B = n**3
    t = (B*m*m-1).bit_length()
    assert B*Fraction(2,7)**t <= Fraction(1,m*m)
    assert B*k < 2**(3*n)
    assert Fraction(t-1,k)+Fraction(B,2**(3*n)) < Fraction(7,100)
    return cases, (m,t,k)


def shared():
    count = 0
    for p in product(range(5),repeat=4):
        for a,theta in product(range(5), range(3)):
            r = sum(x>theta for x in p)
            common = sum(min(x,a) for x in p)
            assert common <= r*a+len(p)*theta
            assert sum(abs(a-x) for x in p)==len(p)*a+sum(p)-2*common
            count += 1
    return count


if __name__=="__main__":
    print("corners, payments, intervals, neutral, matching pairs",geometry(8,3))
    print("valid rectangles, largest disjoint count",rectangles(3))
    print("filler counts, larger test",fillers())
    print("slot tests",shared())
