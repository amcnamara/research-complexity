"""Exact finite checks for pair.md. Only a nonzero residue is used to certify rank."""
from fractions import Fraction
from itertools import combinations, product
from math import prod


def full(rows, prime=1000000007):
    """A nonzero square determinant modulo prime implies a nonzero integer one."""
    rows = [[v % prime for v in row] for row in rows]
    for j in range(len(rows)):
        k = next((i for i in range(j, len(rows)) if rows[i][j]), None)
        if k is None:
            return False
        rows[j], rows[k] = rows[k], rows[j]
        inv = pow(rows[j][j], -1, prime)
        for i in range(j + 1, len(rows)):
            c = rows[i][j] * inv % prime
            rows[i] = [(v - c * w) % prime for v, w in zip(rows[i], rows[j])]
    return True


def weight(nodes, t):
    """All coefficients of the Lagrange basis polynomial at t."""
    row = [Fraction(1)]
    for r in nodes:
        if r != t:
            row = [(v - r * w) / (t - r)
                   for v, w in zip([0] + row, row + [0])]
    return row


def mask_check():
    u = 3
    targets = [(1, 2, 3), (3, 1, 2), (1, 1, 2)]
    m = 3 * u - 1
    ts = [j * j + 11 * j + 2 for j in range(m * len(targets))]
    y = [[t**j for j in range(u)] for t in ts]
    x = [[v + t**(u + j) for j, v in enumerate(targets[i // m])]
         for i, t in enumerate(ts)]
    for i, b in enumerate(targets):
        ids = range(i * m, (i + 1) * m)
        weights = {l: weight([ts[j] for j in ids], ts[l]) for l in ids}
        for h, r, c in product(range(u), repeat=3):
            val = sum(weights[l][h] * x[l][r] * y[l][c] for l in ids)
            assert val == (b[r] if c == h else 0)
    assert all(full(rows) for rows in combinations(x, u))
    assert all(full(rows) for rows in combinations(y, u))
    assert all(full([*rows, list(b)]) for rows in combinations(x, u - 1)
               for b in targets)
    cyclic = [[x[i][r] * y[(i + 1) % len(ts)][c]
               for r, c in product(range(u), repeat=2)] for i in range(len(ts))]
    assert full(cyclic[:u*u])
    minors = [[row[u*r+c] for r, c in product(range(u-1), repeat=2)]
              for row in cyclic]
    count = 0
    for rows in combinations(minors, (u - 1)**2):
        assert full(rows)
        count += 1
    print(f"u={u}, {len(ts)} labels: exact decoding, factor tests, {count} projected cyclic minors")


def moment_check():
    # GF(8) in polynomial basis, modulus X^3 + X + 1.
    def mul(a, b):
        result = 0
        while b:
            if b & 1:
                result ^= a
            b >>= 1
            a <<= 1
            if a & 8:
                a ^= 11
        return result

    q = 8
    signs = [[(-1)**((mul(a, x) ^ mul(b, mul(x, mul(x, x)))) & 1)
              for x in range(q)] for a, b in product(range(q), repeat=2)]
    for ixs in product(range(q), repeat=4):
        s = sum(prod(row[i] for i in ixs) for row in signs)
        assert s == (q*q if all(ixs.count(i) % 2 == 0 for i in ixs) else 0)
    print(f"q={q}: all {q**4} fourth moments on {len(signs)} sign labels")


if __name__ == "__main__":
    mask_check()
    moment_check()
