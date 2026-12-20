"""Check finite upgrades, including zero columns and nontrivial residuals."""
from fractions import Fraction as F
from itertools import product
from math import floor


def upgrade(P, q, N):
    k, d = len(P), len(P[0])
    weights = [sum(col)/k for col in zip(*P)]
    bins = {}
    for u, w in enumerate(weights):
        if w:
            key = tuple(floor(q*p[u]/(k*w)) for p in P)
            bins.setdefault(key, []).append(u)
    mass = {c: sum(weights[u] for u in us) for c, us in bins.items()}
    shared = {c: [w/mass[c] if u in us else 0 for u, w in enumerate(weights)]
              for c, us in bins.items()}
    assert all(sum(row) == 1 for row in shared.values())
    B = (q+1)**k
    residuals = []
    for x, p in enumerate(P):
        b = {c: F(floor(N*k*mass[c]*c[x]/q), N) for c in bins}
        used = [sum(b[c]*shared[c][u] for c in bins) for u in range(d)]
        rem = [a-v for a, v in zip(p, used)]
        rho = 1-sum(b.values())
        assert min(rem) >= 0 and sum(rem) == rho
        assert rho <= F(k, q) + F(B, N)
        reveal = [v/rho for v in rem] if rho else p
        assert sum(reveal) == 1
        assert [v + rho*r for v, r in zip(used, reveal)] == list(p)
        residuals.append(rho)
    return residuals, any(len(us) > 1 for us in bins.values())


def controls():
    rows = [tuple(F(x, 4) for x in row) for row in product(range(5), repeat=4)
            if sum(row) == 4]
    count = merged = zero = positive = 0
    for P in product(rows, repeat=2):
        residuals, multi = upgrade(P, 8, 4096)
        count += 1
        merged += multi
        zero += residuals.count(0)
        positive += sum(r > 0 for r in residuals)
    assert min(merged, zero, positive) > 0
    print("channels, pooled, zero and positive residual rows", count, merged, zero, positive)


def thresholds():
    checked = 0
    for m in range(1, 65):
        mid = [F(2*i+1, 2*m) for i in range(m)]
        p = [[2*(u if x else 1-u)/m for u in mid] for x in (0, 1)]
        assert all(sum(row) == 1 for row in p)
        for i in range(m+1):
            s = F(i, m)
            assert [sum(row[i:]) for row in p] == [(1-s)**2, 1-s*s]
            assert sum(max(u-s, 0) for u in mid)/m == (1-s)**2/2
            if i < m:
                t = mid[i]
                gap = (1-t)**2/2 - sum(max(u-t, 0) for u in mid)/m
                assert gap == F(1, 8*m*m)
                checked += 1
    print("missing midpoint inequalities", checked)


if __name__ == "__main__":
    controls()
    thresholds()
