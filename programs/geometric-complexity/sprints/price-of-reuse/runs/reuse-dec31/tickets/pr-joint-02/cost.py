"""Rational small controls for cancellation, the fourth moment and the subset charge."""
from fractions import Fraction as F
from itertools import product, combinations

def dot(x,y):
    return sum(a*b for a,b in zip(x,y))

def det(x,y):
    return x[0]*y[1]-x[1]*y[0]

def moments():
    n = 0
    for d in range(1,6):
        signs = list(product((-1,1),repeat=d))
        for v in product(range(-2,3),repeat=d):
            h = dot(v,v)
            if not h:
                continue
            p = [dot(v,x) for x in signs]
            assert sum(q*q for q in p) == len(signs)*h
            assert sum(q**4 for q in p) <= 3*len(signs)*h*h
            assert 24*sum(q>0 and 2*q*q>=h for q in p) >= len(signs)
            n += 1
    return n

def cone():
    n = 0
    for k in range(1,10):
        u = 1-F(1,2**k)
        for a,b,c,d in product(range(4),repeat=4):
            if a*d == b*c:
                continue
            for q,r in [(d,b),(c,a)]:
                v,w = q+u*r, -u*q-r
                assert abs(v+w) <= (1-u)*(abs(v)+abs(w))
                n += 1
    return n

def hull():
    def neg(v):
        return (-v[0],-v[1])
    def signs(v):
        return [tuple(1 if i<(x+4)//2 else -1 for x in v) for i in range(4)]
    sets = []
    for a,b in [((4,2),(-2,4)),((2,4),(4,2)),((4,-2),(2,4)),((4,2),(4,-2)),
                ((-2,4),(2,4)),((4,-2),(-2,4))]:
        assert all(tuple(map(sum,zip(*signs(v))))==v and dot(v,v)==20 for v in (a,b))
        sets.append((a,b,neg(a),neg(b)))
    normals = set()
    for g in sets:
        for u,v in combinations(g,2):
            normals.add((u[1]-v[1],v[0]-u[0]))
    pairs = solutions = 0
    for s in range(3,7):
        for chosen in combinations(sets,s):
            # All possible exposed edge normals in a planar Minkowski sum occur here.
            for v in normals:
                h = sum(max(dot(x,v) for x in g) for g in chosen)
                assert 16*h*h >= 20*s*s*dot(v,v)
                pairs += 1
            for target in product((-1,0,1),repeat=2):
                got, charge = [0,0], 0
                for l,(a,b,*_) in enumerate(chosen):
                    r = F(1,2**(l+1))
                    p = F(det(target,b),s*det(a,b))/r
                    q = F(det(a,target),s*det(a,b))/r
                    for i in range(2):
                        got[i] += r*(p*a[i]+q*b[i])
                    charge += 20*(r*(abs(p)+abs(q)))**2
                assert tuple(got)==target
                assert s*charge <= 16*dot(target,target)
                solutions += 1
    return pairs,solutions

def charge():
    n = 0
    for k in range(4,22):
        v = 6*2**k
        d,m,t = v//3,v//3,v//(3*((v//3).bit_length()))
        for w in (v*v,v*v*k,v**3):
            mult = (w+t*d-1)//(t*d)
            assert 30*w+62*mult*t*d <= 154*w
            for h in {1,d//3,d}:
                s = max(m-2,mult*h)
                assert 3*(s-m//2) >= s
                assert 3*(s-m//2) >= m
                assert m*h*w <= m*d*t*s
                n += 1
    return n

if __name__ == "__main__":
    print("moment vectors",moments(),"cofactor rows",cone(),
          "subset normals and reconstructions",hull(),"width checks",charge())
