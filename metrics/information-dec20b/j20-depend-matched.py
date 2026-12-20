"""Rational existence certificate and exact neutralities. No numerical dependencies."""
from fractions import Fraction as F
from itertools import combinations, product
from math import prod

K = ((0,-2,-2), (4,3,-1), (1,0,0), (0,1,0), (-2,-2,0), (0,0,1), (1,1,-1))
m = (1,2,4,8,8,8,4)
A = ((0,1,1,2,4,4,3), (1,0,2,4,2,4,2), (0,1,3,4,4,2,1), (1,2,0,4,4,4,0))
J = tuple(tuple(a*b for a,b in zip(row,m)) for row in zip(*K))
I = frozenset(range(8))


def dot(a, b):
    assert len(a) == len(b)
    return sum(x*y for x,y in zip(a,b))


def matrix(a,b):
    return tuple(tuple(dot(row,col) for col in zip(*b)) for row in a)


def norm(a):
    return max(sum(map(abs,row)) for row in a)


def monomial(v,powers):
    return prod(x**p for x,p in zip(v,powers))


def certify():
    w = tuple(dot(row, (19,9,29)) for row in K)
    assert w == (-76,74,19,9,-56,29,-1)
    c = tuple(F(t,10**13) for t in (11363742087122,10353557644861,17851557072966))
    B = tuple(tuple(F(t,10**6) for t in row) for row in
              ((-10345,1747,-30196), (1592,-4563,-6097), (-47436,-10512,-212188)))
    r = F(1,10**8)
    for row,a in zip(K,w):
        for side in (-1,1):
            u = monomial([v + (side if p>=0 else -side)*r for v,p in zip(c,row)],row)
            assert F(1,4) < u < 2 and abs(u-1)>F(3,100) and (u-1)*a>0
    U = [monomial(c,row) for row in K]
    q = [a/(u-1) for a,u in zip(w,U)]
    rel = max(abs(monomial(q,row)-1) for row in J)
    assert rel < F(1,10**9)
    jac = matrix(J, tuple(tuple(p*u/((1-u)*v) for p,v in zip(row,c)) for row,u in zip(K,U)))
    defect = norm(tuple(tuple(int(i==j)-x for j,x in enumerate(row))
                        for i,row in enumerate(matrix(B,jac))))
    print("center residual < 1e-9", rel < F(1,10**9), "preconditioning error < 1/100",defect<F(1,100))
    assert defect < F(1,100)
    assert min(c)-r>1 and norm(K)<=8 and norm(J)<=40 and norm(B)<F(3,10)
    jac_change = 40*8*r*(16/F(3,100)**2+2/F(3,100))
    assert defect + norm(B)*jac_change < F(1,4)
    assert norm(B)*2*F(1,10**9) + r/4 < r


def neutralities():
    reps = ("0246","0347","0356","0357","0457","0467","0567")
    color = {}
    for i,s in enumerate(reps):
        for j in I:
            x = frozenset((int(t)+j)%8 for t in s)
            for a in (x,I-x):
                assert color.setdefault(a,i) == i
    assert len(color)==70
    assert tuple(list(color.values()).count(j) for j in range(7))==tuple(2*v for v in m)
    assert matrix(A,K)==((0,0,0),)*4
    # Verify that the pair indicators (averaged by cyclic distance) span
    # precisely the four-dimensional allowed space of log weights.
    for j in range(1,5):
        for k in range(7):
            assert sum((0 in x)==(j in x) for x,i in color.items() if i==k)==2*A[j-1][k]
    from itertools import permutations
    def det(cols):
        return sum((-1)**sum(a>b for a,b in combinations(p,2))*prod(A[j][k] for j,k in enumerate(p))
                   for p in permutations(cols))
    assert det((0,1,4,6)) != 0
    assert [K[i] for i in (2,3,5)]==[(1,0,0),(0,1,0),(0,0,1)]
    n = 0
    for a,b,c in combinations(I,3):
        for y in product((0,1),repeat=3):
            hit = [i for x,i in color.items() if tuple(int(v in x) for v in (a,b,c))==y]
            assert all(sum(K[i][j] for i in hit)==0 for j in range(3))
            n += 1
    for bits in product((0,1),repeat=8):
        x = frozenset(j for j,b in enumerate(bits) if b)
        expected = K[color[x]] if x in color else (0,0,0)
        assert tuple(sum(K[i][j] for a,i in color.items() if a<=x) for j in range(3)) == expected
    print("triple cells at count four",n,"all-word degree checks",2**8,"minor",det((0,1,4,6)))


if __name__ == "__main__":
    certify()
    neutralities()
