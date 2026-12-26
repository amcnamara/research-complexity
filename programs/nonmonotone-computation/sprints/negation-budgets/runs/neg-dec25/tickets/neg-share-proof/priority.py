"""Evaluate the priority expansion and its exact intersection counts on small cubes.

The input list is prescribed. Only mutually consistent products contribute.
"""
from collections import Counter
from itertools import combinations
from math import comb

from replay import Circuit


def tests(n):
    for j in range(1, n+1):
        yield (j,), frozenset((j, a) for a in range(1, n+1) if a != j)
    for h in range(n, 2, -1):
        for j in range(1, h):
            for k in range(1, h):
                if j == k:
                    continue
                cube = {(j, a) for a in range(1, h) if a != j}
                cube.update([(h, j), (k, h)])
                cube.update((h, a) for a in range(1, k))
                yield (j, h, k), frozenset(cube)


def compatible(a, b):
    return all((j, i) not in b for i, j in a)


def degeneracy(cubes):
    adj = {i: set() for i in range(len(cubes))}
    for i, j in combinations(adj, 2):
        if compatible(cubes[i], cubes[j]):
            adj[i].add(j)
            adj[j].add(i)
    peak = 0
    while adj:
        i = min(adj, key=lambda j: len(adj[j]))
        peak = max(peak, len(adj[i]))
        for j in adj.pop(i):
            adj[j].remove(i)
    return peak


def verify(n):
    c = Circuit(n)
    names, cubes = zip(*tests(n))
    assert len(names) == len(set(names)) == len(set(cubes)) == n+2*comb(n, 3)
    for x, y in combinations(cubes, 2):
        if compatible(x, y):
            assert x.isdisjoint(y)
    # Eager priority and separate expansion of every first-match contribution.
    remaining = c.all
    flags = {}
    levels = Counter()
    terms = Counter()
    for i, (name, cube) in enumerate(zip(names, cubes)):
        hit = c.mask(cube)
        assert hit & remaining
        flags[name] = hit & remaining
        remaining &= ~hit
        stack = [(i, cube, 1)]
        while stack:
            end, fixed, depth = stack.pop()
            levels[depth] += 1
            terms[name, fixed] += (-1)**(depth-1)
            for j in range(end):
                if compatible(fixed, cubes[j]):
                    stack.append((j, fixed | cubes[j], depth + 1))
    assert remaining == 0
    price = degeneracy(cubes)
    assert max(levels) == n//2
    assert levels.total() <= len(names)*2**price
    # Compatible columns with distinct private edges at all odd thresholds.
    family = [cubes[names.index((h-1, h, 1))] for h in range(3, n+1, 2)]
    if n % 2 == 0:
        family.append(cubes[names.index((n,))])
    assert len(family) == n//2
    assert all(compatible(a, b) and not (a & b) for a, b in combinations(family, 2))
    # Verify by independently generating the gate truth tables.
    f = c.build(3)
    for name in names:
        terms_i = [(c.mask(w), a) for (tag, w), a in terms.items() if tag == name and a]
        assert c.value[f[name]] == flags[name]
        terms_i.append((flags[name], -1))
        assert sum(a*b*(x & y).bit_count() for x, a in terms_i for y, b in terms_i) == 0
    t = sum(a != 0 for a in terms.values())
    m = sum(abs(a) for a in terms.values())
    f = [1, 1, 1]
    for h in range(3, n+1):
        f.append(f[-1] + (h-2)*sum(f[:h-1]))
    distinct = len({w for (_, w) in terms})
    assert 2**(n+1)-n*n-2 <= t == m == distinct == levels.total()
    assert levels.total() == f[n]-1+sum(f[:n])
    print(f"n={n} length={len(names)} peak={max(levels)} degeneracy={price} "
          f"products={levels.total()} labeled support={t} mass={m}")


if __name__ == "__main__":
    for size in range(3, 7):
        verify(size)
