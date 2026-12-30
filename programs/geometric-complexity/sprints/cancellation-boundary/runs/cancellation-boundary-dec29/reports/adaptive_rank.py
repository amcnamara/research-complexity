"""Finite real-linear checks for the adaptive restriction. No dependencies."""
from fractions import Fraction as F
from itertools import combinations_with_replacement as pairs, product
from random import Random


def basis(rows):
    pivots = {}
    for row in rows:
        v = list(map(F, row))
        for j, x in enumerate(v):
            if not x:
                continue
            if j not in pivots:
                pivots[j] = [y / x for y in v]
                break
            v[:] = [a - x*b for a, b in zip(v, pivots[j])]
    return pivots


def edges(n):
    return sorted(pairs(range(n), 2), key=lambda ij: sum(3**i for i in ij))


def graph(n, E):
    nb = [set() for _ in range(n)]
    for i, j in E:
        nb[i].add(j)
        nb[j].add(i)
    remain = set(range(n))
    sizes, vertices = [], []
    while remain:
        v = max(sorted(remain), key=lambda i: len(nb[i] & remain))
        out = nb[v] & remain
        if not out:
            break
        sizes.append(len(out))
        vertices.append(v)
        remain -= out
    assert sizes == sorted(sizes, reverse=True)
    assert sum(d*d for d in sizes) >= len(E)
    m = n//2
    assert 3*sum(d*d for d in sizes[:m]) >= len(E)
    k = max(range(1, min(m, len(vertices))+1),
            key=lambda j: F(sum(sizes[:j]), j.bit_length()))
    S = vertices[:k]
    ell = k.bit_length()
    cover = len(set().union(*(nb[v] for v in S)))
    assert 9*cover**2 >= ell**2*len(E)
    return S, ell, cover


def evaluate(E, z, a):
    y = [0]*len(a)
    for (i, j), t in zip(E, z):
        y[i] += t*a[j]
        if i != j:
            y[j] += t*a[i]
    return y


def freeze(n, rows):
    E = edges(n)
    V = basis(rows)
    if not V:
        return 0
    assert n >= 2
    S, ell, cover = graph(n, [E[j] for j in V])
    deleted = sorted(set(range(n))-set(S))[:ell]
    kept = sorted(set(range(n))-set(deleted))
    projected = [E.index((kept[i], kept[j])) for i, j in edges(len(kept))]
    best = 0
    for w in product(range(2), repeat=len(S)):
        a = [0]*n
        for i, t in zip(S, w):
            a[i] = t
        for j, i in enumerate(deleted):
            a[i] = -2**j
        U = basis([evaluate(E, z, a)+z for z in V.values()])
        d = sum(i < n for i in U)
        if d > best:
            best = d
            next_rows = [[v[n+j] for j in projected]
                         for i, v in U.items() if i >= n]
            chosen = a
    assert 4*best >= cover and 144*best**2 >= len(V)*ell**2
    assert len(next_rows) == len(V)-best
    seen = set()
    for x in product(range(2), repeat=n):
        if sum(t*b for t, b in zip(chosen, x)) == 0:
            seen.add(tuple(x[i] for i in kept))
            assert not any(evaluate(E, [x[i]*x[j] for i, j in E], chosen))
    assert len(seen) == 2**len(kept)
    if len(kept) == 1 and next_rows:
        # Stop when the tested space already pays for the last bit.
        loss = 1
    else:
        loss = freeze(len(kept), next_rows)
    assert (loss+ell)**2 <= 576*len(V)
    return ell+loss


def check():
    n = 4
    D = len(edges(n))
    for mask in range(1, 2**D):
        freeze(n, [[int(i == j) for j in range(D)]
                   for i in range(D) if mask >> i & 1])
    rnd = Random(291230)
    count = 0
    for n in range(3, 9):
        D = len(edges(n))
        for h in (1, n, D//2, D-1, D):
            for _ in range(2):
                rows = [[rnd.randrange(-3, 4) for _ in range(D)] for _ in range(h)]
                assert freeze(n, rows) <= n
                count += 1
    # A full generic minor need not remain nonzero on the Boolean cube.
    def rank(t):
        return len(basis([[t, 0], [0, 1-t]]))
    assert (rank(0), rank(1), rank(2)) == (1, 1, 2)
    print("1023 coordinate spaces,", count, "dense samples, minor and face checks passed")


if __name__ == "__main__":
    check()
