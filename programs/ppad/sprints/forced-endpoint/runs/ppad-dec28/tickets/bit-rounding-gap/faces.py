"""Exact checks for the Boolean versus interval separation on raw pairs."""

from collections import Counter
from itertools import combinations, product
from math import comb


def sign(row):
    return (-1) ** sum(v.bit_count() for v in row)


def incidence(q, r):
    """Relabel each free block so 0 is its unique passing assignment."""
    n = 2*q - 1
    rows = list(product(range(1 << r), repeat=n))
    hits = Counter()
    faces = []
    for active in combinations(range(n), q):
        outside = [i for i in range(n) if i not in active]
        for fixed in product(range(1, 1 << r), repeat=n-q):
            face = []
            for free in product(range(1 << r), repeat=q):
                row = [0] * n
                for i, x in zip(outside, fixed):
                    row[i] = x
                for i, x in zip(active, free):
                    row[i] = x
                face.append(tuple(row))
            assert sum(map(sign, face)) == 0
            hits.update(face)
            faces.append(face)

    red = [x for x in rows if x.count(0) == q]
    assert len(red) == comb(n, q) * (2**r - 1)**(q-1)
    assert len(red) % 2 == 1
    mixed = []
    for x in rows:
        s = x.count(0)
        assert hits[x] == (comb(n-s, q-s) if s <= q else 0)
        if s not in (0, q):
            mixed.append(x)
            # Even multiplicity checks all simultaneous, possibly correlated choices.
            assert hits[x] % 2 == 0
    assert sum(hits[x] for x in red) % 2 == 1
    if len(mixed) <= 8:
        for fill in product((0, 1), repeat=len(mixed)):
            answers = dict(zip(mixed, fill))
            tests = [sum(sign(x) * answers.get(x, int(x.count(0) == q))
                         for x in face) for face in faces]
            assert sum(tests) % 2 == 1 and max(map(abs, tests)) >= 1
    print(f'q={q} r={r}: {len(rows)} rows per restriction, {len(faces)} faces, '
          f'{len(mixed)} free output positions')


def masks():
    """Direct test of the single-pair bound and its use across three blocks."""
    pins = list(product((0, 1), repeat=2))  # index and bit value
    patterns = list(product((0, 1, None), repeat=2))

    def live(pair, pin):
        i, b = pin
        return pair[i] in (None, b) and pair[1-i] is not None

    assert max(sum(live(pair, p) for p in pins) for pair in patterns) == 2
    # q=2, r=1. Require the bound simultaneously for every possible chosen face.
    for cube in product(patterns, repeat=3):
        contribution = 0
        for fixed in product(pins, repeat=3):
            tests = []
            for outside in range(3):
                total = 0
                for free in product((0, 1), repeat=3):
                    if free[outside] != fixed[outside][1]:  # outside must fail
                        continue
                    row = [(b, x) if i == 0 else (x, b) for (i, b), x in zip(fixed, free)]
                    if all(v is None or v == w for pair, block in zip(cube, row)
                           for v, w in zip(pair, block)):
                        total += sign(free)
                assert abs(total) <= 1
                if total:
                    assert all(live(cube[j], fixed[j]) for j in range(3) if j != outside)
                tests.append(abs(total))
            contribution += max(tests)
        assert contribution * 4 <= 64 * comb(3, 2)
    print('729 masks on 64 pinnings with adaptive face choice')


def bounds():
    for k in range(1, 11):
        q = 2**k
        for s in range(1, q):
            assert comb(2*q - 1 - s, q - s) % 2 == 0
        assert comb(2*q - 1, q) % 2 == 1
        for s in range(2*q):
            numerator = 2*q*s - s*s
            assert 0 <= numerator <= q*q
            assert (numerator == 0) == (s == 0)
            assert (numerator == q*q) == (s == q)
    # The same cancellation step can fail for a non-power of two.
    assert comb(5-1, 3-1) % 2 == 0 and comb(5-2, 3-2) % 2 == 1
    for r in (3, 4, 5):
        q = 4**r
        power = (r-2)*q - (2*r+3)
        assert 2**(r*q) > comb(2*q-1, q) * (4*2**r + 4*4**r) * 2**power
        print(f'q={q}, r={r}: ratio > 2^{power}')


if __name__ == '__main__':
    incidence(2, 1)
    incidence(2, 2)
    incidence(4, 1)
    incidence(4, 2)
    masks()
    bounds()
