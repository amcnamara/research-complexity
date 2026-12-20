"""Exact checks on half erasure projection, hidden interactions and shifts."""
from fractions import Fraction as F
from itertools import product, combinations
from math import comb, prod


def check_extension(n=4):
    # 0 blank, sign otherwise. Signed input-dependent perturbation.
    rho = F(3,5)
    signs = [-1,1]
    cells = tests = 0
    for x in product(signs, repeat=n):
        p, g, base = {}, {}, {}
        def row(i,z):
            return F(1,2) if z==0 else (1+rho*x[i]*z)/4
        words = list(product(signs, repeat=n))
        for w in words:
            p[w] = prod((1+rho*x[i]*w[i])/2 for i in range(n))
            g[w] = F(1 if sum((i+1)*s*t for i,(s,t) in enumerate(zip(x,w)))>1 else -1,2)
        f = {}
        for y in product([0,-1,1], repeat=n):
            base[y] = prod(row(i,z) for i,z in enumerate(y))
            mean = sum(g[w]*p[w] for w in words if all(not z or w[i]==z for i,z in enumerate(y)))
            f[y] = (-1)**y.count(0)*mean/base[y]/2**n
            assert abs(f[y]) <= F(1,2)
            cells += 1
        for i in range(n):
            for y in f:
                if y[i]:
                    continue
                assert sum(row(i,z)*f[y[:i]+(z,)+y[i+1:]] for z in [0,-1,1])==0
                tests += 1
        energy = F()
        for d in range(n+1):
            for s in combinations(range(n),d):
                a = sum(g[w]*p[w]*prod((w[i]-rho*x[i])*F(5,4) for i in s)
                        for w in words)
                energy += a*a/2**d
        assert energy==sum(f[y]**2*base[y] for y in f)
    return cells,tests


def residual():
    count = 0
    for r in [F(1,3),F(3,5),F(7,8)]:
        for a,b in product(range(-3,4),repeat=2):
            c = -(1-r*r)*(a+b)/r
            def v(x,w):
                return 2*(a if x==1 else b)*(w-r*x)+x*c if w else -x*c
            def p(x,w):
                return (1+r*x*w)/8 if w else F(1,4)
            for x in [-1,1]:
                assert sum(p(x,w)*v(x,w) for w in [0,-1,1]) == 0
                for w in [-1,1]:
                    assert (v(x,0)+v(x,w))/2 == (a if x==1 else b)*(w-r*x)
            for w in [0,-1,1]:
                assert sum(p(x,w)*v(x,w) for x in [-1,1]) == 0
                for z in [0,-1,1]:
                    if w == z:
                        continue
                    # Use raw label agreement minus the cost of revealing.
                    score = lambda x,u: x*u-r*abs(u)/2
                    diff = sum(p(x,w)*(score(x,w)-score(x,z)) for x in [-1,1])
                    assert diff >= r/2*sum(p(x,w) for x in [-1,1])
                    count += 1
    return count


def recurrence():
    total = 0
    for n in range(1,21):
        for j in range(n+1):
            # Standardized two-valued variable: 1/2 or -2.
            coeff = [sum(F(1,2)**l * (-2)**(d-l)*comb(j,l)*comb(n-j,d-l)
                         for l in range(d+1)) for d in range(n+1)]
            for d in range(n):
                assert coeff[1]*coeff[d] == ((d+1)*coeff[d+1]-F(3,2)*d*coeff[d]
                    + ((n-d+1)*coeff[d-1] if d else 0))
                total += 1
    return total


if __name__ == "__main__":
    print("cells and projection tests",check_extension())
    print("residual and edit tests",residual())
    print("recurrences",recurrence())
