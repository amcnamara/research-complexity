"""Exact real-tag, illegal-coherence and complement decoder controls."""
from fractions import Fraction as F
from itertools import product
from math import prod
from functools import cache

bits = (0,1)


@cache
def angle(n,i):
    t = F(i,64*n)
    return (1-t*t)/(1+t*t), 2*t/(1+t*t)


def add(x,y):
    a,b = x
    c,d = y
    return a*c-b*d,a*d+b*c


def element(x,y,H):
    return sum(a*b*r for a,b,r in zip(x,y,H))


@cache
def check_pair(n,i,j,a,b):
    # Determine the actual diagonal scores from overlaps, without trig.
    def tag(c,k):
        return add(angle(n,c),angle(n,k))
    good = tag(i,a), tag(j,b)
    wrong = tag(i,b), tag(j,a)
    I,Z = (1,1),(1,-1)
    u = element(*good,I)
    if i == j or a == b:
        scores = (1/u,1/u)
    else:
        v = element(*wrong,I)
        c = element(*wrong,Z)
        assert c == element(*good,Z) and c > F(1,2)
        scores = tuple((c-s*v)/(c*(u-v)) for s in Z)
        assert not element(*wrong,scores)
    assert max(map(abs,scores)) <= 2*(128*n)**2
    assert element(*good,scores) == 1
    return scores


def orientation(n):
    # Fix a target edge. Each changed leaf may be reversed independently.
    count = 0
    for i,j in [(0,1),(n-1,n-2),(n-1,0)]:
        for mask in product(bits,repeat=7):
            leaves = [(s%2,s%2+flag) for s,flag in enumerate(mask)]
            leaves[0]=(0,mask[0])  # binary selector
            H = [check_pair(n,i,j,a,b) for a,b in leaves]
            for flip in bits:
                c,d=(j,i) if flip else (i,j)
                for alt in product(*[bits if flag else (0,) for flag in mask]):
                    val = F(1)
                    for s,(a,b) in enumerate(leaves):
                        if alt[s]:
                            a,b=b,a
                        val *= element(add(angle(n,c),angle(n,a)),
                                       add(angle(n,d),angle(n,b)),H[s])
                    assert val == int(all(alt[s]==flip or not mask[s]
                                          for s in range(7)))
                    count += 1
    return count


def mixed():
    # Difference of the two mixed states is Y tensor Y / 2.
    # Each logical bit is one-hot on two sites. Physical eigenvectors
    # are represented by integer amplitudes and a common normalization.
    vectors = [(1,0),(0,1),(1,1),(1,-1)]
    YY = {(0,3):-1,(1,2):1,(2,1):1,(3,0):-1}
    H = check_pair(8,0,1,0,1)
    T = [add(angle(8,i),angle(8,a)) for i,a in product(bits,repeat=2)]
    def diff(u):
        return sum(u[i]*u[j]*w for (i,j),w in YY.items())/2
    seen = 0
    for a,b,c,d in product(vectors,repeat=4):
        x,y = (a[1]*b[0],a[0]*b[1]),(c[1]*d[0],c[0]*d[1])
        u = [F(i*j) for i,j in product(x,y)]
        assert diff(u) == 0
        tagged = [diff([u[i]*T[i][s] for i in range(4)]) for s in bits]
        if any(tagged):
            seen += 1
    assert sum(w*element(T[i],T[j],H) for (i,j),w in YY.items()) == -2
    assert seen > 0
    return seen


def read(b,majority):
    words = list(product(bits,repeat=b))
    def bar(x):
        return tuple(1-i for i in x)
    K = {}
    for x in words:
        if majority:
            # A=2. The output bit matches the input with probability 3/4.
            K[x] = sum(prod(F(3 if i==j else 1,4) for i,j in zip(x,y))
                       for y in words if 2*sum(y) < b)
        else:
            K[x] = sum(F(1,2**(j+1)) for j,i in enumerate(x) if not i)/(1-F(1,2**b))
    if majority:
        assert K[(0,)*b] < 1
    else:
        assert K[(0,)*b] == 1
    tests = 0
    # All matrix units span joint inputs by linear extension.
    for x,y in product(words,repeat=2):
        assert K[x]+K[bar(x)] == 1
        z = min(x,bar(x))
        entry = [F(0)]*3
        if y==z or y==bar(z):
            for flip,w in enumerate((K[z],1-K[z])):
                i = int(x!=z)^flip
                j = int(y!=z)^flip
                entry[i if i==j else 2] += w
        assert entry == [K[x]*(x==y),(1-K[x])*(x==y),F(y==bar(x))]
        if y==bar(x) and len(set(x))==2:
            assert entry[2]==1  # projecting onto the two constant words gives zero
        tests += 1
    return tests


if __name__=="__main__":
    for args in product(range(5),repeat=4):
        check_pair(8,*args)
    print("orientation choices",orientation(64))
    print("visible same-mask records after tag",mixed())
    print("complement matrix units",sum(read(b,k) for b in range(1,7)
                                        for k in bits if not k or b%2))
