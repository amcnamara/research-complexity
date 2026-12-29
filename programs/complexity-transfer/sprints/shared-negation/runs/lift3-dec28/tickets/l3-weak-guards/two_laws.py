"""Small deterministic controls. No lifting premise or host generator."""
from itertools import product, combinations
from random import Random


def bit(s, a):
    return (s & a).bit_count() % 2


def feasibility(x, y, g, h, coin, demand):
    # Two contracted owner paths. A common edge carries bus, payload.
    # Each terminal has another incidence pinned to zero, omitted here.
    target = 1 << 22
    send = lambda a: 1 << a
    take = lambda a: 1 << (9 + a)
    joint = lambda a: 1 << (18 + a)
    # The fixed coin contributes at the sender's parity equation.
    columns = [target ^ send(0), target ^ send(x+1), take(0), take(y+1)]
    for a in range(8):
        columns.append(send(a+1) ^ joint(2 * coin + bit(a, g)))
    columns.append(take(0) ^ joint(0))
    for a in range(8):
        columns.append(take(a+1) ^ joint(2 * bit(a, h) + 1))
    # Odd total plus equality at every single edge cell.
    basis = {}
    for col in columns:
        while col:
            i = col.bit_length()
            if i not in basis:
                basis[i] = col
                break
            col ^= basis[i]
    z = demand * target
    for i in sorted(basis, reverse=True):
        if z >> (i - 1) & 1:
            z ^= basis[i]
    return z == 0


def direct():
    count = 0
    # Encode eight symbols by (1,s), using cell indices 1 through 8.
    for x, y, g, h in product(range(8), range(8), range(1, 8), range(1, 8)):
        for coin, demand in product(range(2), repeat=2):
            expected = (not demand) or coin == bit(x, g) * bit(y, h)
            assert feasibility(x, y, g, h, coin, demand) == expected
            count += 1
    return count


def cells():
    count = 0
    for n in range(1, 15):
        total = 8 * n
        for a in range(total + 1):
            for b in range(total - a + 1):
                if not 4 * total <= 9 * (a + b) <= 5 * total:
                    continue
                for c in range(total - a - b + 1):
                    if not 4 * total <= 9 * (a + c) <= 5 * total:
                        continue
                    v = a, b, c, total - a - b - c
                    i = v.index(max(v))
                    assert 9 * min(v[i], v[3 - i]) >= 10 * n
                    count += 1
    for x, y in combinations(range(8), 2):
        assert sum(bit(x, g) != bit(y, g) for g in range(1, 8)) == 4
    return count


def simulation():
    rng = Random(48291)
    count = 0
    for n in range(1, 8):
        for _ in range(16):
            rows = list(range(2**n))
            scores = [[rng.randrange(2**n // 2 + 1) for _ in rows] for _ in range(14)]

            def visit(u, v, root):
                nonlocal count
                if not u or not v:
                    return
                if root >= 7:
                    # Unnormalized rectangle discrepancy for inner product.
                    bias = sum(1 - 2 * bit(x, y) for x in u for y in v)
                    assert bias**2 <= 2**n * len(u) * len(v)
                    count += 1
                    return
                a, b = scores[2*root:2*root+2]
                m = sorted(a[x] for x in u)[len(u)//2]
                def side(x):
                    return int(x > m) - int(x < m)
                retries = 0
                for p, q in product(range(-1, 2), repeat=2):
                    l = [x for x in u if side(a[x]) == p]
                    r = [y for y in v if side(b[y]) == q]
                    if p == q and p:
                        retries += len(l) * len(r)
                        visit(l, r, root)
                    else:
                        ans = p >= q
                        assert all((a[x] >= b[y]) == ans for x in l for y in r)
                        visit(l, r, 2*root + 1 + int(ans))
                assert 2*retries <= len(u)*len(v)
            visit(rows, rows, 0)
    return count


def mixture():
    count = 0
    for m in range(1, 8):
        for a, s, p, c in product(range(m + 1), repeat=4):
            if c <= a:
                assert a - (s + p) <= min(max(a-s, 0), a-c+max(c-p, 0))
                count += 1
    return count


if __name__ == "__main__":
    print("direct", direct(), "cells", cells(), "rectangles", simulation(), "mixtures", mixture())
