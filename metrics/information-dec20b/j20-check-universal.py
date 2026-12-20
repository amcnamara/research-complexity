"""Exact tests for the local inverse at zero and the finite off-cell bound."""

from fractions import Fraction
from functools import reduce
from itertools import product
from math import comb, prod
from operator import xor


def check(n, k):
    t = (n // k + 1).bit_length() - 1
    b = 2**t - 1
    offsets = range(0, k * b, b)
    words = range(2**n)
    centers = [
        w for w in words if all(
            not reduce(xor, (i + 1 for i in range(b) if (w >> (o+i)) & 1), 0)
            for o in offsets
        )
    ]
    m = len(centers)
    assert m == 2**(n - k*t)
    assert m * sum(comb(n, j) for j in range(k+1)) >= len(words)
    B = (2*b - 1)**k
    # Very unequal, nonproduct target and alternating corners of the box.
    wts = [1 if i == 0 else 2**180 + i*i for i in words]
    p = [Fraction(w, sum(wts)) for w in wts]
    a = min(p)
    assert a < Fraction(1, 2**180)
    q = [z if i % 2 else z/2 for i, z in enumerate(p)]
    tau = (a/2)**B * a/(8*B*m)
    exterior = 0
    negative = 0
    for y in words:
        owners = []
        for c in centers:
            d = c ^ y
            g = (d >> (k*b)).bit_count()
            factors = []
            for o in offsets:
                flips = [1 << (o+i) for i in range(b) if d & (1 << (o+i))]
                s = len(flips)
                g += s * (s-1)
                factors.append([(0, 1-s)] + [(bit, 1) for bit in flips])
            f = {}
            for term in product(*factors):
                coeff = prod(z for _, z in term)
                if coeff:
                    f[c ^ sum(z for z, _ in term)] = coeff
            assert sum(f.values()) == 1 and sum(map(abs, f.values())) <= B
            if not g:
                owners.append(c)
                # Exact Jacobian row at zero noise. All other cells vanish.
                assert f == {y: 1}
                continue
            exterior += 1
            negative += int(min(f.values()) < 0)
            # tau**g <= tau, so this tests a larger off-cell term.
            bound = tau * prod(q[x]**v for x, v in f.items())
            assert 0 < bound <= a/(8*B*m)
            assert bound * sum(abs(v)/q[x] for x, v in f.items()) <= Fraction(1, 4*m)
        assert len(owners) == 1
    print(n, k, m, len(words), exterior, negative)


if __name__ == "__main__":
    print("N k cells rows off_cell_checks negative_rows")
    for dims in [(2, 2), (5, 2), (6, 2), (7, 2), (9, 3), (10, 3)]:
        check(*dims)
