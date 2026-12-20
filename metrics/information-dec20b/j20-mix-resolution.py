"""Checks for j20-mix-resolution, using only the Python standard library."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, erf, log, prod, sqrt
from random import Random


def determinant(a):
    """Fraction-free elimination on symmetric positive definite integer inputs."""
    x = [row[:] for row in a]
    last = 1
    for k in range(len(a)-1):
        assert x[k][k] > 0
        for i in range(k+1, len(x)):
            for j in range(k+1, len(x)):
                u = x[i][j]*x[k][k]-x[i][k]*x[k][j]
                assert u % last == 0
                x[i][j] = u//last
        last = x[k][k]
    return x[-1][-1]


def check_exchange(d, columns):
    def det(indices):
        return determinant([[d*(i==j)+sum(columns[t][i]*columns[t][j] for t in indices)
                            for j in range(d)] for i in range(d)])
    indices = set(range(6*d))
    if d == 2:
        chosen = set(max(combinations(indices, 3*d), key=det))
    else:
        chosen = set(range(3*d))
        while True:
            best = max([chosen]+[(chosen-{i})|{j}
                                  for i in chosen for j in indices-chosen], key=det)
            if best == chosen:
                break
            chosen = best
    den = det(chosen)
    inside = {i:1-F(det(chosen-{i}),den) for i in chosen}
    assert sum(inside.values()) <= d
    assert min(inside.values()) <= F(1,3)
    for j in indices-chosen:
        outside = F(det(chosen|{j}),den)-1
        assert 0 <= outside <= F(1,2)
        for i,h in inside.items():
            ratio = F(det((chosen-{i})|{j}),den)
            assert (1-h)*(1+outside) <= ratio <= 1
    return (3*d)**2


def designs():
    rng = Random(1853)
    tests = 0
    for d in (2,3,4,6):
        dense = [tuple(rng.randrange(-8,9) for _ in range(d)) for _ in range(6*d)]
        skew = [(x[0]*2**80,)+x[1:] for x in dense]
        line = [(j,)*d for j in range(6*d)]
        sparse = [tuple((j==i)*(j+1) for i in range(d)) for j in range(6*d)]
        for cols in [dense, skew, line, sparse]:
            tests += check_exchange(d,cols)
    return tests


def jitter():
    tests = 0
    for d in (2,3,4):
        for a in product(range(-1,2),repeat=d):
            for v in product(range(-1,2), repeat=d):
                # Cross terms vanish even with nonzero slab offset.
                for b in (-1,1):
                    values = [sum((2*x+e)*y for x,e,y in zip(a,z,v))+2*b
                              for z in product((-1,1), repeat=d)]
                    target = 4*(sum(x*y for x,y in zip(a,v))+b)**2+sum(y*y for y in v)
                    assert sum(x*x for x in values)==len(values)*target
                    tests += 1
    return tests


def profile(m,r):
    # Exact histogram of (inner product, squared norm of right sums).
    step = Counter()
    for a,b in product(range(r+1), repeat=2):
        step[(2*a-r)*(2*b-r),(2*b-r)**2] += comb(r,a)*comb(r,b)
    hist = Counter({(0,0):1})
    for _ in range(m):
        next_hist = Counter()
        for (x,u),n in hist.items():
            for (y,v),k in step.items():
                next_hist[x+y,u+v] += n*k
        hist = next_hist
    assert sum(hist.values()) == 4**(m*r)
    w = sqrt(r*m)+.5
    p = sum(n for (x,u),n in hist.items() if abs(x)<=w)
    errors = []
    for delta in (.2,.05,.01):
        err = 0.
        for (x,u),n in hist.items():
            scale = delta*w*sqrt(2*(1+u/(m*r)))
            smooth = .5*(erf((w-x)/scale)+erf((w+x)/scale))
            err += n*abs(smooth-(abs(x)<=w))
        errors.append(err/p)
    assert errors[2]<errors[1]<errors[0]
    return m,r,len(hist),[round(e,7) for e in errors]


if __name__ == "__main__":
    print("swap inequalities", designs(), "jitter moments", jitter())
    for m,r in [(4,5),(5,6),(6,7),(8,8),(7,9)]:
        print(profile(m,r))
