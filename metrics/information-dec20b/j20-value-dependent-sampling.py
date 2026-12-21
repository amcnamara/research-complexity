"""Exact finite checks for conditional parities and projected signs."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import prod
from random import Random


def parity(w):
    return sum(x&1 for x in w) % 2


def marginal_check():
    words = list(product(range(4), repeat=4))
    tests = 0
    for bits in product(range(2), repeat=4):
        clean = [w for w in words if parity(w[1:]) == bits[w[0]]]
        assert len(clean) == 128
        for indices in combinations(range(4),2):
            c = Counter(tuple(w[j] for j in indices) for w in clean)
            assert len(c) == 16 and set(c.values()) == {8}
            tests += 1
    print(tests, "uniform projections")


def likelihood_check():
    eta = F(1,3)
    bias = (1-eta)**3
    suffix = list(product(range(4), repeat=3))
    q = [[eta/4+(1-eta)*(x==y) for y in range(4)] for x in range(4)]
    counts = 0
    for y in suffix:
        mass = [sum(prod(q[a][b] for a,b in zip(w,y)) for w in suffix
                    if parity(w)==i)/32 for i in range(2)]
        assert mass[parity(y)] == (1+bias)/64
        assert mass[1-parity(y)] == (1-bias)/64
        counts += 2
    print(counts, "suffix likelihoods")
    checks = 0
    for z, w in product(range(4),repeat=2):
        for a, b in product(range(2),repeat=2):
            post = {c:(1+(-1)**(a+c[z])*bias)*(1+(-1)**(b+c[w])*bias)
                    for c in product(range(2),repeat=4)}
            best = max(sum(v for c,v in post.items() if c[x]==h)
                       for x,h in product(range(4),range(2)))/sum(post.values())
            if z != w:
                assert best == (1+bias)/2
            elif a == b:
                assert best > (1+bias)/2
            else:
                assert best == F(1,2)
            checks += 1
    print(checks, "posteriors including repeats")


def transform(x):
    a = list(x)
    step = 1
    while step < len(a):
        for i in range(0,len(a),2*step):
            for j in range(i,i+step):
                a[j],a[j+step] = a[j]+a[j+step], a[j]-a[j+step]
        step *= 2
    return a


def projected_check():
    n = 8
    size = 4**n
    rng = Random(98764)
    signs = [rng.choice([-1,1]) for _ in range(size)]
    freq = transform(signs)
    low = [u if sum(bool((i>>(2*j))&3) for j in range(n))<=1 else 0
           for i,u in enumerate(freq)]
    removed = transform(low)
    residual = [size*s-a for s,a in zip(signs,removed)]
    assert sum(residual) == 0
    for j in range(n):
        marginal = Counter()
        for i,z in enumerate(residual):
            marginal[(i>>(2*j))&3] += z
        assert not any(marginal.values())
    assert max(map(abs,removed))*10 < size
    print(n, "projected one-site marginals")


if __name__ == "__main__":
    marginal_check()
    likelihood_check()
    projected_check()
