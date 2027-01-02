"""At small scales check every cut, both inside and outside the observed family."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from math import comb


def g(j):
    return (j-1)*(j-2)//2


def patterns(m, prob):
    t = m+1
    markers = range(-t, 0)
    U = range(2*m)
    p = Counter()
    for i in markers:
        p[i,] += Q(1, 4*t)
        for j in U:
            p[i, j] += Q(1, 4*t*2*m)
    for ij in combinations(markers, 2):
        p[ij] += Q(1, 4*comb(t, 2))
    for (i, j), w in prob.items():
        for k in U:
            if k not in (i, j):
                p[tuple(sorted((i, j, k)))] += Q(w, 4*(2*m-2))
    return p


def pairs(m, p):
    f = 3*m-1
    ns = tuple(range(-m-1, 2*m))
    z = Counter()
    for a, w in p.items():
        h = 2*m-len(a)
        for ij in combinations(a, 2):
            z[ij] += w
        for i in a:
            z[i, 2*m] += w*Q(h, f)
        z[2*m, 2*m+1] += w*Q(h*(h-1), f*(f-1))
    return z, ns


def inspect(m, prob, delta, wiggle):
    z, ns = pairs(m, patterns(m, prob))
    z.update(wiggle)
    inferred = {(i, j): max(0, (4*(m-1)*z[i, j]-Q(1, m))/(m-2))
                for i, j in combinations(range(2*m), 2)}
    assert all(abs(w-prob.get(ij, 0)) <= 8*delta for ij, w in inferred.items())
    fitted, _ = pairs(m, patterns(m, inferred))
    assert all(abs(z[ij]-fitted[ij]) <= 16*m*m*delta for ij in z)
    assert all(Q(1, 2*m) < sum(p for ij, p in inferred.items() if i in ij) < Q(2, m)
               for i in range(2*m))
    theta = Q(1, 2**36)
    heavy = [ij for ij, w in inferred.items() if w >= theta]
    assert all(any(not set(i) & set(j) for j in heavy) for i in heavy)
    f = 3*m-1
    R = 2*m
    V = 2*m
    hh = {i: (sum(z[tuple(sorted((i, j)))] for j in ns if j != i)+f*z[i, V])/(R-1)
          for i in ns}
    hf = (sum(z[i, V] for i in ns)+(f-1)*z[V, V+1])/(R-1)
    mass = (sum(hh.values())+f*hf)/R
    tested = inside = 0
    for bits in range(1 << len(ns)):
        S = {v for i, v in enumerate(ns) if bits >> i & 1}
        literal = all(i in S for i in range(-m-1, 0)) and all(
            (i in S) != (j in S) for i, j in heavy)
        base = mass-sum(hh[i] for i in S)+sum(z[ij] for ij in combinations(sorted(S), 2))
        lin = sum(z[i, V] for i in S)-hf
        for j in range(f+1):
            loss = base+lin*j+comb(j, 2)*z[V, V+1]
            if literal and j == 0:
                assert abs(loss) < 10*m*m*theta
                inside += 1
            else:
                assert loss > 0
            tested += 1
    return tested, inside


def checks():
    delta = Q(1, 2**48)
    m = 3
    match = {(0, 1): Q(1, 3), (2, 3): Q(1, 3), (4, 5): Q(1, 3)}
    alternate = {(0, 3): Q(1, 3), (1, 2): Q(1, 3), (4, 5): Q(1, 3)}
    odd = {ij: Q(1, 6) for v in (0, 3) for ij in combinations(range(v, v+3), 2)}
    tests = [(odd, 0)]
    for a, count in [(0, 8), (delta, 8), (Q(1, 2**37), 8),
                     (Q(1, 2**33), 4), (Q(1, 2), 4)]:
        mix = {ij: a*alternate.get(ij, 0)+(1-a)*match.get(ij, 0)
               for ij in set(match) | set(alternate)}
        tests.append((mix, count))
    tested = 0
    for law, count in tests:
        for v in (-delta/2, 0, delta/2):
            # Alternating cycle keeps every singleton and mass fixed.
            n, inner = inspect(m, law, delta, {(0, 1): v, (2, 3): v, (0, 3): -v, (1, 2): -v})
            assert inner == count
            tested += n
    print("cuts modulo filler symmetry", tested)


if __name__ == "__main__":
    checks()
