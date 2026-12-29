"""Finite controls for the two observation maps and the affine-piece bound."""
from collections import Counter
from itertools import combinations, product

BITS = 0, 1
LABELS = tuple(product(BITS, repeat=6))


def report(letter):
    b, u, v, w, s, t = letter
    return b, u, v, w, b * u + s, b * v, b * w + t


def switch(side, letter):
    b, _, v, _, s, t = letter
    return t ^ (b & (s if side else v))


def recode(side, letter):
    """The physical letter changes its last bit to the reported segment flag, or back."""
    return (*letter[:-1], switch(side, letter))


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def test_gaps():
    tests = 0
    for side, bit in product(BITS, repeat=2):
        # Cheap to coupled uses v=0,s=1. The opposite uses v=1,s=0.
        v, s = side, 1 - side
        want = bit, 0, v, 0, s, 0
        price = 2 * bit - 1, -1, 2 * v - 1, -1, 2 * s - 1, 0, -1
        best = dot(price, report(want))
        for letter in LABELS:
            b0, _, v0, _, s0, t0 = letter
            miss = (b0, v0, s0, t0) != (bit, v, s, 0)
            assert best - dot(price, report(letter)) >= int(miss)
            tests += 1
    print("local signed gap checks", tests)


def path(side, letters):
    q = 0
    for letter in letters:
        phys = recode(side, letter)
        q0, q = q, q ^ phys[-1]
        yield q0, phys, q


def test_squares():
    count = 0
    for n in range(1, 6):
        gram = Counter()
        for word in product(BITS, repeat=2*n):
            pairs = tuple(zip(word[::2], word[1::2], strict=True))
            bits = [z for x, y in pairs for z in (x, y, y, x)]
            triples = [1] + [(-1)**z for x, y in pairs for z in (x, y, x ^ y)]
            for i, a in enumerate(triples):
                for j, b in enumerate(triples):
                    gram[i, j] += a*b
            for side in BITS:
                letters = [(z, 0, side, 0, 1-side, 0) for z in bits]
                old = list(path(side, letters))
                new = list(path(1-side, letters))
                assert all(q == 0 and r == 0 for q, _, r in old)
                for i, (x, y) in enumerate(pairs):
                    assert new[4*i+1][-1] == x ^ y
                    assert new[4*i+3][-1] == 0
                count += 1
        assert all(z == (4**n if i == j else 0) for (i, j), z in gram.items())
    print("directional words and Gram tests", count)


def rank(rows):
    """Integer elimination, with no rounding or reduction modulo primes."""
    basis = {}
    for row in rows:
        for i, r in sorted(basis.items()):
            if row[i]:
                row = tuple(x*r[i] - y*row[i] for x, y in zip(row, r, strict=True))
        if any(row):
            basis[next(i for i, x in enumerate(row) if x)] = row
    return len(basis)


def test_piece_capacity(n):
    # A single affine formula exists on the subset iff adjoining the products
    # preserves the rank of the augmented input matrix.
    rows = [(1, *p, *(x*y for x, y in zip(p[::2], p[1::2], strict=True)))
            for p in product((-1, 1), repeat=2*n)]
    def fits(subset):
        return rank(subset) == rank(r[:-n] for r in subset)
    full = [r for r in rows if all(min(r[2*i+1:2*i+3]) < 0 for i in range(n))]
    assert len(full) == 3**n and fits(full)
    count = 0
    for subset in combinations(rows, 3**n + 1):
        assert not fits(subset)
        count += 1
    print("pairs, tight capacity, larger subsets excluded", n, len(full), count)


if __name__ == "__main__":
    test_gaps()
    test_squares()
    test_piece_capacity(1)
    test_piece_capacity(2)
