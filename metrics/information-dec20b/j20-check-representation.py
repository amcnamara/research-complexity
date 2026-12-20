"""Exact controls for closure, shifted level mass and rare deletion."""
from fractions import Fraction as F
from itertools import product
from math import comb, prod

cube = tuple(product((0,1),repeat=3))


def check_quadratic(a):
    # Only one multilinear constraint for a positive three-bit weight.
    return prod(x for w,x in zip(cube,a) if sum(w)%2)==prod(
        x for w,x in zip(cube,a) if not sum(w)%2)


def norm(a):
    return tuple(F(x,sum(a)) for x in a)


def tv(a,b):
    return 1-sum(map(min,a,b))


def certificate():
    r = F(3,10)
    b = 4*r+r**4-1
    p = norm([int(sum(w)==2)+int(sum(w)==0)*mass
              for mass in (1,b) for w in cube])
    rows = [[t**((sum(w)-2)**2) for w in cube] for t in (r,F(0))]
    assert all(check_quadratic(a) for a in rows)
    q = norm(rows[0]+rows[1])
    eps = F(12000,72081)
    assert tv(p,q)==eps and sum(q[:8])-sum(p[:8])==F(2081,72081)
    bound = (1+b-(1+b**4)/256)/(7+b)
    assert bound>eps
    print("free total, fixed lower, difference",eps,bound,bound-eps)


def closure():
    for s in [3,17,100,10**40]:
        # Weight s^((|x|-1)(|x|-3)) on the whole cube.
        a = [F(s)**((sum(w)-1)*(sum(w)-3)) for w in cube]
        assert check_quadratic(a)
        assert sum(norm(a)[1:]) < F(6,s**3)
        assert tv(norm(a[1:]),norm([sum(w)%2 for w in cube[1:]])) < F(1,s)
    assert not check_quadratic([sum(w)%2 for w in cube])


def deletion():
    laws = [tuple(F(t,5) for t in row) for row in product(range(6),repeat=4)
            if sum(row)==5]
    count = 0
    for p,q in product(laws,repeat=2):
        for keep in ((0,1),(2,3),(0,1,2)):
            eta = 1-sum(p[i] for i in keep)
            if tv(p,q)+eta>=1:
                continue
            z = norm([v if i in keep else 0 for i,v in enumerate(q)])
            assert tv(p,z)<=tv(p,q)+eta
            count += 1
    print("eligible deletion tests",count)


def counts():
    for n in range(2,129):
        hist = [comb(n,k)*3**(n-k) for k in range(n+1)]
        assert sum(hist)==4**n
        p = F(hist[n//4],4**n)
        assert tv([p,1-p],[1-p,p])==abs(1-2*p)
        assert tv([1-p,p],[1,0])==p
        assert sum(F(c,4**n)*(4*k-n)**2 for k,c in enumerate(hist))==3*n
    print("count histograms",127)


if __name__=="__main__":
    certificate()
    closure()
    deletion()
    counts()
