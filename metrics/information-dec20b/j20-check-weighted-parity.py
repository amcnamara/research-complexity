"""Exact certificates for hostile legal weights and two-mask order controls."""
from itertools import product
from math import log2, prod
from fractions import Fraction as F

pins = list(product(range(4), range(2)))
legal = [x for x in range(16) if x.bit_count() % 2]
bad = [x for x in range(16) if x not in legal]
rows = [[j for j, (i, b) in enumerate(pins) if (x >> i) & 1 == b] for x in range(16)]


def certificate(c, v):
    active = [j for j in range(8) if c[j]]
    weight = {x: v[i]+sum(c[j] for j in rows[x]) for i, x in enumerate(legal)}
    assert min(weight.values()) > 0
    aim = {j: prod(F(c[j], weight[x]) for x in legal if j in rows[x]) for j in active}
    mult = c.copy()
    # Search for integer multipliers by scaling. Termination only needed
    # on this finite suite. Acceptance uses rational comparisons alone.
    for it in range(500):
        total = {x: sum(mult[j] for j in rows[x]) for x in bad}
        den = {j: prod(total[x] for x in bad if j in rows[x]) for j in active}
        if all(2*F(mult[j]**4, den[j])**4 >= aim[j]**4 for j in active):
            for x in bad:
                if total[x]:
                    assert sum(F(mult[j], total[x]) for j in rows[x]) == 1
            return it
        score = {j: (log2(den[j])+log2(aim[j].numerator)-log2(aim[j].denominator))/4
                 for j in active}
        for j in active:
            mult[j] = round(2**(128+score[j]-min(score.values())))
    raise AssertionError((c, v))


def split_checks():
    # Six physical bits comprising three prescribed pairs. Strong fields
    # and asymmetric couplings are common across two draws.
    n = 6
    energy = {}
    parity = {}
    for x in range(1 << n):
        a = [(-1)**(x >> i & 1) for i in range(n)]
        energy[x] = sum((13*i-41)*a[i] for i in range(n)) + sum(
            (4096*i-513*j-7)*a[i]*a[j] for i in range(n) for j in range(i))
        parity[x] = sum(((a[i] != a[i+1]) << (i//2)) for i in range(0, n, 2))
    count = 0
    for t in range(1 << n):
        for j in range(8):
            j2 = j ^ parity[t]
            def value(x):
                return 16*(energy[x]+energy[x^t])-2*((parity[x]^j).bit_count() +
                                                     (parity[x^t]^j2).bit_count())
            for x in range(1 << n):
                # Mixed rectangle difference sees only penalties from split pairs.
                y, z = x & t, x & ~t
                mixed = value(x)-value(y)-value(z)+value(0)
                expect = 0
                for r in range(3):
                    if parity[t] & (1 << r) and x & (3 << (2*r)) == 3 << (2*r):
                        expect += 8*(-1)**(j >> r & 1)
                assert mixed == expect
                count += 1
    return count


if __name__ == "__main__":
    steps = []
    for mask in range(1, 256):
        c = [1 if mask >> j & 1 else 0 for j in range(8)]
        for high in (1, 2**20, 2**100):
            scale = [1, high, high**2, 1, high**2, high, high, 1]
            d = [a*b for a, b in zip(c, scale, strict=True)]
            v = [int(not sum(d[j] for j in rows[x])) for x in legal]
            steps.append(certificate(d, v))
            steps.append(certificate(d, [1 if i not in (1, 6) else high**3 for i in range(8)]))
    print("integer allocation certificates, maximum iterations", len(steps), max(steps))
    print("second mask rectangles", split_checks())
