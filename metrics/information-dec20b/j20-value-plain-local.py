"""Rational checks of the label refinement, branch pooling and density bound."""
from fractions import Fraction as F
from random import Random
from itertools import product
from collections import defaultdict

rng = Random(31)
X, Z, J, B = range(9), range(16), range(3), range(4)


def prob(S):
    a = {i: rng.randrange(1, 8) for i in S}
    return {i: F(n, sum(a.values())) for i, n in a.items()}


def mass(p, G):
    return sum(p[x] for x in G)


def gap(r, s):
    return sum(abs(r[j] - s[j]) for j in J)


def experiment():
    p, w = prob(X), prob(B)
    r = {b: prob(Z) for b in B}
    q = {z: sum(w[b]*r[b][z] for b in B) for z in Z}
    bins = {(x, z): rng.choice(J) for x, z in product(X, Z)}

    def row(x, L, a):
        return {j: sum((a[z] for z in L if bins[x, z] == j), F(0))/mass(a, L)
                for j in J}

    def energy(parts):
        return sum(p[x]*mass(q, L)*sum(a*a for a in row(x, L, q).values())
                   for x, L in product(X, parts))

    old = [list(Z)]
    groups = defaultdict(list)
    for x in X:
        groups[tuple(int(2*a) for a in row(x, Z, q).values())].append(x)
    groups = list(groups.values())

    def profile(G, z):
        return {j: sum((p[x] for x in G if bins[x, z] == j), F(0))/mass(p, G)
                for j in J}

    def mean(G, a):
        return {j: sum(a[z]*profile(G, z)[j] for z in Z) for j in J}

    new = defaultdict(list)
    for z in Z:
        new[tuple(int(4*t) for G in groups for t in profile(G, z).values())].append(z)
    inc = energy(new.values()) - energy(old)
    coarse, fine = F(0), F(0)
    restored = 0
    for G in groups:
        m = mean(G, q)
        coarse += mass(p, G)*sum(q[z]*gap(m, profile(G, z)) for z in Z)
        for L in new.values():
            a = {z: q[z]/mass(q, L) if z in L else 0 for z in Z}
            u = mean(G, a)
            fine += mass(p, G)*mass(q, L)*sum((u[j]-m[j])**2 for j in J)
        drift = sum(w[b]*gap(mean(G, r[b]), m) for b in B)
        assert drift <= sum(q[z]*gap(m, profile(G, z)) for z in Z)
        for b, x in product(B, G):
            a, v = mean(G, r[b]), row(x, Z, q)
            u = F(1, 5)
            # h is the density of a replacement relative to q.
            for z in Z:
                h = {j: (F(int(bins[x, z] == j))/v[j] if v[j] >= u else 1)
                     for j in J}
                assert sum(v[j]*h[j] for j in J) <= 1+len(J)*u
                assert sum(a[j]*h[j] for j in J) <= 1+len(J)*u+gap(a, v)/u
                restored += 1
    assert inc >= fine
    assert max(F(0), coarse - F(len(J), 4))**2 <= len(J)*fine
    return restored, int(inc > 0)


if __name__ == "__main__":
    values = [experiment() for _ in range(30)]
    print("Restorations and positive increments:", [sum(v) for v in zip(*values)])
