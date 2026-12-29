"""Expand the common formula, then check quotient and original counts."""
from functools import cache
from math import comb


def powers(limit, start=1):
    while start <= limit:
        yield start
        start *= 2


@cache
def digit(z):
    if not z:
        return 0
    return 4*digit((z+1)//4)+z % 2


@cache
def count(m, x, v):
    if m == 1:
        return 0
    term = v%2 == 1 and (x+digit(v)+1)%m == 0
    return term+count(m//2, x//2, v//2)


def testbit(m, b, w):
    return (1+b//m+w//m+count(m,b,w)) % 2


def value(m, b, f, w):
    u = testbit(m,b,w)
    i,j,a = b//m%2, f//m%2, w//m%2
    x,y,t = b//(2*m), f//(2*m), w//(2*m)%2
    return (1+x+t+a*(x+y)+(1+u)*(j+a+(i+j)*a+x+y+t)) % 2


def product(s, t):
    # Each column is the product of the indicators for its one digits.
    u = set()
    for i,j,l in s:
        for x,y,z in t:
            u ^= {(i|x,j|y,l|z)}
    return u


ONE = {(0,0,0)}


def scale_term(m, p):
    # Extract [X^(m-p)] of (1+X)^b (1+X)^(p*J(floor(w/p))).
    # The possible exponents of the second factor are distinct subset sums.
    parts = {0: ONE}
    r = 1
    while p*r <= m-p:
        shifted = {(0,0,p*j) for j in range(r+1) if comb((r-1)//3,r-j)%2}
        for i,terms in list(parts.items()):
            if p*r+i <= m-p:
                assert p*r+i not in parts
                parts[p*r+i] = product(terms,shifted)
        r *= 4
    out = set()
    for i,terms in parts.items():
        out ^= product({(m-p-i,0,0)},terms)
    return product(out, {(0,0,p)})


@cache
def support(m):
    i,j,a = {(m,0,0)}, {(0,m,0)}, {(0,0,m)}
    x,y,t = {(2*m,0,0)}, {(0,2*m,0)}, {(0,0,2*m)}
    u = ONE ^ i ^ a
    for p in powers(m//2):
        term = scale_term(m,p)
        assert max(map(sum, term)) <= m
        u ^= term
    assert max(map(sum,u)) <= m
    s = ONE ^ x ^ t ^ product(a,x ^ y) ^ product(ONE ^ u, j ^ a ^ product(i ^ j,a) ^ x ^ y ^ t)
    assert max(map(sum,s)) == 3*m
    return s


def expansion(q,h):
    assert 2 <= h < q and q & (q-1) == h & (h-1) == 0
    s = {(i*h,j*h,l*h) for i,j,l in support(q//h)}
    assert max(map(sum,s)) == 3*q and all(l%h == 0 for i,j,l in s)
    return s


@cache
def C(x,i):
    return comb(x,i)%2


def direct(s,b,f,w):
    return sum(C(b,i)*C(f,j)*C(w,l) for i,j,l in s)%2


def profiles(q):
    for z in range(-3*q,3*q):
        for B in range(max(0,z),3*q):
            stop = min(3*q,3*max(z,-1-z)+2) - B
            for F in range(max(0,-1-z),stop):
                assert min(F+z+1, B-z)>=0 and 3*abs(2*z+1)>=2*(B+F)+1
                yield B,F,4*q+z,int(z>=0)


def hits_check():
    tests = 0
    for m in powers(512,2):
        for c in range(m):
            for x in range(m):
                if x+2*c < m:
                    assert count(m,x,3*m+c)==0
                    tests += 1
                if c <= x and x+m <= 3*c+2:
                    assert count(m,x,4*m+c)==0
                    tests += 1
                if x <= min(m-2,3*c+2-2*m):
                    w = 4*m+c
                    assert count(m,x,w) == 1
                    chosen = 1 << ((m-1-x).bit_length()-1)
                    assert w&chosen and (x//chosen+digit(w//chosen)+1)%(m//chosen)==0
                    tests += 1
        count.cache_clear()
    print(tests,"boundary tests")


def quotient_check():
    tests = 0
    for m in powers(64,2):
        for x in range(3*m-1):
            for y in range(min(2*x+2,3*m-1-x)):
                for r in range((x+y)//3,x+1):
                    assert value(m,x,y,4*m+r)==1
                    assert value(m,y,x,4*m-1-r)==0
                    tests += 2
    print(tests,"rounded rows")


def raw_check():
    tests = supplied = expanded = endpoints = 0
    for q in powers(64,4):
        polys = {h: expansion(q,h) for h in powers(q//2,2)}
        print("q",q,"terms by h",{h:len(s) for h,s in polys.items()})
        for B,F,W,t in profiles(q):
            for h,s in polys.items():
                if B+F >= 3*q-h:
                    continue
                tests += 1
                supplied += F>=1
                endpoints += B+F+1==3*q-h
                assert value(q//h,B//h,F//h,W//h)==t
                if q<=16:
                    assert direct(s,B,F,W)==t
                    expanded += 1
    print(tests,"raw tests,",supplied,"allow a right negative,",endpoints,"at the last cheap cap")
    print(expanded,"fully expanded evaluations")


if __name__ == "__main__":
    assert __debug__
    hits_check()
    quotient_check()
    raw_check()
