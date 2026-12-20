"""Integer cube identities and exact base-two logit checks."""
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import comb, prod
from random import Random


def cubes():
    rng = Random(20261220)
    patterns = tuple(combinations_with_replacement(range(4),3))
    powers = [(i,j,k,l) for i,j,k,l in product(range(4),repeat=4) if i+j+k+l<=3]
    tested = 0
    for trial in range(20):
        coefs = {p:rng.randrange(-100,101)*10**rng.randrange(4) for p in powers}
        k = tuple(rng.randrange(12,22) for _ in range(4))

        def score(t):
            return sum(c*prod(x**a for x,a in zip(t,p)) for p,c in coefs.items())

        origin = score(k)
        action = 0
        diag = []
        for j in range(4):
            a,b = [score(tuple(x+sgn*(i==j) for i,x in enumerate(k))) - origin
                   for sgn in (1,-1)]
            action += (35-k[j])*abs(a)+k[j]*abs(b)
            diag.append(a+b)
        for pattern in patterns:
            def value(w):
                t = list(k)
                for j,v in zip(pattern,w):
                    t[j] += v
                assert min(t)>=0 and max(t)<=35
                return score(t)
            contrast = sum((-1)**(3-sum(w))*value(w)
                           for w in product((0,1),repeat=3))
            d = sum(diag[j] for j in pattern)
            assert 12*abs(d)<=3*action
            for h in (1,2,4):
                a = [(prod(w),value([h*v for v in w]))
                     for w in product((-1,1),repeat=3)]
                H = max([origin]+[f for s,f in a])
                assert sum(s*f for s,f in a)==8*h**3*contrast
                assert sum(f for s,f in a)==8*origin+4*h*h*d
                assert 2*h**3*abs(contrast) <= 2*(H-origin)-h*h*d
                tested += 1
    print(tested,'signed and unsigned cubic boxes including repeated directions')


def boundary():
    # True marginal explicitly summed for all scores on a short count interval.
    count = 0
    for a,b,c in product(range(-2,3), repeat=3):
        n = 8
        f = [a*k**3+b*k**2+c*k for k in range(n+1)]
        w = [comb(n,k)*F(2)**f[k] for k in range(n+1)]
        for rev in (False,True):
            if rev:
                f.reverse()
                w.reverse()
            for M in (1,4,10):
                tail = sum((n-k)*w[k]+(k+1)*w[k+1] for k in range(n)
                           if abs(f[k+1]-f[k])>M)/n
                for r in range(4):
                    assert sum(w[:r+1]) <= tail+F((1+2**M)*(r+1),n)*sum(w)
                    count += 1
    print(count,'boundary probabilities')


def adjacent(m):
    def score(t):
        return -10*m*sum(x*(x-1) for x in t)+prod(t)
    for t in product((0,1),repeat=3):
        action = 0
        for j in range(3):
            for d in (-1,1):
                w = list(t)
                w[j] += d
                action += (m//2-d*t[j])*abs(score(w)-score(t))
        assert (m//2-1)*3*(20*m-1) <= action <= 3*m*(20*m+1)


if __name__ == '__main__':
    cubes()
    boundary()
    for m in range(4,104,2):
        adjacent(m)
    print('400 adjacent count rows')
