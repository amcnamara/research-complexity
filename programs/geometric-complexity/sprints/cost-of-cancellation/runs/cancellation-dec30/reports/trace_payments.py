"""Small exact checks for the two sided trace count and reverse payments."""
from fractions import Fraction as F
from itertools import product
from math import comb


def rank(rows):
    basis = {}
    for r in rows:
        z = list(map(F, r))
        for j in sorted(basis):
            if z[j]:
                z = [a-z[j]*b for a,b in zip(z,basis[j])]
        j = next((i for i,v in enumerate(z) if v), None)
        if j is not None:
            basis[j] = [v/z[j] for v in z]
    return len(basis)


def affine(rows):
    if not rows:
        return 0
    return rank([[1]+list(r) for r in rows])-1


def face_cap(m,d):
    if not d:
        return 1
    a = m+1
    return 2**d*(comb(a-(d+1)//2,a-d)+comb(a-(d+2)//2,a-d))


def supports():
    # Rows and columns are masks. On an erased position a positive payment
    # forbids a zero. Select the active erased set first and restore zeros.
    cases = classes = 0
    for n in range(1,7):
        masks = range(1<<n)
        for erased in masks:
            for active in masks:
                if active & ~erased:
                    continue
                rows = [x for x in masks if x & erased == active]
                cols = [y for y in masks if y & active == 0]
                classes += 1
                patterns=set()
                for x in rows:
                    orig = tuple(y for y in masks if not (x & y))
                    restricted = tuple(y for y in cols if not (x & y & ~erased))
                    assert orig == restricted
                    patterns.add(orig)
                    cases += len(masks)
                vec = lambda z: [(z>>i)&1 for i in range(n) if not (erased>>i)&1]
                d = min(affine(list(map(vec,rows))),affine(list(map(vec,cols))))
                assert len(patterns) <= face_cap(n-erased.bit_count(),d)
    # Without conditioning on the active erased set the empty residual
    # row cannot distinguish [0,0] from [0,1].
    assert [0,0] != [0,1] and [0,0][:-1] == [0,1][:-1]
    print("classes, mask entries",classes,cases)


def cone():
    # Tiny deformed cube. U is a triangular linear map, c the output,
    # with both positive and negative signs in the original graph.
    U = [[],[-2],[1,3],[2,-2,-1]]
    c = [-1,1,-2,2]
    def split(coef,A,B):
        def side(s):
            return sum(abs(k)*(a if s*k>=0 else b) for k,a,b in zip(coef,A,B))
        return side(1),side(-1)
    def forward(x):
        A,B = [],[]
        gaps = []
        for t,row in zip(x,U):
            a,b = split(row,A,B)
            a += t
            A.append(max(a,b))
            B.append(b)
            gaps.extend((max(a,b)-a,max(a,b)-b))
        p,q = split(c,A,B)
        assert p-q==sum(k*(a-b) for k,a,b in zip(c,A,B))
        return q,gaps
    def reverse(mask):
        a = [max(-v,0) for v in c]
        b = [max(v,0) for v in c]
        g = [0]*8
        for i in reversed(range(4)):
            l = g[2*i] = a[i]*mask[i]
            r = g[2*i+1] = a[i]-l
            for j,k in enumerate(U[i]):
                a[j] += abs(k)*(l if k>=0 else r+b[i])
                b[j] += abs(k)*(r+b[i] if k>=0 else l)
        return g
    masks = list(product((F(0),F(1,2),F(1)), repeat=4))
    columns = [reverse(t) for t in masks]
    assert affine(columns) == affine([g[::2] for g in columns])
    ct=hits=0
    for x in product((-1,0,1),repeat=4):
        q,f = forward(x)
        for t,g in zip(masks,columns):
            loss = q - sum(x[i]*g[2*i] for i in range(4))
            assert loss == sum(a*b for a,b in zip(f,g)) >= 0
            if all((1-t[i])*f[2*i+1]==0 and t[i]*f[2*i]==0 for i in range(4)):
                assert not loss
                hits+=1
            ct+=1
    print("flow entries, compatible hits, dimension",ct,hits,affine(columns))


if __name__=='__main__':
    supports()
    cone()
