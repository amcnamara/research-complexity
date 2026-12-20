"""Rational controls for signed row compression and the inverse rotation policy."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from random import Random


def dot(a,b):
    return sum(x*y for x,y in zip(a,b,strict=True))


def scale(a,t):
    return tuple(t*x for x in a)


def times(A,x):
    return tuple(dot(a,x) for a in A)


def norm(x):
    return sum(abs(i) for i in x)


def grad(A,x):
    s = tuple(1 if z>0 else -1 if z<0 else 0 for z in times(A,x))
    return times(zip(*A),s)


def sign_check():
    # In the plane absolute unit ball vertices lie on row kernels.
    # For signs include the rays themselves, both sectors and the zero tie.
    A = [(1,0),(0,1),(1,-1),(1,1),(2,1),(2,-1),(1,2),(1,-2)]
    rays = [(s*y,-s*x) for x,y in A for s in (-1,1)]
    directions = set(rays)
    for u,v in product(rays,repeat=2):
        directions.add(tuple(a+b for a,b in zip(u,v)))
    signs = {tuple((x>0)-(x<0) for x in times(A,y)):y for y in directions}
    assert len(signs)==33
    worst = F()
    for t in range(8):
        rng = Random(780+t)
        m = 2**15
        c = Counter(rng.choices(A,k=m))
        C = [scale(a,F(len(A)*c[a],m)) for a in A if c[a]]
        for y in signs.values():
            g = tuple(a-b for a,b in zip(grad(C,y),grad(A,y)))
            for z in rays:
                worst = max(worst, abs(dot(g,z))/norm(times(A,z)))
    assert 0 < worst < F(1,20)
    print('signed checks',8*len(signs)*len(rays),'max relative error',worst)
    for j in range(1,101):
        e = F(1,2**j)
        A = [(F(1,2),e/2),(F(1,2),-e/2),(0,1)]
        C = [(1,e),(0,1)]
        y = (0,1)
        assert norm(times(A,y))==norm(times(C,y))
        assert grad(C,y)[0]-grad(A,y)[0]==1


def rotation():
    # Dual-only compression. Keep one copy of parallel sign rows with
    # their total absolute weight, omitting zero rows. No penalty rows.
    n = 4
    alpha = F(1,n*n)
    I = [tuple(F(i==j) for i in range(n)) for j in range(n)]
    H = [scale(v,F(1,2)) for v in [(1,1,1,1),(1,-1,1,-1),
                                    (1,1,-1,-1),(1,-1,-1,1)]]
    R = [(F(3,5),F(-4,5),0,0),(F(4,5),F(3,5),0,0)]+I[2:]
    P = [scale(I[0],-1)]+I[1:]
    pairs = [(I,R),(H,H),(P,I),(R,P)]
    C = [[scale(v,F(1,16)) for v in product((-1,1),repeat=n)]]
    full = C.copy()
    for pair in pairs:
        def grow(rows):
            return [scale(times(O,v),F(1,2)) for O in pair for v in rows]
        weight = Counter()
        for v in grow(C[-1]):
            a = next(x for x in v if x)
            weight[scale(v,1/a)] += abs(a)
        C.append([scale(v,w) for v,w in weight.items()])
        full.append(grow(full[-1]))
        assert all(norm(times(C[-1],x))<=1 for x in I)
    checks = 0
    def test(t,y):
        nonlocal checks
        g = grad(C[t],y)
        assert g==grad(full[t],y)
        assert dot(g,y)==norm(times(C[t],y))
        assert max(map(abs,g))<=1
        if t:
            # From parent y pass O^T y/2 to either child.
            v = [times(O,test(t-1,scale(times(zip(*O),y),F(1,2))))
                 for O in pairs[t-1]]
            assert g==tuple((a+b)/2 for a,b in zip(*v))
            checks += 1
        return g
    objective = F()
    for e,s in product(I,(-1,1)):
        y = scale(e,s*alpha/2)
        objective += dot(test(len(pairs),y),y)
    assert objective**2 >= F(1,3*n*n) and objective/4>F(1,100*n)
    print('rotation row sizes',list(map(len,C)), 'vs',list(map(len,full)))
    print('rotation equations',checks,'objective before scaling',objective)


if __name__ == '__main__':
    sign_check()
    rotation()
