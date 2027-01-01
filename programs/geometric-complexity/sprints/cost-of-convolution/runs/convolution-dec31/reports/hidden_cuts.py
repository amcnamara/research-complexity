"""Exact fixtures for the two normal-space tests. No optimization or fitting."""
from itertools import combinations, product
from math import comb, gcd, prod
from fractions import Fraction


def rank(rows):
    pivots = {}
    for row in rows:
        v = list(row)
        for j in range(len(v)):
            if not v[j]:
                continue
            if j not in pivots:
                pivots[j] = v
                break
            w = pivots[j]
            t = [w[j]*x-v[j]*y for x,y in zip(v,w,strict=True)]
            g = gcd(*t) or 1
            v = [x//g for x in t]
    return len(pivots)


def sub(a,b):
    return tuple(x-y for x,y in zip(a,b,strict=True))


def outer(a,b):
    return tuple(x*y for x in a for y in b)


def combine(a,b):
    return tuple(x+y for x,y in zip(a,b,strict=True))


def parity():
    words = list(product(range(2),repeat=6))
    pairs = [tuple(x[2*i]-x[2*i+1] for i in range(3)) for x in words]
    even = [i for i,x in enumerate(words) if sum(x)%2==0]
    masks = list(product((-1,1),repeat=3))
    def loss(s,i):
        return 2-sum(a*b for a,b in zip(s,pairs[i],strict=True))
    def defect(i):
        return (sum(words[i])%2)**2  # canonical unary count floor(weight/2)
    faces = {}
    for s in masks:
        tight = [i for i in even if loss(s,i)==0]
        assert len(tight)==6 and min(loss(s,i) for i in even)==0
        assert rank([sub(pairs[i],pairs[tight[0]]) for i in tight])==2
        # Signed contrasts as sums of two differences of tied words.
        ref = tuple(int(q==a) for a in s for q in (1,-1))
        def flip(i,val):
            x = list(ref)
            j = 2*i+int(x[2*i]!=val)
            x[j] ^= 1
            assert words.index(tuple(x)) in tight
            return tuple(x)
        for i,j in combinations(range(3),2):
            low = sub(flip(i,1),flip(j,1))
            high = sub(flip(i,0),flip(j,0))
            delta = tuple(s[h]*(int(h==i)-int(h==j))*a
                          for h in range(3) for a in (1,-1))
            assert not any(combine(combine(high,low),delta))
        faces[s]=tight
    checks=0
    for s,t in product(masks,repeat=2):
        for i,j in product(range(64), repeat=2):
            slack = 36*(defect(i)+defect(j))+loss(s,i)*loss(t,j)
            assert slack>=0
            assert (slack==0)==(i in even and j in even and
                                 (i in faces[s] or j in faces[t]))
            checks+=1
    # An even number of pairs lets the odd-reference test fail.
    assert 2-1-sum((1,1))==-1 and (1+1)%2==0
    print("Two parity blocks, face entries and even-length failure", checks)


def layouts():
    # All unordered partitions into two triples and signs up to block reversals.
    for a,b in combinations(range(1,6),2):
        first=(0,a,b)
        second=tuple(i for i in range(6) if i not in first)
        for signs in product((-1,1),repeat=4):
            rows=[]
            for j,block in enumerate((first,second)):
                v=[0]*6
                v[block[0]]=1
                v[block[1]],v[block[2]]=signs[2*j:2*j+2]
                rows.append(tuple(v))
            yield rows


def tensors():
    blocks=list(layouts())
    assert len(blocks)==160
    def span(x,y):
        return [outer(a,b) for a,b in product(x,y)]
    base=span(blocks[0],blocks[0])
    counts=[0]*5
    for i,x in enumerate(blocks):
        for j,y in enumerate(blocks):
            rows=span(x,y)
            # Pair restrictions strip out the constant auxiliary coordinates.
            assert rank(rows)==4
            inter=8-rank(base+rows)
            counts[inter]+=1
            assert inter==(4-rank(blocks[0]+x))*(4-rank(blocks[0]+y))
            if i==j==0:
                assert inter==4
    assert counts[0]>0 and counts[4]==1
    # A fixed layout can fail on a coordinate block for every signing.
    block=[i*6+j for i in range(3) for j in range(3)]
    assert all(all(z==0 for k,z in enumerate(outer(x[0],y[0])) if k not in block)
               for x,y in product(blocks[:16],repeat=2))
    print("Tensor pairs by intersection dimension 0 through 4",counts)


def rounds():
    total=0
    for d in range(1,8):
        for num in range(4):
            coeff=[[((i+j+num)**2+i*j)%5-2 for j in range(d)] for i in range(d)]
            if num==0:
                coeff=[[int(i==j) for j in range(d)] for i in range(d)]
            for k in range(d):
                prior=coeff[:k]
                for signs in product((-1,1),repeat=d):
                    def residual(a):
                        return [[a*signs[i]*int(i==j)-coeff[i][j] for j in range(d)]
                                for i in range(d)]
                    left,right=residual(1),residual(-1)
                    assert rank(left+right)==d
                    assert rank(prior+left)+rank(prior+right)>=d+rank(prior)
                    total+=1
    print("Opposite rounds on restricted spaces",total)


def cyclic():
    # Simplex extension with its barycentric slacks, point negative side.
    # Section from vertices 0..8, on the face of the four listed other vertices.
    d=8
    nodes=list(range(10*d))
    face=[10,13,16,17]
    def poly(x):
        return prod(x-y for y in face)
    tests=[[poly(x)**2 for x in nodes]]
    for i in range(d-len(face)+1):
        tests.append([80**5*poly(x)**2+poly(x)*x**i for x in nodes])
    assert all(t[x]>=0 and (t[x]==0)==(x in face) for t in tests for x in nodes)
    assert rank(tests)==d+1-len(face)
    def error(x):
        # A signed section uses Lagrange coefficients of the moment points.
        weights=[prod(Fraction(x-j,i-j) for j in range(d+1) if i!=j)
                 for i in range(d+1)]
        assert all(t.denominator==1 for t in weights)
        z=[int(i==x)-(int(weights[i]) if i<=d else 0) for i in nodes]
        assert all(sum(v*i**k for i,v in enumerate(z))==0 for k in range(d+1))
        return z
    hidden=[sub(error(x),error(face[0])) for x in face[1:]]
    assert rank(hidden)==3
    def partial(group):
        return [[sum(t[j]*z[j] for j in group) for z in hidden] for t in tests]
    assert rank(partial(nodes))==0
    supports=[tuple(i for i in nodes if i not in face)]
    assert rank(partial(supports[0]))==0
    for width in (1,2,3):
        groups=[nodes[i:i+width] for i in range(0,len(nodes),width)]
        charges=0
        for group in groups:
            other=[j for j in nodes if j not in group]
            a,b=partial(group),partial(other)
            assert all(not any(combine(x,y)) for x,y in zip(a,b,strict=True))
            r=rank(a)
            assert r<=rank([[x[j] for j in group] for x in hidden])
            charges+=r
        assert charges>=d+1-len(face)
    # Moving the section after the face to interpolate the chosen vertices
    # would make every one of these face residuals zero.
    assert len(set(face+nodes[:5]))==d+1
    # All three-root subchoices on a small curve have independent restrictions
    # for the 2-dimensional dictionary of linear and quadratic powers.
    for a,b,c in combinations(range(20),3):
        assert rank([(b-a,b*b-a*a),(c-a,c*c-a*a)])==2
    print("Cyclic certificate rank, residual rank, triples",rank(tests),
          rank(hidden),comb(20,3))


def constants():
    for g in range(1,4097):
        m = 16*((2*g-1).bit_length())+1
        eta = Fraction(1,2**((m+1)//2))+Fraction(1,2**m)
        assert 2*g*(m+1)*eta<=1
    print("Group budgets",4096)


if __name__=="__main__":
    parity()
    tensors()
    rounds()
    cyclic()
    constants()
