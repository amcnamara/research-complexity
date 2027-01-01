"""Exact direct-mixture controls for the tree upper and its dimension test."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
from math import factorial


def fork(a, b):
    while a != b:
        a //= 2
        b //= 2
    return a


def fractional():
    # All 4-leaf assignments on a half-unit grid. Include arbitrary
    # tying of the caps. Each edge can independently be lowered.
    paths = [(i//2, 1) for i in range(4, 8)]
    choices = [tuple(x for x in product(range(3), repeat=2) if sum(x) <= 2)
               for _ in paths]
    tested = 0
    for values in product(*choices):
        x = [dict(zip(path,v)) for path,v in zip(paths,values)]
        caps = {}
        for i, j in combinations(range(4),2):
            w = fork(4+i,4+j)
            c = min(x[i][w], x[j][w])
            if w > 1:
                c = min(c,2-x[i][1]-x[j][1])
            assert -2 <= c <= 2
            caps[i,j] = c
        for i,j,k in combinations(range(4),3):
            assert caps[i,j]+caps[i,k]+caps[j,k] <= 2
            tested += 1
    return tested


def placements():
    edges = tuple(combinations(range(8),2))
    triples = tuple((i,j,k) for i,j,k in combinations(range(8),3))
    trunk = {(i,j):fork(i,j) for i in range(8,16) for j in range(8,16) if i != j}
    main = Counter()
    tests = 0
    for case in range(3):
        # Last pair can carry constants. 2,3 become copies with one
        # sign in case 1. In case 2, so do 0,1, on a different bit.
        P = tuple((i,i+1) for i in range(0,8,2)
                  if i >= 4 or case == 0 or (i == 0 and case == 1))
        target = [{(0,2),(1,3)}, {(0,2),(0,3)},
                  {(0,2),(0,3),(1,2),(1,3)}][case]
        hist = Counter()
        totals = Counter()
        for places in permutations(range(8,16)):
            marks = [0]*8
            for i,j in P:
                marks[i] = marks[j] = trunk[places[i],places[j]]
            if case == 1 and marks[0] == 1:
                for i in (2,3):
                    if (places[i] >= 12) != (places[0] >= 12):
                        marks[i] = 1
            if case == 2:
                for i in range(4):
                    marks[i] = int((places[i] >= 12) == (i >= 2))
            q = {}
            for i,j in edges:
                q[i,j] = (1 if marks[i] == trunk[places[i],places[j]] else -1
                          ) if marks[i] and marks[i] == marks[j] else 0
            for i,j,k in triples:
                s = q[i,j]+q[i,k]+q[j,k]
                assert s <= 1
                if (i,j) in P or (i,k) in P or (j,k) in P:
                    assert s == 1
                tests += 1
            a = q[0,2] if case == 0 else 0
            hist[a] += 1
            for e,v in q.items():
                totals[a,e] += v
        count = factorial(8)
        if case == 0:
            assert hist[1] == hist[-1] and 8*hist[1] >= count
        for i,j in edges:
            # All ordered pairs of placements by their score. This
            # multiplicity also accounts for the first tree winning ties.
            gain = sum(totals[a,(i,j)]*(2*sum(hist[b] for b in hist if b<a)+hist[a])
                       for a in hist)
            if (i,j) in P:
                assert gain == count**2
            elif (i,j) in target:
                assert gain*32 >= 7*count**2
                main[case] = Fraction(gain, count**2)
            elif j >= 4:
                assert gain == 0
            elif case != 0 and i//2 == j//2:
                assert gain <= 0
    return tests, [str(main[k]) for k in range(3)]


def trace():
    m = 5
    pairs = list(combinations(range(m),2))
    p = len(pairs)
    idx = {e:t+1 for t,e in enumerate(pairs)}
    sums = [[0]*p for _ in pairs]
    count = 0
    for pi in permutations(range(m)):
        for signs in product((-1,1),repeat=m):
            r = [signs[i]*signs[j]*idx[tuple(sorted((pi[i],pi[j])))] for i,j in pairs]
            for i,x in enumerate(r):
                for j,y in enumerate(r):
                    sums[i][j] += x*y
            count += 1
    norm = sum(a*a for a in idx.values())
    assert all(sums[i][j]*p == (count*norm if i == j else 0)
               for i,j in product(range(p),repeat=2))
    # Two further independent choices for coordinate spaces. Signs
    # preserve these spaces so only permutations need be counted.
    def image(pi):
        return {tuple(sorted((pi[i],pi[j]))) for i,j in pairs[:3]}
    spaces = [image(pi) for pi in permutations(range(m))]
    dims = [len(set(pairs[:3]) & s & t) for s,t in product(spaces,repeat=2)]
    assert sum(dims)*p**2 == len(dims)*3**3 and min(dims) == 0
    return count, len(dims), dims.count(0)


if __name__ == "__main__":
    print("fractional triangle bounds:", fractional())
    print("placement triangle bounds, target means:", *placements())
    print("signed actions, intersection pairs, trivial:", *trace())
