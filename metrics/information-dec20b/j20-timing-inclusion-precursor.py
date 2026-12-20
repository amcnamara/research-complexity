"""Numerical checks of precursor contraction, tilt and local discounts."""
from collections import Counter
from itertools import combinations, product
from math import log, log2, fsum


def kl(x, y):
    return fsum(v*log(v/w) for v,w in ((x,y),(1-x,1-y)) if v)


def h(p):
    return -fsum(x*log2(x) for x in (p,1-p) if x)


def selector():
    count = 0
    for g in range(2, 25):
        z = 2.**-g
        k = 1/(24*log(1/z))
        for x in [i/256 for i in range(257)]+[z*r for r in (.01,.5,.999,1.,1.1,2)]:
            y = x+(1-x)*z/(1-z)
            assert kl(y,2*z) <= (1-k)*kl(x,z)+1.e-13
            assert (2*x-y)**2/(2*y) >= (x-z)**2/(4*(x+z))-1.e-14
            count += 1
    return count


def atoms(n, alpha):
    w = n//2
    # Fixed membership weight, first word the parity on initial sites.
    # The correlated reply includes a parity of the input word.
    for ind in combinations(range(n), w):
        s = tuple(int(i in ind) for i in range(n))
        J = sum(s[:2])%2
        for y in product(*[(0,) if t else (0,1) for t in s]):
            py = alpha**sum(y)*(1-alpha)**(n-w-sum(y))
            for x in product((0,1), repeat=n):
                px = py
                for r,a in zip(y,x):
                    p = .375 if r else .25
                    px *= p if a else 1-p
                m = (sum(x)%2, J*x[-1])
                yield s,J,y,x,m,px


def check(n, alpha):
    # Select whole parity, keeping a submass correlated with both roles.
    full = list(atoms(n, alpha))
    tilt = [(s,j,y,x,m,w) for s,j,y,x,m,w in full
            if (sum(s[i]*x[i] for i in range(n))+m[0]+j)%2 == 0]
    def entropy(records, key):
        c = Counter()
        for s,j,y,x,m,w in records:
            c[key(s,j,y,x,m)] += w
        total = sum(c.values())
        return fsum(-p/total*log2(p/total) for p in c.values() if p)

    def H(key):
        return entropy(full, key)

    # Conditional total correlation and (10) before the rate upper bound.
    a = sum(H(lambda s,j,y,x,m:(s[i],j,y[:i]+y[i+1:]))
            -H(lambda s,j,y,x,m:(j,y[:i]+y[i+1:])) for i in range(n))
    total = n*h((n//2)/n)-H(lambda s,j,y,x,m:s)
    price = H(lambda s,j,y,x,m:j)
    T = sum(H(lambda s,j,y,x,m:(s[i],j,y))
            -H(lambda s,j,y,x,m:(j,y)) for i in range(n))
    T -= H(lambda s,j,y,x,m:(s,j,y))-H(lambda s,j,y,x,m:(j,y))
    assert -1.e-12 <= T <= total+price-(1-alpha)*(n*h((n//2)/n)-a)+1.e-12

    for table, reply in product((full,tilt), (False,True)):
        def D(letter, i=None, side=None):
            c = Counter()
            cross = 0.
            for s,j,y,x,m,w in table:
                seq = x if letter == 'X' else y
                indices = range(n) if i is None else (i,)
                output = seq if i is None else seq[i]
                key = (s,j,m if reply else None)
                if i is not None:
                    if side is not None and s[i] != side:
                        continue
                    key += (y[:i]+y[i+1:], x[:i])
                for l in indices:
                    if letter == 'X':
                        prior = .25 if s[l] else .25+.125*alpha
                    else:
                        prior = 0. if s[l] else alpha
                    cross -= w*log2(prior if seq[l] else 1-prior)
                c[key,output] += w
            totals = Counter()
            for (key,v),w in c.items():
                totals[key] += w
            return (cross+fsum(w*log2(w/totals[key]) for (key,v),w in c.items()))/fsum(
                row[-1] for row in table)
        lhs = sum(D('X',i)-D('Y',i) for i in range(n))
        rhs = D('X')-D('Y')
        k = 1/(24*log(2/alpha))
        lower = sum(D('X',i,1)+k*D('X',i,0) for i in range(n))
        assert abs(lhs-rhs) < 2.e-11 and lower <= lhs+2.e-11
    return len(full)


if __name__ == '__main__':
    print('selector checks', selector())
    print('input atoms', sum(check(n,k) for n,k in product(range(2,6),(.5,.125,.01))))
    print('48 divergence telescopes, 12 conditional-correlation checks')
