"""Independent rational checks of (15), (20) and (23).

The second algebra calculation uses exact rational inverses and evaluates
the integer words at another prime. The block calculations use integer
row operations with no modular reduction.
"""

from fractions import Fraction as F
from math import gcd
from random import Random

from residues import H, idx


def rank(rows, mod=None):
    pivots = {}
    for row in rows:
        w = {i: x for i, x in enumerate(row) if x}
        while w:
            j = min(w)
            if j not in pivots:
                pivots[j] = w
                break
            v = pivots[j]
            hit, pivot = w[j], v[j]
            s = w.keys() | v.keys()
            w = {i: pivot*w.get(i, 0) - hit*v.get(i, 0) for i in s}
            if mod:
                w = {i: x % mod for i, x in w.items() if x % mod}
            else:
                g = gcd(*w.values())
                w = {i: x//g for i, x in w.items() if x}
    return len(pivots)


def op(times, n=H):
    return [[times(i, j) for j in range(n)] for i in range(n)]


def mul(a, b):
    cols = list(zip(*b))
    return [[sum(x*y for x, y in zip(row, col) if x and y)
             for col in cols] for row in a]


def dbl_solve(a, b):
    rows = [[F(x) for x in u+v] for u, v in zip(a, b)]
    for i in idx:
        j = next(j for j in range(i, H) if rows[j][i])
        rows[i], rows[j] = rows[j], rows[i]
        rows[i] = [x/rows[i][i] for x in rows[i]]
        for t in idx:
            if t != i:
                rows[t] = [x-rows[t][i]*y for x, y in zip(rows[t], rows[i])]
    assert all((2*x).denominator == 1 for row in rows for x in row)
    result = [[int(2*x) for x in row[H:]] for row in rows]
    assert mul(a, result) == [[2*v for v in row] for row in b]
    return result


def algebra():
    cs, ds = [], []
    for l in range(2, 8):
        v = op(lambda i, j: ((1 if l <= 4 else -1) *
                             (-1 if j in (0, l) else 1) * ((i-j) % H == l)))
        a = op(lambda i, j: (i == j)-v[i][j])
        b = op(lambda i, j: ((i-j) % H == 1)+v[i][j])
        if l <= 4:
            cs.append(dbl_solve(b, a))
        else:
            ds.append(dbl_solve(a, b))
    for left, right in ((ds, cs), (cs, ds)):
        gens = [mul(g, h) for g in left for h in right]
        prod = [op(lambda i, j: int(i == j))]
        rows = [sum(prod[0], [])]
        for _ in range(3):
            prod = [mul(g, a) for g in gens for a in prod]
            rows.extend(sum(m, []) for m in prod)
        assert len(rows) == 820
        assert rank(rows, 103) == H*H
    print("Both algebra dimensions 289, all 820 words each, rational solves and modulus 103")


def test_blocks(a, b):
    l = len(a)
    n = H*2*l
    eye = op(lambda i, j: int(i == j), l)

    def entry(i, j):
        row, j1 = divmod(i, H*l)
        col, j2 = divmod(j, H*l)
        r, y = divmod(j1, l)
        c, x = divmod(j2, l)
        # Rebuild from logical words, then remove the factor P^13.
        s = ((0, 0, 0), (0, 1, 1))[col]
        t = ((1, 1, 0), (1, 0, 1))[row]
        shift = (r-c) % H
        assert s[0] == 0 and t[0] == 1 and sum(u ^ v for u, v in zip(s, t)) == 2
        v = s[shift]-t[shift] if shift < 3 else 0
        return v * (eye if row == 0 else (a, b)[col])[y][x]
    assert rank(a) == rank(b) == l
    obs = rank(op(entry, n))
    assert obs >= n-2*l
    return obs


if __name__ == "__main__":
    algebra()
    rng = Random(1001)
    for l in (1, 2, 4, 8):
        qs = [op(lambda i, j: int(i == j) if i >= j else rng.randint(-2, 2), l)
              for _ in range(2)]
        assert test_blocks(*qs) == (2*H-1)*l
    # The zero-sum space, in the basis e_i-e_16. The bound is tight.
    eye = op(lambda i, j: int(i == j), H-1)
    shift = op(lambda i, j: int(i == j)+((i-j) % H == 2)-(i == 1), H-1)
    val = test_blocks(eye, shift)
    assert val == (2*H-2)*(H-1)
    print(f"Four triangular pairs checked, extremal rank {val} of {2*H*(H-1)}")
