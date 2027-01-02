"""Exact probes of conditioning.md. Uses only preassigned layers and parity classes."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def g(j):
    return (j-1)*(j-2)//2


def classes(b):
    # Enumerate the tiny version of the hidden laws and verify pair data.
    m = 3*b
    words = list(product(range(2), repeat=m))
    labels = list(product(range(m), range(2)))
    codes = list(product(range(2), repeat=b))
    vertices = {z: [] for z in codes}
    for x in words:
        code = tuple(sum(x[3*i:3*i+3]) % 2 for i in range(b))
        vertices[code].append(x)
    reference = None
    for group in vertices.values():
        assert len(group) == 4**b
        table = tuple(sum(x[i] == v and x[j] == w for x in group)
                      for (i, v), (j, w) in combinations(labels, 2))
        if reference is None:
            reference = table
        assert reference == table
    # Use the diagonal profile of the proof, scaled by the class size.
    for a, j in product(codes, repeat=2):
        x = vertices[a][0]
        assert vertices[j].count(x) == int(a == j)
    return len(codes)**2


def layer(t):
    m = t**10
    eta = F(1, t**4)
    layer_weights = {0: -eta, 1: F(1, 2), 2: F(1, 2)}
    for j in [t**8*i*i for i in range(1, t+1)]:
        layer_weights[j] = eta/(4*t*j*j)
    z = sum(layer_weights.values())

    def read(f):
        return sum(f(i)*w for i, w in layer_weights.items())/z

    neg = -read(g)
    p = read(lambda j: j)/m
    hit = read(lambda j: j*g(j))/m
    miss = (neg+hit)/(1-p)
    assert hit > 0 and 0 < p < 1
    assert (1-p)*miss**2 >= (1+F(1, m))*neg**2
    assert (1-p)*miss >= (1+F(2, m*(m-3)))*neg
    mu = read(lambda j: j)
    pair = read(lambda j: comb(j, 2))
    for a in (0, 1, 2, m//2, m-2, m-1, m):
        full = 1-F(a, m)*mu + F(comb(a, 2), comb(m, 2))*pair
        loss = (1-F(1, m*m))*(1-F(a, m)) + full/(m*m)
        if a == m:
            assert loss == -neg/(m*m)
        else:
            assert loss > F(1, 2*m)
    # Multiplicative example. Divide Delta/M > 4*C by 2^(-5m).
    gamma = neg/(m*m)
    assert 3*m > (64*gamma.denominator**2).bit_length()
    # Additive example. The observable margin dominates the grid gap.
    assert -eta/3*(1-F(1, t**30))+F((m+1)**2, t**30) < -eta/4
    return 7


def bounds():
    count = 0
    for p0 in range(16):
        p = F(p0, 16)
        for d in (F(1, 8), F(1, 2**80), F(1, 2**256)):
            for u in (0, 1, 2, 3):
                a = (d+p*u)/(1-p)
                for ratio in (0, F(1, 2), 1, 2, 5):
                    # A further equal-weight split keeps the miss mean.
                    children = (-a-ratio*a, -a+ratio*a)
                    cost = (1-p)*sum(min(v, 0)**2 for v in children)/2
                    assert cost >= (1+p)*d*d
                    count += 1
    return count


if __name__ == '__main__':
    print("Parity class pairs", sum(classes(b) for b in [1, 2, 3]))
    print("Diluted overlaps", sum(layer(t) for t in [6, 9, 12, 15, 21]))
    print("Conditional gain tests", bounds())
