"""Geometrically separated positive diagonals with many exact ties."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "cc-marginal-exchange"))
from core import basis


def example(r, biased):
    k, m = 3*r, r//2
    assert r >= 10 and r == 2*m
    f = 2*r-1
    x = [(4*r)**i for i in reversed(range(m))]
    q, X = x[0], sum(x)
    e = F(1, r-1)
    M = 2*m
    A = range(M)
    fillers = list(range(M+1, k))
    assert len(fillers) == f
    beta = {i: 2*j-f+1 for j, i in enumerate(fillers)}
    B = 16*k*k
    scale = B*(r-1)*f*(f-1)*(f-2)
    D = 1024*X*X
    c = F((r-3)*X+(r-2)*q, f)
    strata = [([M], D, 1)]
    for i, a in enumerate(x):
        tail = sum(x[i+1:])
        for j in range(i+1, m):
            for h in (0, 1):
                strata.append(([2*i, 2*i+1, 2*j+h], a*x[j], 1))
        u = e*a*a-a*tail
        v = (1-e)*a*a-a*tail
        assert min(u, v, q*a-u) > 0
        strata.extend([([2*i, 2*i+1], v, 1), ([M, 2*i, 2*i+1], u, 1)])
        strata.extend([([M, 2*i+h], q*a-u, 1+h) for h in (0, 1)])

    # Expand the exact uniform or linearly biased filler law by its moments.
    pairs = {(i, j): F() for i, j in combinations(range(k), 2)}
    for selected, w, a in strata:
        if not biased:
            a = 0
        assert a*r*max(beta.values()) < B
        l = r-len(selected)
        p = F(l, f)
        b = p*F(l-1, f-1)
        d = b*F(l-2, f-2)
        for i, j in combinations(sorted(selected), 2):
            pairs[i, j] += w
        for i, j in product(selected, fillers):
            pairs[i, j] += w*(p+(p-b)*F(a*beta[j], B))
        for i, j in combinations(fillers, 2):
            pairs[i, j] += w*(b+(b-d)*F(a*(beta[i]+beta[j]), B))
    assert min(pairs.values()) > 0
    assert all((v*scale).denominator == 1 for v in pairs.values())
    assert (int(max(pairs.values())*scale)+31).bit_length() < comb(k, 2)**2
    p = [sum(v for pair, v in pairs.items() if i in pair)/(r-1) for i in range(k)]
    assert p.index(max(p)) == M and min(p[i] for i in fillers) > max(p[i] for i in A)
    mass = sum(pairs.values())/comb(r, 2)
    assert all(p[i] == x[i//2]*(X+q-e*x[i//2]) for i in A)
    assert all(pairs[i, j] == x[i//2]*x[j//2] for i, j in combinations(A, 2))
    assert all(pairs[i, M] == q*x[i//2] for i in A)
    if not biased:
        assert all(pairs[i, j] == c*x[i//2] for i, j in product(A, fillers))
        u = pairs[M, fillers[0]]-q*c
        v = pairs[fillers[0], fillers[1]]-c*c
        assert min(u, v) > 0
        assert all(pairs[M, i] == q*c+u for i in fillers)
        assert all(pairs[i, j] == c*c+v for i, j in combinations(fillers, 2))
        mat = [[F(x[i//2]*x[j//2]) for j in A] for i in A]
        assert len(basis(dict(enumerate(mat)))) == 1
        assert len({(x[i]**2*scale).bit_length() for i in range(m)}) == m
    else:
        assert len({p[i] for i in fillers}) == f
        assert all(pairs[2*i, fillers[0]] != pairs[2*i+1, fillers[0]] for i in range(m))
    for bits in product((0, 1), repeat=m):
        cut = [2*i+h for i, h in enumerate(bits)]+[M]
        assert mass-sum(p[i] for i in cut)+sum(pairs[e] for e in combinations(cut, 2)) == 0
        for i in A:
            gap = p[i]-sum(pairs[min(i, j), max(i, j)] for j in cut if i != j)
            assert gap == (int(i in cut)-e)*x[i//2]**2
    return k, m, 2**m, len(strata)


if __name__ == "__main__":
    for r in (10, 14, 18):
        plain = example(r, False)
        assert example(r, True) == plain
        print("ordinary and biased: k, levels, ties each, strata", plain)
