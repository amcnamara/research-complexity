"""Fixed folds selected before the input and exact direct-product variances."""
from fractions import Fraction as F
from itertools import combinations, product
from math import prod

domain = tuple(range(10))
maps = [lambda x: x // 3, lambda x: x % 4, lambda x: (x*x+1) % 5]


def loss(A):
    return sum(len(A)-len(set(map(f, A))) for f in maps)


def forest():
    cases = subsets = 0
    for k in (2, 3, 5):
        C = max(F(loss(A), s) for s in range(1, k+1) for A in combinations(domain, s))
        for size in range(k+1, 11):
            for A in combinations(domain, size):
                edges = []
                for f in maps:
                    first = {}
                    for x in A:
                        if f(x) in first:
                            edges.append((first[f(x)], x))
                        else:
                            first[f(x)] = x
                assert len(edges) == loss(A)
                hits = groups = 0
                for T in combinations(A, k):
                    found = sum(x in T and y in T for x, y in edges)
                    assert found <= loss(T) <= C*k
                    hits += found
                    groups += 1
                assert hits*size*(size-1) == groups*k*(k-1)*loss(A)
                assert loss(A)*(k-1) <= C*size*(size-1)
                cases += 1
                subsets += groups
    return cases, subsets


def variance(x, u, q):
    # Three folded coordinates, privacy 1/2, two label bits and one sign.
    channels = []
    for w, sign in product(range(4), [1,-1]):
        z = tuple(sign*(-1)**((w & i).bit_count()) for i in range(3))
        prob = (1+sum(a*b for a, b in zip(x,z))/8)/8
        channels.append((prob, tuple(8*a for a in z)))
    assert sum(a for a, _ in channels) == 1
    mu = var = influence = F(0)
    for seq in product(channels, repeat=u):
        prob = prod(a for a, _ in seq)
        estimate = F(0)
        for column in zip(*(v for _, v in seq)):
            estimate += F(sum(column),u) - q + q*prod(1-y/(u*q) for y in column)
        mu += prob*estimate
        var += prob*estimate**2
    var -= mu**2
    assert mu == sum(a-q+q*(1-a/(u*q))**u for a in x)
    for seq in product(channels, repeat=u-1):
        prob = prod(a for a, _ in seq)
        coeff = [(1-prod(1-y/(u*q) for y in column))/u
                 for column in zip(*(v for _, v in seq))]
        local = 64*sum(c*c for c in coeff)-sum(c*a for c, a in zip(coeff,x))**2
        influence += u*prob*local
    G = F(u,4)
    tail = (1+F(64,1)/(u*q)**2)**(u-1)-1
    cap = 16/G*(sum(min(1,a/q)**2 for a in x)+3*tail)
    assert 0 <= var <= influence <= cap
    return 8**u


print("sets, subsamples:", forest())
profiles = [[F(1),F(0),F(0)], [F(1,3)]*3, [F(1,1000),F(999,1000),F(0)]]
print("direct-estimator records:", sum(variance(p,u,q) for p,u,q in
      product(profiles,(2,3,4),(F(1),F(3),F(13)))))
