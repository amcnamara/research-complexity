"""Exact dual and incidence checks for PaidCells. Prices use integer units."""
from itertools import product
from fractions import Fraction as Q
from math import prod
from random import Random


def scalar_cases():
    count = 0
    for a, b, q, side, e in product((0, 1), (0, 1), (0, 1), (0, 1), (-1, 0, 1)):
        fixed, other = (a, b) if side == 0 else (b, a)
        mismatch = int(fixed != q)
        slope = mismatch*(1-2*q)*other
        assert slope == (fixed-q)*other
        for t in (0, 1, 3, 4):
            z = 0 if not mismatch else 2+e*slope
            assert z*t+z*(4-t) == 4*(2*mismatch+e*(fixed-q)*other)
            assert (z > 0) == bool(mismatch)
            count += 1
    return count


def mean_payments():
    cases = 0
    for m in (1, 2, 3, 4):
        words = list(product((0, 1), repeat=m))
        for side, q in product((0, 1), words):
            total = responsive = 0
            for x, y in product(words, repeat=2):
                for i, j in product(range(m), repeat=2):
                    fixed, other, z = (x[i], y[j], q[i]) if side == 0 else (y[j], x[i], q[j])
                    total += int(fixed != z)
                    responsive += int(fixed != z)*other
            assert 2*responsive == total
            assert 2*total == m*m*len(words)**2
            cases += 1
    return cases


def fractional():
    # Four selectors, each with four joint block tables. Equal block
    # marginals are enforced. Each four-cycle has odd total parity
    # around it, so there is no joint word distribution.
    rng = Random(191502)
    p = m = 4
    d = m*m
    scale = 2*d*(p+1)
    cases = strict = 0
    for trial in range(512):
        theta = [[rng.randrange(-1, 2) for _ in range(m)] for _ in range(m)]
        out = dual = 0
        for label in range(p):
            w = 4*(label+1)
            side = rng.randrange(2)
            q = [rng.randrange(2) for _ in range(m)]
            grid = {}
            for i, j in product(range(2), repeat=2):
                for a, b in product(range(2), repeat=2):
                    # Each block is either 00 or 11 with equal weight.
                    count = w//2 if a ^ b == (i & j) else 0
                    for r, s in product((2*i, 2*i+1), (2*j, 2*j+1)):
                        grid[r, s, a, b] = count
            # Left and right block probabilities for both possible values.
            for i, j, a in product(range(m), range(m), range(2)):
                assert sum(grid[i, j, a, b] for b in (0, 1)) == w//2
                assert sum(grid[i, j, b, a] for b in (0, 1)) == w//2
            out += scale*m*w//2
            for i, j in product(range(m), repeat=2):
                mixed = grid[i, j, 1, 1] - q[i if side == 0 else j]*(w//2)
                out += theta[i][j]*mixed
                for a, b in product((0, 1), repeat=2):
                    z = q[i if side == 0 else j]
                    fixed, other = (a, b) if side == 0 else (b, a)
                    mismatch = int(fixed != z)
                    price = mismatch*(scale//m + theta[i][j]*(1-2*z)*other)
                    assert (price > 0) == bool(mismatch)
                    value = grid[i, j, a, b]
                    t = rng.randrange(value+1)
                    dual += price*t + price*(value-t)
                    strict += int(price > 0)
        assert out == dual
        # Guard bound for all raw terms, with repeated entries allowed.
        lam = rng.randrange(16)
        primal = lam*scale
        dual = 0
        for row in theta:
            for value in row:
                for j in range(p+1):
                    y = rng.randrange(lam+1)
                    c = value if j == 0 else -value*rng.randrange(2)
                    primal += c*y
                    dual += (2+c)*y + 2*(lam-y)
        assert primal == dual and dual >= lam*scale//2
        cases += 1
    return cases, strict


def survival():
    # Project each of two independent 2-by-2 masks onto both axes.
    # Count products of survival probabilities with no assumptions
    # about which entries of the masks are positive.
    observations = list(product((0, 1), repeat=2))
    cells = list(product((0, 1), repeat=2))
    masks = [[w for i, w in enumerate(cells) if x >> i & 1] for x in range(16)]
    count = 0
    for profile in product(masks, repeat=2):
        t = [sum(Q(len({w[side] for w in mask}), 2) for side in (0, 1))
             for mask in profile]
        good = sum(all(all(w[side] != bit for w in mask)
                       for mask, (side, bit) in zip(profile, test))
                   for test in product(observations, repeat=2))
        assert Q(good, 16) == prod(1-u/2 for u in t)
        assert Q(good, 16)*sum(t) <= Q(3, 4)
        count += 1
    return count


if __name__ == "__main__":
    print("cell and split checks", scalar_cases())
    print("side and word mean checks", mean_payments())
    print("fractional and guard tests, positive cells", *fractional())
    print("projection pairs", survival())
