"""Finite incidence, variation and tied-tournament checks for the hour-five note."""
from fractions import Fraction as F


def rank(rows):
    basis = {}
    for values in rows:
        row = list(map(F,values))
        for k in sorted(basis):
            if row[k]:
                row = [x-row[k]*y for x,y in zip(row,basis[k])]
        pivot = next((k for k,x in enumerate(row) if x),None)
        if pivot is not None:
            basis[pivot] = [x/row[pivot] for x in row]
    return len(basis)


def rectangles(n):
    N = 1 << n
    # For each set of rows take every column avoiding all singleton intersections.
    good = [[(a & x).bit_count()!=1 for x in range(N)] for a in range(N)]
    best = 0
    for rows in range(1 << N):
        A = [a for a in range(N) if rows>>a & 1]
        X = [x for x in range(N) if all(good[a][x] for a in A)]
        best = max(best,sum(not (a & x) for a in A for x in X))
    assert best == N
    print("rectangles",n,1 << N,best)


def tournament(n):
    N = 1 << n
    # Two identical full maximum trees. Their output gate is persistently tied.
    # At a winning leaf use just one tree and follow its root-to-leaf path.
    marks, paths = {}, {}
    for a in range(1,N):
        price = [1-(1-(a & x).bit_count())**2 for x in range(N)]
        marked = {}
        for copy in range(2):
            level = price[:]
            while len(level)>1:
                nxt = []
                for j in range(0,len(level),2):
                    m = max(level[j:j+2])
                    nxt.append(m)
                    for k in (j,j+1):
                        if m>level[k]:
                            marked[copy,len(level),k] = m-level[k]
                level = nxt
            assert level == [1]
        marks[a] = marked
        for x in range(N):
            if price[x]!=1:
                continue
            for copy in range(2):
                path = {(copy,N>>i,x>>i) for i in range(n)}
                assert not path.intersection(marked)
                paths[a,x,copy] = path
    count = pivots = high = 0
    for a, marked in marks.items():
        for x in range(N):
            if a & x:
                continue
            W = [b for b in marks if (b & x).bit_count()==1]
            for change in range(3):
                cols = [paths[b,x,(0 if not change else ((b+a*x)>> (change-1)) & 1)] for b in W]
                Z = [{j for j in c if j in marked} for c in cols]
                coords = sorted(set().union(*Z))
                rows = [[marked[j] if j in z else 0 for j in coords] for z in Z]
                assert all(sum(row)==1 for row in rows)
                lin = rank(rows)
                assert lin == rank([[1]+row for row in rows])
                high += lin>1
                # Greedy triangular witness. The empty family has a vacuous hit.
                picked = []
                while True:
                    z = next((z for z in Z if z.isdisjoint(picked)),None)
                    if z is None:
                        break
                    picked.append(min(z))
                assert len(picked)<=lin
                assert all(not set(picked).issubset(marks[b]) for b in W)
                count += 1
                pivots += len(picked)
    print("disjoint tests, slots, positive variation",n,count,pivots,high)
    assert count==3*(3**n-2**n) and high


def errors():
    for m in range(2,51):
        t = F(1,2*(m-1))
        for i in range(m):
            y = [0 if i==j else 2*t for j in range(m)]
            assert sum(y)==1 and all(abs(v-t)<=t for v in y)
        assert m*t == F(1,2)+t
    print("near half",49)


if __name__=="__main__":
    for n in (1,2,3):
        rectangles(n)
    for n in (3,4,5,6):
        tournament(n)
    errors()
