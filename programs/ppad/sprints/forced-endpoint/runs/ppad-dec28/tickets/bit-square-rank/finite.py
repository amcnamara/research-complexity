"""Finite arithmetic checks for bit-square-rank. No external packages."""

from collections import Counter
from itertools import product
from math import sqrt

# Encode 1, w, w^2 as 1, 2, 3 in F4, addition by XOR.
def mul(a, b):
    return 0 if not a or not b else 1 + (a + b - 2) % 3


def rank4(rows):
    basis = {}
    for row in rows:
        v = list(row)
        for j in range(len(v)):
            a = v[j]
            if not a:
                continue
            if j not in basis:
                basis[j] = [mul(mul(a, a), x) for x in v]
                break
            v = [x ^ mul(a, y) for x, y in zip(v, basis[j])]
    return len(basis)


def lifts():
    """Direct sums, equality of costs and the two opposite patterns."""
    labels = tuple(product(range(2), range(3)))
    cases = Counter()
    for a, b in product(range(3), repeat=2):
        q = ((0, a), (b, 0))
        reached = lambda x, i, y, j: (j - i) % 3 == q[x][y]
        support, opposite = 2, 2
        for u, v in product(range(4), repeat=2):
            base = [[1, u], [v, 1]]
            h = [[base[x][y] if not q[x][y] else 0 for y in range(2)] for x in range(2)]
            r = [[base[x][y] if x == y or q[x][y] else 0 for y in range(2)] for x in range(2)]
            support = min(support, rank4(h))
            opposite = min(opposite, rank4(r))
        assert support == 1 + int(bool(a or b))
        assert opposite == 1 + int(not (a and b))
        # The lift has an off-diagonal edge and is covered by two first labels.
        eye = [[int(x == y) for y, _ in labels] for x, _ in labels]
        assert rank4(eye) == 2
        assert all(eye[i][j] == (i == j) for i, (x, s) in enumerate(labels)
                   for j, (y, t) in enumerate(labels) if reached(x, s, y, t))
        cases[support, opposite, 2] += 1
        for side in (0, 1):
            values = []
            for x, s in labels:
                row = []
                for y, t in labels:
                    free = reached(x, s, y, t) == (side == 0)
                    row.append(1 if (x, s) == (y, t) else
                               (x + 2*y + s + 3*t + 1) % 4 if free else 0)
                values.append(row)
            # Reindex each triple sum independently at the two ends.
            idx = lambda x, s: 3*x + s
            def entry(x, u, y, v, d):
                if (v - u) % 3 != d:
                    return 0
                return values[idx(x, u)][idx(y, v)]
            large = [[entry(x, u, y, v, (t-s) % 3)
                      for y, t in labels for v in range(3)]
                     for x, s in labels for u in range(3)]
            assert rank4(large) == 3 * rank4(values)
            blocks = []
            for f in range(3):
                rows = []
                for x, u in labels:
                    rows.append([mul(values[idx(x, u)][idx(y, v)], 1 + f*(u-v) % 3)
                                 for y, v in labels])
                blocks.append(rows)
            assert sum(map(rank4, blocks)) == rank4(large)
            if side == 1:
                for i, (x, u) in enumerate(labels):
                    for j, (y, v) in enumerate(labels):
                        z = 0
                        for f, block in enumerate(blocks):
                            z ^= mul(block[i][j], 1 + (f*q[x][y]) % 3)
                        assert z == (i == j)
    print("Two-label (support, opposite, lifted opposite) counts", dict(cases))


def directed():
    """Attaining ranks, triangular minors and principal restrictions."""
    words = range(8)
    reach = lambda x, y: (x & ~y).bit_count() % 3 == 0
    h = [[int(x == y or {x, y} == {0, 7}) for y in words] for x in words]
    r = [[int(x.bit_count() == y.bit_count()) for y in words] for x in words]
    assert all((not h[x][y] or reach(x, y)) and
               (not reach(x, y) or r[x][y] == (x == y)) for x in words for y in words)
    assert all(not reach(x, y) for x in range(1, 8) for y in range(1, x))
    chain = (0, 1, 3, 7)
    assert all(reach(x, y) for x in chain for y in chain if x < y)
    assert (rank4(h), rank4(r)) == (7, 4)
    ratios = []
    for mask in range(1, 256):
        chosen = [x for x in words if mask >> x & 1]
        block = [[h[x][y] for y in chosen] for x in chosen]
        # Lower bound by discarding 0 if both extremes present.
        assert rank4(block) == len(chosen) - int({0, 7}.issubset(chosen))
        ratios.append((len(chosen) / rank4(block), chosen))
    assert max(ratios) == (2, [0, 7])
    print("Directed three bits, full ranks", rank4(h), rank4(r), "best", max(ratios))


def masks():
    def rank(m):
        a, b, c, d = m
        return 2 if (a*d - b*c) % 3 else int(any(m))
    z = sqrt(3)/2
    checks = 0
    pairs = list(product(range(4), repeat=2))
    for m in product(range(3), repeat=4):
        if rank(m) != 2:
            continue
        for c in pairs:
            ranks = [rank([a * (b[j//2] == c[j%2]) for j, a in enumerate(m)])
                     for b in pairs]
            assert max(ranks) == 2
            assert sum(z**r for r in ranks) <= (4 + z - 1)**2 + 1e-10
            checks += 1
    print("Masked determinant and rank moments", checks)


def phases():
    # Exact squared norms in the complex cube roots for every quadratic sign
    # on four bits against each of the two-by-two ternary interactions.
    monomials = [m for m in range(16) if m.bit_count() <= 2]
    sign_words = [0]
    for m in monomials:
        bits = sum(1 << x for x in range(16) if x & m == m)
        sign_words += [a ^ bits for a in sign_words]
    n, worst = 0, 0
    for a, b, c, d in product(range(3), repeat=4):
        if (a*d - b*c) % 3 == 0:
            continue
        fibers = [0, 0, 0]
        for x in range(16):
            i, j, u, v = [(x >> k) & 1 for k in range(4)]
            fibers[(i*(a*u+b*v)+j*(c*u+d*v)) % 3] |= 1 << x
        for word in sign_words:
            f, g, h = [s.bit_count() - 2*(s & word).bit_count() for s in fibers]
            norm = f*f + g*g + h*h - f*g - g*h - h*f
            assert norm/256 <= 1 - (1 - sqrt(3)/2)/4
            worst = max(worst, norm)
            n += 1
    print("Mixed correlation checks", n, "largest squared mean", worst, "/ 256")


def offsets():
    # Three disjoint two-product sums. Each bracket takes every ternary value.
    def q(x, y):
        sign = lambda w, i: 1 - 2*((w >> i) & 1)
        return sum(sign(x if i < 8 else y, i) * sign(x, i+1)
                   for i in range(0, 12, 2)) % 3
    z = sum(1 << i for i in (4, 6, 8, 10))
    counts = Counter()
    for x in range(4096):
        y = x ^ z
        reply = q(x, x), q(y, y), q(x, y)
        for i in range(12):
            counts[i, (x >> i) & 1, reply] += 1
    assert len(counts) == 12*2*27
    assert min(counts.values()) > 0
    print("Triple answer classes at one offset with one bit fixed", len(counts),
          "sizes", sorted(set(counts.values())))


if __name__ == "__main__":
    lifts()
    directed()
    masks()
    phases()
    offsets()
