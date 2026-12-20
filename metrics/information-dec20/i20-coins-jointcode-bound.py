"""Half refresh, entropy and Gibbs tests for the universal bound."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import log2, prod


def refresh(n, prior, crossover, x):
    ys = list(product(range(2), repeat=n))

    def mass(b, y):
        return prod(1-crossover if c == b else crossover for c in y)

    weights = {y: mass(x, y) for y in ys}
    p = {y: prior*mass(1, y)/(prior*mass(1, y)+(1-prior)*mass(0, y)) for y in ys}
    avg = sum(weights[y]*p[y] for y in ys)
    variance = sum(weights[y]*(p[y]-avg)**2 for y in ys)
    error = F(0)
    for mask in ys:
        w, u = defaultdict(F), defaultdict(F)
        for y in ys:
            key = tuple(b for b, keep in zip(y, mask) if keep)
            w[key] += weights[y]
            u[key] += weights[y]*p[y]
        error += sum(weights[y]*p[y]**2 for y in ys) - sum(u[k]**2/w[k] for k in w)
    assert variance <= 2*error/len(ys)
    if n == 1:
        assert variance == 2*error/len(ys)


def entropy(q, keys):
    law = defaultdict(float)
    for xyz, p in q.items():
        law[tuple(xyz[j] for j in keys)] += p
    return -sum(p*log2(p) for p in law.values() if p)


def gibbs(k, t, lam, d):
    # Binary matrices with all entries positive. d=0 gives a sparse trial D.
    r, a = 1/(1-t), 1/(1+lam)
    xy = ((2, 1), (1, 3))
    xz = ((1, 3), (2, 1))
    xx = list(product(range(2), repeat=k))

    def tensor(arr, x, y):
        return prod(arr[i][j] for i, j in zip(x, y))

    D = {(y, z): d + (y == z) for y in xx for z in xx}
    norm = sum(sum(D[y, z] for z in xx)**r for y in xx)**(1/r)
    D = {k: v/norm for k, v in D.items()}
    w = {(x, y, z): tensor(xy, x, y)*tensor(xz, x, z)*D[y, z]
         for x, y, z in product(xx, repeat=3)}
    rows = {(x, z): sum(w[x, y, z] for y in xx) for x, z in product(xx, repeat=2)}
    u = {x: sum(rows[x, z]**a for z in xx)**(1/a) for x in xx}
    value = sum(v**r for v in u.values())**(1/r)
    q = {(x, y, z): (u[x]/value)**r * (rows[x, z]/u[x])**a * v/rows[x, z]
         for (x, y, z), v in w.items()}
    assert abs(sum(q.values())-1) < 1e-11
    # Check variational equality at fixed D and upper bound after optimizing D.
    h = lambda *idx: entropy(q, idx)
    score = sum(v*log2(tensor(xy, x, y)*tensor(xz, x, z)) for (x, y, z), v in q.items() if v)
    adjusted = score + sum(v*log2(D[y, z]) for (x, y, z), v in q.items() if v)
    adjusted += (1-t)*h(0)+(1+lam)*(h(0, 2)-h(0))+h(0, 1, 2)-h(0, 2)
    assert abs(adjusted-log2(value)) < 1e-11
    raw = score + h(0, 1, 2)-h(1, 2) + lam*(h(0, 2)-h(0)) + t*(h(1)-h(0))
    assert adjusted <= raw + 1e-11


if __name__ == "__main__":
    count = 0
    for case in product(range(1, 6), (F(1, 2), F(1, 7)), (F(1, 4), F(1, 9)), (0, 1)):
        refresh(*case)
        count += 1
    print("exact posterior refresh", count)
    count = 0
    for case in product(range(1, 4), (.125, .4), (.2, .375), (0, .25, 1)):
        gibbs(*case)
        count += 1
    print("Gibbs controls, floating point", count)
