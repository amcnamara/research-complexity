"""Finite checks for i20-mix-closure. Built-in integers, Decimal, NumPy."""
from decimal import Decimal, getcontext
from itertools import product
from math import comb
import numpy as np


def field_product(a, b, k):
    poly = {1: 3, 2: 7, 3: 11}[k]
    ans = 0
    while b:
        if b & 1:
            ans ^= a
        b >>= 1
        a <<= 1
        if a >> k:
            a ^= poly
    return ans


def basis(a, k):
    q = 1 << k
    b = np.zeros((q*q, q*q), dtype=np.int64)
    for x, intercept, h in product(range(q), repeat=3):
        y = field_product(a, x, k) ^ intercept
        b[x*q+y, h*q+intercept] = (-1)**((x & h).bit_count())
    return b


def levels(b, k):
    # Unit pivots over Z/(2^k), descending the remaining even matrix.
    q = 1 << k
    a = b % q
    rank, counts = 0, []
    for _ in range(k):
        while np.any(a & 1):
            row, col = np.argwhere(a & 1)[0]
            a[[0, row]] = a[[row, 0]]
            a[:, [0, col]] = a[:, [col, 0]]
            inv = pow(int(a[0, 0]), -1, q)
            a = (a[1:, 1:] - np.outer(a[1:, 0], a[0, 1:])*inv) % q
            rank += 1
        counts.append(rank)
        a //= 2
        q //= 2
    return counts


def frame(k):
    q = 1 << k
    d = q*q
    b = np.hstack([basis(a, k) for a in range(q)])
    for slopes in range(1, q+1):
        a = b[:, :slopes*d]
        assert np.array_equal(a @ a.T, q*slopes*np.eye(d, dtype=int))
        r = levels(a, k)
        for j in range(k):
            cap = slopes*q*sum(comb(k, i) for i in range(j+1))
            assert r[j] <= cap
            if slopes == 1:
                assert r[j] == cap
        if slopes == 1:
            assert sum(d-n for n in r) == k*d//2
    return q*k


def irrational():
    # Two adjacent Pell approximants, doubling the first one. Their
    # integer determinant has magnitude 2 and both are close to t*(1,sqrt 2).
    getcontext().prec = 120
    rt = Decimal(2).sqrt()
    p, q, count = 1, 1, 0
    for _ in range(16):
        pp, qq = p+2*q, p+q
        det = 2*q*pp-2*p*qq
        assert abs(det) == 2 and 2*q <= qq <= 4*q
        t = [2*q, qq]
        w = [2*p, pp]
        lam = [(pp-qq*rt)/det, (2*q*rt-2*p)/det]
        assert max(map(abs, lam)) <= Decimal(2)/q
        for x, y in product(range(-3, 4), repeat=2):
            target = x + rt*y
            v = [Decimal(a*x+b*y) for a, b in zip(t, w)]
            e = [value-a*target for a, value in zip(t, v)]
            recovered = sum(u*z for u, z in zip(lam, v))
            assert abs(recovered-target) < Decimal("1e-80")
            correction = sum(2*z*r - r*(z-a*recovered) for a, z, r in zip(t, v, e))
            assert abs(sum(z*z for z in v)-correction-sum(a*a for a in t)*target**2
                       ) < Decimal("1e-75")
            count += 1
        p, q = pp, qq
    return count


def two_layers():
    # Every letter of the thirty-symbol control on three sites.
    alphabet = [(x, y, x*y*y, w)
                for x, y, w in product((-1, 1), range(-2, 3), (-1, 0, 1))]
    words = np.asarray(list(product(alphabet, repeat=3)))
    x, y, z, w = (words[:, :, j] for j in range(4))
    b = np.column_stack([basis(0, 1)[:, :2], basis(1, 1)[:, :1]])
    off = b.T @ b - 2*np.eye(3, dtype=int)
    # Scale (8) by q=2 to check every score using integer arithmetic.
    a, c = 16, 2
    matched = 2*(y*w).sum(axis=1)
    cross = -2*a*3 - ((x @ off)*(a*x-c*z) + (y @ off)*(c*y+w)).sum(axis=1)
    def expand(g, h, t, label):
        bg, bh = g @ b.T, h @ b.T
        delta = label-bg
        lhs = (-t*delta**2 + delta*bh).sum(axis=1)
        rhs = (2*t*bg+bh) @ label - t*(label @ label)
        return lhs, rhs
    rng = np.random.default_rng(1249)
    for _ in range(12):
        dx, fx = expand(x, -c*z, a, b @ rng.choice([-1, 1], 3))
        dy, fy = expand(y, w, c, b @ rng.integers(-2, 3, 3))
        assert np.array_equal(matched+dx+dy, cross+fx+fy)
    return len(words)*12


if __name__ == "__main__":
    print("Smith levels", sum(frame(k) for k in range(1, 4)))
    print("irrational corrections", irrational())
    print("two-layer exact scores", two_layers())
