"""Check true and fractional slot moments on two explicit masks."""

from fractions import Fraction as F
from itertools import combinations, product
from math import comb

r = 6
k = 3*r
m = 2*r+4
l = 2*r-2
law = [(F(1, 4), set(range(r))), (F(3, 4), set(range(r, 2*r)))]
p = [sum(w for w, A in law if i in A) for i in range(k)]
y = [[sum(w for w, A in law if i in A and j in A) for j in range(k)] for i in range(k)]


def slots(flags):
    out = []
    for a in range(1, m+1):
        c = 0
        row = []
        for f in flags:
            c += f
            row.append(min(f, max(0, 1-abs(c-a))))
        out.append(row)
    P = [sum(map(min, f, p)) for f in out]
    mid = [[sum(map(min, f, col)) for col in y] for f in out]
    Z = {(a, b): sum(map(min, out[b], mid[a])) for a, b in combinations(range(m), 2)}
    return P, Z


def fill(P, Z):
    # Test one copy on the first l slots.
    u = {ij: z for ij, z in Z.items() if ij[1] < l}
    zsum = sum(u.values())
    for i in range(l):
        incident = sum(z for ij, z in u.items() if i in ij)
        for j in range(l, l+r):
            u[i, j] = F((r-1)*P[i]-incident, r)
    for ij in combinations(range(l, l+r), 2):
        u[ij] = 1-F(2*sum(P[:l]), r)+F(zsum, comb(r, 2))
    assert sum(u.values()) == comb(r, 2)
    for i in range(l):
        assert sum(z for ij, z in u.items() if i in ij) == (r-1)*P[i]
    return u


def test(q):
    flags = [min(1, max(0, a-k*b)) for a, b in zip(q, p)]
    rounded = [int(x >= F(1, 2)) for x in flags]
    E = sum(abs(x-b) for x, b in zip(flags, rounded))
    P, Z = slots(flags)
    R, T = slots(rounded)
    ids = [i for i, b in enumerate(rounded) if b][:m]
    ids += [None]*(m-len(ids))
    assert R == [p[i] if i is not None else 0 for i in ids]
    assert all(z == (y[ids[i]][ids[j]] if ids[j] is not None else 0)
               for (i, j), z in T.items())
    u, v = fill(P, Z), fill(R, T)
    # Compare (7) against the uniform filler rule for this actual law.
    explicit = {ij: 0 for ij in v}
    for prob, mask in law:
        active = {i for i in range(l) if ids[i] in mask}
        choices = list(combinations(range(l, l+r), r-len(active)))
        for B in choices:
            for ij in combinations(sorted(active | set(B)), 2):
                explicit[ij] += prob/len(choices)
    assert explicit == v
    # The old interval uses opposite signs of one pair difference.
    for i, j in combinations(range(l), 2):
        old, new = u[i, j]-u[l, l+1], v[i, j]-v[l, l+1]
        budget = abs(old)+10000*E
        slack = budget-abs(new)
        assert slack >= 0
        for sign, word in product((-1, 1), (0, 1-R[i]-R[j]+v[i, j], v[i, j])):
            assert word >= 0
            paid = word+abs(new)-sign*new
            assert paid+slack == word+budget-sign*new
    return E, max(P), max(Z.values()), max(R)


if __name__ == "__main__":
    for q in [[0]*k, [k+1]*k, [k+1, 0, 0]*r]:
        assert test(q)[0] == 0
    E, top, edge, true_top = test([5]*r+[14]*r+[0]*r)
    assert E > 0 and top > 1 and edge > 1 and true_top <= 1
    print("Blank, truncated and sparse binary lists passed.")
    print("Fractional error, largest singleton and pair, rounded maximum:", E, top, edge, true_top)
