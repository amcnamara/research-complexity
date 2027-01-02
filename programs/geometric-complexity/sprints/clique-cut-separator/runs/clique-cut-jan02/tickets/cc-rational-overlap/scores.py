"""Exact score readouts on permuted coefficients with overlapping components."""
from itertools import combinations
from math import comb, factorial
from random import Random
from rigid import gram, tree
from signed import coeff
from short import face


def invert_order(pi):
    return {old: new for new, old in enumerate(pi)}


def thresholds(M):
    return sorted({abs(v) for row in M for v in row if v})


def signed_readout(M):
    found = set()
    h = len(M)
    for a in thresholds(M):
        K = [[1 if i == j or v >= a else -1 if v <= -a else 0
              for j, v in enumerate(row)] for i, row in enumerate(M)]
        # The chosen samples have all six signs consistent. Use this optional
        # condition to shorten the finite replay. Both global signs are tried.
        for i, j, k, t in combinations(range(h), 4):
            x, y, z = K[i][j], K[i][k], K[i][t]
            if not (x and y and z and K[j][k] == x*y and K[j][t] == x*z and K[k][t] == y*z):
                continue
            v = tuple(u[i]+x*u[j]+y*u[k]+z*u[t] for u in K)
            s = tuple(int(e >= 3)-int(e <= -3) for e in v)
            found.add(s)
            found.add(tuple(-e for e in s))
    return found


def signed_example(g, d):
    labels = [(i, j, z) for i, j in combinations(range(g), 2) for z in range(d)]
    m, h = len(labels), 2*len(labels)
    law, short = [], []
    for c in (0, 1):
        for i in range(g):
            other = 1-i if i <= 1 else 2+(i-1) % (g-2)
            neg = (min(i, other), max(i, other), 0)
            t = [0]*h
            for a, e in enumerate(labels):
                if i in e[:2]:
                    t[c*m+a] = -1 if e == neg else 1
            assert t.count(-1) == 1
            law.append((tuple(t), h))
    for i in range(m):
        x = [0]*h
        x[i], x[m+i] = 1, -1
        short.append((tuple(x), 1))
    C, L, M = coeff(law+short)
    assert all(M[i][m+j] == -int(i == j) for i in range(m) for j in range(m))
    p = labels.index((2, 3, 0))
    assert M[p][p+1] == 0
    idx = labels.index((0, 1, 0))
    k = (g-1)*d
    cap = k-g
    y = [-1]*h
    y[idx] = 1
    mixed = sum(M[i][j] for i, j in combinations(range(h), 2))
    assert C-sum(L)+2*mixed == 0
    new = C+sum(x*b for x, b in zip(L, y))+2*sum(M[i][j]*y[i]*y[j]
                                                   for i, j in combinations(range(h), 2))
    assert new == 2*h*8
    # At the new origin bit slopes come from one-bit flips around y.
    slopes = sum(-2*y[i]*(L[i]+2*sum(M[i][j]*y[j] for j in range(h) if j != i))
                 for i in range(h))
    witness = 2*h*face(cap, k, 0)+(2*g-2)*h*face(cap, k, 1)+(m-1)*face(cap, 2, 1)
    assert 8*witness == cap*new+slopes < 0
    pi = list(range(h))
    Random(1310).shuffle(pi)
    result = signed_readout([[M[i][j] for j in pi] for i in pi])
    assert all(tuple(t[i] for i in pi) in result for t, _ in law)
    print("signed axes, long terms, blocked cap, face, proposals", h, len(law),
          cap, witness, len(result))


def supports(M):
    n = len(M)
    answers = {(1 << n)-1}
    levels = thresholds(M)
    for a in levels:
        K = [sum(1 << j for j, v in enumerate(row) if i == j or v >= a)
             for i, row in enumerate(M)]
        for i, j, k in combinations(range(n), 3):
            u = K[i] & K[j] & K[k]
            if u:
                answers.add(u)
    return answers, len(levels)


def saturated_example():
    s, n = 10, 30
    blocks = [e for e in combinations(range(5), 2) for _ in range(3)]
    stars = [[i for i, e in enumerate(blocks) if a in e] for a in range(5)]
    rng = Random(1492)
    L = 1 << 160
    G = {}
    for a, star in enumerate(stars):
        masks = [(rng.randint(1, 2), A) for A in combinations(star, s)]
        T = sum(w for w, A in masks)
        own = gram(masks)
        assert min(4*own[i, i] for i in star) >= T
        for e, v in own.items():
            G[e] = G.get(e, 0)+(2**s if a == 0 else 1)*L**4*v
    basis, both, _ = tree(s, [0, 1], list(range(2, n)))
    small = [(1+L*(i+1), A) for i, A in enumerate(basis)]
    small += [(L**2, A) for A in both]+[(L**2*2**s, basis[0])]
    low = gram(small)
    low_mass = sum(w for w, A in small)+L**3*comb(n, s)
    assert 2*n*factorial(n)*(2**s+3*n*n) < L
    for i in range(n):
        for j in range(i, n):
            e = i, j
            v = low.get(e, 0)+L**3*comb(n-1-(i != j), s-1-(i != j))
            assert 0 < v < L**4
            if i == j:
                assert 4*v >= low_mass
            G[e] = G.get(e, 0)+v
    diag = [G[i, i] for i in range(n)]
    assert 100*min(diag)*s < sum(diag)
    pi = list(range(n))
    rng.shuffle(pi)
    M = [[G[min(i, j), max(i, j)] if i != j else 0 for j in pi] for i in pi]
    found, count = supports(M)
    index = invert_order(pi)
    assert all(sum(1 << index[i] for i in U) in found for U in stars)
    assert (1 << n)-1 in found
    print("saturated axes, visible levels, supports including extras", n, count, len(found))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    signed_example(5, 3)
    saturated_example()
