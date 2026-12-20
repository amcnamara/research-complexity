"""Separator and signed-selector tests in exact arithmetic."""
from fractions import Fraction as F
from itertools import product
from math import comb


def split(m, steps, delta):
    # Each state persists. A revealing letter (probability 1-delta)
    # says only whether it is zero. The m erasure letters have
    # exponentially unequal probabilities. Keep all nonempty supports.
    alphabet = [[1-delta, 0, 0], [0, 1-delta, 1-delta]]
    alphabet += [[delta*F(2**i, 2**m-1)]*3 for i in range(m)]
    assert all(sum(row[j] for row in alphabet) == 1 for j in range(3))
    # Aggregate by support. Diagonal weights suffice for all boundaries.
    table = {(0, 1, 2): [F(1)]*3}
    for _ in range(steps):
        new = {}
        for v, y in product(table.values(), alphabet):
            w = [a*b for a, b in zip(v, y, strict=True)]
            mask = tuple(i for i in range(3) if w[i])
            if not mask:
                continue
            old = new.setdefault(mask, [F(0)]*3)
            new[mask] = [a+b for a, b in zip(old, w, strict=True)]
        table = new
    assert max(len(k) for k in table if k != (0, 1, 2)) == 2
    unresolved = table[0, 1, 2]
    assert sum(unresolved) == 3*delta**steps
    tests = 0
    for a, b in product(range(5), repeat=2):
        if a+b > 4:
            continue
        prior = [F(a, 4), F(b, 4), F(4-a-b, 4)]
        for future in product([0, F(1, 3), 1], repeat=3):
            loss = sum(x*y*z for x, y, z in zip(unresolved, prior, future, strict=True))
            assert 0 <= loss <= delta**steps
            tests += 1
    return tests


def gates():
    # Bernstein smoothing of a binary threshold, evaluated both inside
    # and far outside the fitted box. Terminal multipliers may be wrong.
    tests = failures = 0
    for x in [F(-8192), F(-1), F(2), F(8192)] + [F(i, 16) for i in range(17)]:
        a = sum(comb(31, i)*x**i*(1-x)**(31-i) for i in range(16, 32))
        for g, h, t in product([-1, F(-1, 3), 1], repeat=3):
            for r in (1, -31, 2**50):
                raw = g*a*r+h*(1-a)*r+t*(1-r)
                failures += int(raw > 1)
                cap = 1+(g-1)*(a*r)**2+(h-1)*((1-a)*r)**2+(t-1)*(1-r)**2
                assert cap <= 1
                if r == 1 and 0 <= x <= 1 and abs(x-F(1, 2)) >= F(1, 4):
                    assert abs(cap - (g if x > F(1, 2) else h)) < F(1, 100)
                tests += 1
    assert failures > 0
    return tests, failures


if __name__ == "__main__":
    print(sum(split(m, s, d) for m, s, d in product(
        (1, 257), (1, 7, 64), (F(1, 2), F(1, 2**50), 1-F(1, 2**50)))),
        "separator tests, (gates, unguarded overshoots)", gates())
