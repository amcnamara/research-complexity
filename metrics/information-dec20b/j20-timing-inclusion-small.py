"""Finite tests of the prior gap, interpolation and menu sizes."""
from fractions import Fraction as Q
from itertools import product
from math import log2, fsum, comb


def binary(v):
    return -fsum(x*log2(x) for x in (v, 1-v) if x)


def d(x, y):
    return fsum(float(a)*log2(a/b) for a, b in ((x, y), (1-x, 1-y)) if a)


def coefficient(n):
    count = 0
    for a, b, q, r in product(range(n+1), range(n+1), range(n+1), range(1,n)):
        p0, p1, post, rho = (Q(i,n) for i in (a,b,q,r))
        x = p0+post*(p1-p0)
        y = p0+rho*(p1-p0)
        assert x-y == (post-rho)*(p1-p0)
        assert d(x,y)+1e-12 >= 2*rho*(1-rho)*(p0-p1)**2*d(post,rho)
        count += 1
    return count


def interpolation(n):
    count = 0
    h = Q(1)
    for i in range(n):
        for j in range(i+1,n+1):
            base, common = Q(i,n), Q(j,n)
            gap = common-base
            lam = gap/(2*h)
            min_r = base+lam*(gap-lam*(h-base))/(1-lam)
            assert min_r >= base+gap**2/(4*h)
            z = base+(min_r-base)/lam
            assert (1-lam)*z+lam*h == common
            count += 1
    return count


def grid(alphabet, n):
    from itertools import combinations
    # Round the first d-1 coordinates down and give the balance to the last.
    k = 3*n
    corners = set()
    for cuts in combinations(range(1,k+alphabet), alphabet-1):
        points = (0,)+cuts+(k+alphabet,)
        v = [Q(b-a-1,k) for a,b in zip(points,points[1:])]
        q = [int(x*n) for x in v[:-1]]
        q.append(n-sum(q))
        assert min(q)>=0 and sum(q)==n
        assert sum(abs(x-Q(y,n)) for x,y in zip(v,q))/2 <= Q(alphabet-1,n)
        corners.add(tuple(q))
    assert len(corners)==comb(n+alphabet-1,alphabet-1)
    return len(corners)**2


def margin():
    # Parameter stress only. No assertion that these are achieved by a channel.
    for base, common, rho, diff, alphabet in ((.1,.2,.5,.5,2),
                                              (.0001,.0002,.99,.001,6),
                                              (.5,.50001,.45,10.,30)):
        h = binary(rho)
        delta = (common-base)**2/(4*h)
        jitter = .25
        modulus = lambda v: binary(v)+v*log2(alphabet)
        while h*modulus(jitter) >= diff*delta/2:
            jitter /= 2
        gap = min(delta/2, 2*rho*(1-rho)*base*jitter**2)
        ix = 2
        while 2*modulus(2.**-ix) >= min(gap/4,gap*diff/(8*h)):
            ix += 1
        n = alphabet*2**ix
        print("Illustrative log2 menu", log2(comb(n+alphabet-1,alphabet-1)**2))


if __name__ == '__main__':
    print(coefficient(9), "side coefficients")
    print(interpolation(60), "exact interpolation thresholds")
    print([grid(j,7) for j in range(2,6)], "paired net sizes")
    margin()
