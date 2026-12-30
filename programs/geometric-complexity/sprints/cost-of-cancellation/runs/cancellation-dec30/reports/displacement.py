"""Exact small tests for the displacement bound and the auxiliary products."""
from itertools import product
from math import comb
from probe_center import rank


def transform(rows, T):
    q = len(T)
    return [[sum(row[b+i]*T[i][j] for i in range(q))
             for b in range(0, len(row), q) for j in range(q)] for row in rows]


def check(N, q):
    words = list(product(range(2), repeat=N))
    unit = [[int(i == j) for j in range(q)] for i in range(q)]
    shift = unit[1:] + [[0]*q]
    rotate = unit[1:] + [unit[0]]
    diag = [[(i+1)*x for x in row] for i, row in enumerate(unit)]
    jordan = [[a+b for a,b in zip(u,v)] for u,v in zip(unit,shift)]
    pairs = [(i, (i+1) % N) for i in range(N)]
    # A row basis of the binary product slacks including the linear readings.
    linear = [[(a[i] if i < N else 1)*x for a in words for x in e]
              for i in range(N+1) for e in unit]
    extra = [[a[i]*a[j]*(i+1)**k for a in words for k in range(q)] for i,j in pairs]
    mixed = linear + extra
    b = rank(linear)
    assert b == (N+1)*q and rank(mixed) == b+N
    assert all(rank(linear+transform(linear,T)) == b for T in [shift,rotate,diag,jordan])
    cases = 0
    for T in [shift,rotate,diag,jordan]:
        orbit = mixed[:]
        rows = mixed
        excess = rank(mixed+transform(mixed,T))-rank(mixed)
        assert excess >= N-q
        for _ in range(1,q):
            rows = transform(rows,T)
            orbit += rows
        h = rank(orbit)
        assert q*(N+1) <= h <= b+N+(q-1)*excess
        if T == shift:
            assert h == q*(2*N+1)
        cases += 1
    # Independently evaluate the support test on opposite oriented bit slots.
    masks = [(i,s,j) for i in range(N) for s in (0,1) for j in range(q)]
    for v in unit+[[1]*q,list(range(1,q+1))]:
        F = [[int(a[i] == s)*v[j] for i,s,j in masks] for a in words]
        h = rank(F)
        assert h == N+1 and sum(comb(len(masks),k) for k in range(h)) >= len(words)
        for a,w in zip(words,F):
            for other in words:
                for k in range(q):
                    got = sum(z*(1 << i)*(2*s-1) for z,(i,s,j) in zip(w,masks)
                              if j == k and other[i] != s)
                    assert got == v[k]*sum((x-y)*(1<<i) for i,(x,y) in enumerate(zip(a,other)))
    return cases, len(words)**2 * q * (q+2)


if __name__ == "__main__":
    for shape in [(3,2),(4,2),(4,3)]:
        print(shape, check(*shape))
