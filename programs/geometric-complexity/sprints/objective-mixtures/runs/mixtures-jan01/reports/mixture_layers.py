"""Exact checks on the nine-label fixture in the layers note, Python 3."""
from fractions import Fraction as F
from itertools import combinations, product

k = 9
I = [[F(i == j) for j in range(k)] for i in range(k)]
one = (1,)*k


def tr(A):
    return sum(A[i][i] for i in range(len(A)))


def transpose(A):
    return list(zip(*A))


def scale(v, A):
    return [[v*x for x in row] for row in A]


def add(A, B, s=1):
    return [[x+s*y for x,y in zip(a,b)] for a,b in zip(A,B)]


def dot(u, v):
    return sum(x*y for x,y in zip(u,v))


def mul(A, B):
    return [[dot(row,col) for col in transpose(B)] for row in A]


def norm(A):
    return max(abs(x) for row in A for x in row)


def outer(x):
    return [[F(a*b) for b in x] for a in x]


def inverse(A):
    n = len(A)
    aug = [list(a)+[F(i==j) for j in range(n)] for i,a in enumerate(A)]
    for i in range(n):
        # All matrices used here are positive definite.
        assert aug[i][i] > 0
        aug[i] = [x/aug[i][i] for x in aug[i]]
        for j in range(n):
            if i != j:
                aug[j] = [a-aug[j][i]*b for a,b in zip(aug[j],aug[i])]
    return [a[n:] for a in aug]


def center(P, M):
    A = mul(mul(P,M),P)
    return add(A,P,-tr(A)/tr(P))


def block(A, ids):
    return [[A[i][j] for j in ids] for i in ids]


def masks():
    for t in combinations(range(k),3):
        yield tuple(int(i in t) for i in range(k))


def moment(prices):
    A = scale(0,I)
    for w,x in prices:
        A = add(A,outer(x),w)
    return A


def exact_slots(R, E):
    # The fixture has tiny rational denominators. Use a smaller tolerance
    # than its nonzero pivot gaps, and short dyadic steps for this replay.
    piv = []
    for j in range(k):
        ids = piv+[j]
        C = block(R,ids)
        # Check positive pivots of C - 2^-12 I.
        try:
            inverse(add(C,block(I,ids),-F(1,4096)))
        except AssertionError:
            continue
        piv = ids
    T = mul([[r[j] for j in piv] for r in R],inverse(block(R,piv)))
    found = set()
    for pat in product((0,1), repeat=len(piv)):
        x = [dot(row,pat) for row in T]
        v = tuple(int(t>F(1,2)) for t in x)
        if sum(v)==3 and all(abs(t-b)<F(1,128) for t,b in zip(x,v)):
            found.add(v)
    assert found == {x for x in masks() if tuple(dot(r,x) for r in E)==x}
    assert tr(E)==len(piv)
    return len(found)


def hierarchy():
    # Each line meets every other in exactly one position.
    lines = [tuple(int(i in t) for i in range(k))
             for t in [(0,1,2),(0,3,6),(0,4,8),(0,5,7)]]
    assert all(dot(x,y)==1 for x,y in combinations(lines,2))
    avg = moment((F(1,84),x) for x in masks())
    P0 = add(I,outer(one),-F(1,9))
    assert not norm(center(P0,avg))
    eps = F(1,2**160)
    weights = [F(1,4),eps,eps,eps**2]
    terms = list(zip(weights,lines))
    M = add(moment(terms),avg,1-sum(weights))
    Z = center(P0,M)
    u = norm(Z)
    def coarse(A):
        return [[(x/norm(A)*2**50+F(1,2))//1 for x in row] for row in A]
    assert coarse(Z)==coarse(center(P0,moment(terms[:1])))
    P = P0
    H = 1
    counts = []
    for i, chosen in enumerate(((0,),(1,2),(3,))):
        assert Z==scale(H,center(P,M))
        u = norm(Z)
        assert u>0
        A = mul(mul(P,moment(terms)),P)
        S = scale(1/u,Z)
        tau = H*tr(A)/(tr(P)*u)
        assert add(S,I,tau)==add(scale(H/u,A),add(I,P,-1),tau)
        # Use a dyadic ceiling of the known exact shift for this test.
        step = F(1,2**96)
        R0 = [[step*((x+step/2)//step) for x in row] for row in S]
        shift = step*(-(-tau//step)+10)
        t = F(1,2**42)
        R = add(I,inverse(add(R0,I,shift+t)),-t)
        for l in chosen:
            assert weights[l] <= 2*k*u
            proj = tuple(dot(row,lines[l]) for row in P0)
            P = add(P,outer(proj),-F(1,2))
        E = add(I,P,-1)
        assert norm(add(R,E,-1))<F(1,2**33)
        counts.append(exact_slots(R,E))
        # Use 18 P instead of a larger determinant multiple.
        C = scale(18,P)
        assert all(v.denominator==1 for row in C for v in row)
        X = mul(mul(C,Z),C)
        Z = add(scale(18*tr(P),X),C,-tr(X))
        H *= tr(P)*18**3
    assert norm(Z)==0
    print("three positive layers, slot counts",counts,"then exact zero")


def baseline():
    # Distinct singles with one distinguished label. These are pair fields
    # for testing the subset identity. No support assumption is used.
    p = [F(1,3)+F(2*j-7,8192) for j in range(8)]+[F(1,3)]
    c = F(1,4)
    Y = [[p[i] if i==j else (p[i]+p[j])/2-c for j in range(k)] for i in range(k)]
    for i in range(8):
        Y[i][8]=Y[8][i]=F(1,12)-(p[i]-F(1,3))
    assert all(sum(row)==3*x for row,x in zip(Y,p))
    laws = []
    for m in masks():
        change = sum(p[i]-F(1,3) for i in range(8) if m[i])
        weight = F(1,84)+(F(-1,6) if m[8] else F(2,15))*change
        assert weight > 0
        laws.append((weight,m))
    assert sum(w for w,_ in laws)==1 and moment(laws)==Y
    count = 0
    for x in product((0,1), repeat=k):
        V = [j for j,a in enumerate(x) if a]
        z = len(V)-x[8]
        a = 1-sum(p[i] for i in V)+sum(Y[i][j] for i,j in combinations(V,2))
        b = 1-x[8]*p[8]-c*z*(z-1)/2
        b += sum((F(z-1,2)-1)*p[i]+x[8]*Y[i][8] for i in V if i!=8)
        assert a==b>=0
        count += 1
    print("distinguished-label expansion",count)


if __name__ == "__main__":
    hierarchy()
    baseline()
