"""Exact interpolation of an output-only table and checks over all small cuts."""
from fractions import Fraction as F
from functools import reduce
from itertools import product
from math import prod
from operator import xor


def chi(k, x):
    return (-1)**((k & x).bit_count())


def image(h, g):
    # A length-preserving nonlinear map on the attained inputs.
    t = h*h+g+2
    a = F(2**h, 1+t*t)
    return (a*(1-t*t), a*2*t)


def solve(rows):
    # Invert the evaluation matrix of the different powers.
    n = len(rows)
    for i in range(n):
        p = rows[i][i]
        rows[i] = [a/p for a in rows[i]]
        for j in range(n):
            if j != i:
                rows[j] = [a-rows[j][i]*b for a, b in zip(rows[j], rows[i])]
    return [row[n:] for row in rows]


def check(n=7):
    size = n+1
    assert size.bit_count() == 1
    coeff = []
    for k in range(size):
        rows = []
        for h in range(size):
            y = [sum(chi(k, g)*image(h, g)[j] for g in range(size))/size
                 for j in range(2)]
            rows.append([F(b**h) for b in range(1, size+1)]+y)
        coeff.append(solve(rows))
    words = list(product((0, 1), repeat=n))
    for x in words:
        agg = reduce(xor, (i*b for i, b in enumerate(x, 1)))
        out = image(sum(x), agg)
        assert sum(v*v for v in out) == 4**sum(x)
        vals = [F(0), F(0)]
        for k in range(size):
            for b in range(1, size+1):
                term = prod((b*chi(k, i))**a for i, a in enumerate(x, 1))
                for j in range(2):
                    vals[j] += term*coeff[k][b-1][j]
        assert tuple(vals) == out
    cases = 0
    # Row, exterior, fixed to zero, fixed to one.
    for roles in product("RE01", repeat=n):
        labels = [i for i, a in enumerate(roles, 1) if a == "R"]
        if not labels:
            continue
        seen = {0}
        for i in labels:
            seen.update([u ^ i for u in seen])
        assert len(seen) >= len(labels)+1
        cases += 1
    print(f"{len(words)} nonlinear outputs from {size**2} shared products, "
          f"{cases} cut and pin choices")


if __name__ == "__main__":
    check()
