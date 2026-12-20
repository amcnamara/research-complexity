"""Exact path laws for the ordered pair generator.

Compress each whole group to its sum. The signs given the sum are uniform.
Rounding uses integer mesh h and integer edge numerators with denominator 2^r h.
"""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, prod


def orders(n, seen=0, active=()):
    if n == 0:
        if not active:
            yield ()
        return
    if n > len(active):
        for tail in orders(n-1, seen+1, active+(seen,)):
            yield (seen,)+tail
    for i in active:
        for tail in orders(n-1, seen, tuple(x for x in active if x != i)):
            yield (i,)+tail


def grid(x, h):
    a, b = divmod(x, h)
    return [(a, h-b), (a+1, b)] if b else [(a, h)]


def direct(m, r, h, limit, w):
    law, target = Counter(), Counter()
    for x in product(range(-r, r+1, 2), repeat=2*m):
        c = prod(comb(r, (r+i)//2) for i in x)
        score = sum(a*b for a, b in zip(x[::2], x[1::2]))
        if abs(score) <= w:
            target[x] = c
        for path in product(*(grid(i, h) for i in x)):
            z, weights = zip(*path)
            if sum(a*a for a in z) > limit:
                continue
            t = sum(a*b for a, b in zip(z[::2], z[1::2]))
            if abs(t)*h*h <= w:
                law[x] += c*prod(weights)
    return law, target


def deploy(order, r, h, limit, w):
    initial = ((), 0, 0)
    reachable = {initial}
    graph = []
    lost = 0
    for pair in order:
        layer = {}
        after = set()
        for state in reachable:
            saved, spent, total = state
            row = []
            for x in range(-r, r+1, 2):
                for z, wt in grid(x, h):
                    if spent + z*z > limit:
                        lost += 1
                        continue
                    a = dict(saved)
                    new = total
                    if pair in a:
                        new += a.pop(pair)*z
                    else:
                        a[pair] = z
                    nxt = (tuple(sorted(a.items())), spent+z*z, new)
                    assert 2*abs(new) + sum(i*i for i in a.values()) <= spent+z*z
                    row.append((x, nxt, wt * comb(r, (r+x)//2)))
                    after.add(nxt)
            layer[state] = row
        graph.append(layer)
        reachable = after
    potential = {t: int(abs(t[2])*h*h <= w) for t in reachable}
    kernels, zeros = [], 0
    for layer in reversed(graph):
        kernel, earlier = {}, {}
        for state, row in layer.items():
            mass = sum(c * potential[t] for x, t, c in row)
            earlier[state] = mass
            if mass == 0:
                zeros += 1
                continue
            table = [(x, t, F(c*potential[t], mass)) for x, t, c in row if potential[t]]
            assert sum(q for _, _, q in table) == 1
            kernel[state] = table
        kernels.append(kernel)
        potential = earlier
    assert potential[initial] > 0
    # Emit under normalized transitions, keeping prefixes for the audit only.
    current = Counter({((), initial): F(1)})
    for kernel in reversed(kernels):
        after = Counter()
        for (u, state), prob in current.items():
            for x, t, q in kernel[state]:
                after[u+(x,), t] += prob*q
        current = after
        assert sum(current.values()) == 1
    canonical = Counter()
    perm = sorted(range(len(order)), key=order.__getitem__)
    for (u, state), mass in current.items():
        assert not state[0] and abs(state[2])*h*h <= w
        canonical[tuple(u[i] for i in perm)] += mass * potential[initial]
    return canonical, sum(map(len, kernels)), zeros, lost


def check():
    counts = Counter()
    for m, r, h, limit, w in [(3, 2, 1, 24, 1), (3, 2, 3, 4, 4),
                               (3, 3, 2, 8, 3), (2, 5, 3, 6, 5)]:
        law, target = direct(m, r, h, limit, w)
        a, b = sum(law.values()), sum(target.values())
        assert min(a, b) > 0
        tv = sum(abs(F(law[x], a)-F(target[x], b)) for x in law.keys() | target.keys())/2
        if h == 1:
            assert tv == 0
        else:
            assert 0 < tv < 1
        for order in orders(2*m):
            result, rows, zero, lost = deploy(order, r, h, limit, w)
            assert result == law
            counts.update(cases=1, normalized=rows, null=zero, clipped=lost,
                          cells=(r+1)**(2*m))
        print((m, r, h, limit, w), "TV", tv)
    print(dict(counts))


if __name__ == "__main__":
    check()
