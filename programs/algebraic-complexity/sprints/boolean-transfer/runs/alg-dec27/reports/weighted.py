"""Finite exact checks of weighted.md. Run with python3 -B weighted.py."""
from fractions import Fraction as F
from itertools import product
from math import ceil


def disagreement(a, z):
    return (a & z).bit_count() % 2


def complement():
    total = 0
    for mass in [(1, 1, 2), (0, 3, 1), (1, 10**20, 3), (0, 0, 0)]:
        size = sum(mass) or 1
        beta = [F(3*v, size) for v in mass]
        beta.append(3-sum(beta))
        copies = [ceil(w) for w in beta]
        assert sum(copies) <= 6
        assert all(w <= c for w, c in zip(beta, copies))
        for rows in product(range(8), repeat=3):
            a = (*rows, 0)
            def load(u):
                return sum(w * disagreement(b, u) for b, w in zip(a, beta))
            control = sum(j for j in (1, 2, 4) if 2*load(j) > 3)
            def residual(u):
                return sum(w * disagreement(b ^ control, u)
                           for b, w in zip(a, beta))
            assert all(2*residual(j) <= 3 for j in (1, 2, 4))
            for z in range(8):
                price = 3*z.bit_count() - load(z)
                branch = (3*(z.bit_count()-1) + residual(z)
                          if disagreement(control, z)
                          else 3*z.bit_count() - residual(z))
                assert price == branch >= 0
                total += 1
    return total


def trace():
    # Parallel reuse, skipping a layer, negative coefficients and an affine offset.
    masks = (1, 7, 14, 9)
    gates = [(-3, {0: 4, 1: -2, 2: 2}),
             (-1, {1: 2, 3: -6, 4: 4}),
             (-1, {2: -2, 4: -2, 5: 4})]
    m = len(masks)
    q = [0]*(m+len(gates))
    q[-1] = 1
    for j in reversed(range(len(gates))):
        for i, w in gates[j][1].items():
            q[i] += abs(w)*q[m+j]
    cost = sum(q[:m])
    assert 1 <= cost <= 12**3
    def run(x):
        z = [disagreement(a, x) ^ (i == 2) for i, a in enumerate(masks)]
        p = [0]*len(q)
        for j, (bias, row) in enumerate(gates, m):
            score = bias + sum(w*z[i] for i, w in row.items())
            z.append(int(score > 0))
            p[j] += q[j]*(2*abs(score)-1)
            for i, w in row.items():
                p[i] += q[j]*(abs(w)-w*(2*z[i]-1)*(2*z[j]-1))
        assert min(p) >= 0
        return z, p
    words = [run(x) for x in range(16)]
    assert {z[-1] for z, _ in words} == {0, 1}
    distinct = 0
    for x, (a, u) in enumerate(words):
        for y, (b, v) in enumerate(words):
            d = [i ^ j for i, j in zip(a, b)]
            paid = sum(q[i]*d[i] for i in range(m))
            slack = cost*(x ^ y).bit_count()-paid
            assert slack >= 0
            local = sum(t*(p+r) for t, p, r in zip(d, u, v))
            assert local == 2*(paid-d[-1])
            assert 2*slack+local == 2*(cost*(x ^ y).bit_count()-d[-1])
            distinct += d[-1]
    return cost, distinct


if __name__ == "__main__":
    print("mask triples and differences:", complement())
    print("threshold budget and ordered opposite pairs:", trace())
