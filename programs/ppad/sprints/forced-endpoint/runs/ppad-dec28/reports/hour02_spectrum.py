"""Check the hourly review's finite Fourier and mixture claims on free face bits.

Frequencies and inputs are bit masks, with the x half least significant.
All signed transforms are unnormalised integers.
"""

from itertools import product


def sign(mask):
    return 1 - 2 * (mask.bit_count() % 2)


def spectrum(values):
    v = list(values)
    h = 1
    while h < len(v):
        for j in range(0, len(v), 2 * h):
            for k in range(j, j + h):
                v[k], v[k + h] = v[k] + v[k + h], v[k] - v[k + h]
        h *= 2
    return v


def check_translations(r, b):
    n, a = 1 << r, 1 << b
    domain = range(n * n)
    target = [sign((i % n) & (i // n)) for i in domain]
    assert spectrum(target) == [n * s for s in target]
    total, used = [0] * len(domain), set()
    for u, v in product(range(0, n, a), repeat=2):
        column = []
        for i in domain:
            x, y = i % n, i // n
            exact = (x & y) & (a - 1)
            out = sign(exact ^ (u & y) ^ (x & v) ^ (u & v))
            column.append(out)
            total[i] += target[i] * out
        support = set()
        for i, coeff in enumerate(spectrum(column)):
            if coeff:
                assert a * coeff == target[i] * n * n
                support.add(i)
        assert len(support) == a * a and not used.intersection(support)
        used.update(support)
    assert used == set(domain)
    assert set(total) == {n // a}  # Divide by (n/a)^2 for the mean.


def one_nonlinear_gate():
    # On four variables any circuit with at most one nonlinear binary gate
    # has the form l0 + l1*l2, including affine-only outputs.
    domain = range(16)
    forms = [sum(((i & j).bit_count() % 2 ^ c) << i for i in domain)
             for j, c in product(domain, range(2))]
    tables = {f ^ (g & h) for f, g, h in product(forms, repeat=3)}
    target = [sign((i % 4) & (i // 4)) for i in domain]
    tight = 0
    for table in tables:
        values = [1 - 2 * ((table >> i) & 1) for i in domain]
        coeff = spectrum(values)
        assert sum(bool(x) for x in coeff) <= 4
        score = sum(x * y for x, y in zip(values, target))
        assert score <= 8
        if score == 8:
            tight += 1
            assert sum(bool(x) for x in coeff) == 4
            assert all(x == 0 or x == 8 * y for x, y in zip(coeff, target))
    assert tight > 0
    print("Distinct tables and tight tables at r=2, b=1:", len(tables), tight)


if __name__ == "__main__":
    one_nonlinear_gate()
    for pairs in range(1, 6):
        for budget in range(pairs + 1):
            check_translations(pairs, budget)
    print("Pointwise equality and disjoint supports for 20 parameter pairs")
