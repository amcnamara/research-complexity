"""Exact small checks for the two-pair comparisons in pairs.md."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product


def examples(r):
    m = 3*r - 1
    # A separate two-bit direction space per plane plus affinely independent origins.
    planes = [{(0 if j == 0 else (1 << (2*r+j-1))) ^ (u << (2*j))
               for u in range(4)} for j in range(r)]
    support = set().union(*planes)
    pairs = Counter()
    for i, j in combinations(support, 2):
        pairs[i ^ j] += 1
    assert Counter(pairs.values()) == Counter({1: 16*r*(r-1)//2, 2: 3*r})
    assert len(support) == 4*r
    # Exactly two positives need the separating hyperplanes.
    for d, number in pairs.items():
        if number != 2:
            continue
        owner, = (j for j, h in enumerate(planes) if {x ^ d for x in h} == h)
        others = support - planes[owner]
        for x in planes[owner]:
            # Choose the nonconstant affine functional which reads one on x,x+d.
            coeff = next(a << (2*owner) for a in range(1, 4)
                         if ((a << (2*owner)) & d).bit_count() % 2 == 0)
            offset = 1 ^ ((coeff & x).bit_count() % 2)
            constant = offset if owner == 0 else 0
            for j in range(1, r):
                if (offset if j == owner else 0) != constant:
                    coeff ^= 1 << (2*r+j-1)

            def member(y):
                return constant ^ ((y & coeff).bit_count() % 2)

            assert (d & coeff).bit_count() % 2 == 0
            assert {i for i in support if member(i)} == {x, x ^ d}
            assert not any(member(i) for i in others)
            assert coeff < 1 << m
    # Closest mixture by spanning one plane and a fifth point.
    hits = Counter()
    for face in planes:
        for y in support - face:
            span = face | {x ^ min(face) ^ y for x in face}
            assert len(span) == 8 and len(span & support) == 5
            hits.update(span)
    assert len({hits[i] for i in support}) == 1
    assert Fraction(sum(hits[i] for i in support), hits.total()) == Fraction(5, 8)
    return 3*r


def five_bits():
    s = {0, 1, 2, 3, 16, 20, 24, 28}
    checks = 0
    for d in range(1, 32):
        def pi(x):
            return min(x, x ^ d)

        image = Counter(pi(i) for i in s)
        mixture = Counter()
        for h in (s & set(range(16)), s - set(range(16))):
            q = {pi(i) for i in h}
            if len(q) == 2:
                u, v = q
                b = next(pi(x) for x in range(32) if pi(x) not in q)
                q |= {b, b ^ u ^ v}
            assert len(q) == 4
            assert all(a ^ b ^ c in q for a, b, c in product(q, repeat=3))
            mixture.update(q)
        assert Fraction(sum(abs(image[i]-mixture[i]) for i in image.keys() | mixture.keys()), 16) <= Fraction(1, 4)
        checks += 1
    return checks


if __name__ == "__main__":
    print("directions with two positive pairs:", sum(examples(r) for r in range(2, 20)))
    print("proper one-direction projections on five bits:", five_bits())
