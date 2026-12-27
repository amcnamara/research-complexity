"""Exact controls for a common kernel difference and private inputs."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import prod


def sign(t):
    return 1 - 2 * (t.bit_count() % 2)


def plane():
    # Linear part on four input bits, with three output bits. An offset
    # only permutes the eight independent lookup values.
    delta = 1
    labels = range(8)
    edges = [(i, i ^ delta) for i in range(0, 16, 2)]
    counts = Counter()
    for columns in product(labels, repeat=4):
        def label(i):
            z = 0
            for j, col in enumerate(columns):
                if i >> j & 1:
                    z ^= col
            return z
        profile = tuple(sorted((1 << label(a)) ^ (1 << label(b)) for a, b in edges))
        assert (profile == (0,) * 8) == (columns[0] == 0)
        counts[profile] += 1
    total = sum(counts.values())
    collapse = Fraction(counts[(0,) * 8], total)
    assert collapse == Fraction(1, 8)
    hist = Counter()
    for profile, weight in counts.items():
        for lookup in range(256):
            score = sum(sign(lookup & m) for m in profile)
            hist[score] += weight
    assert sum(hist.values()) == total * 256
    tail = Fraction(sum(v for z, v in hist.items() if abs(z) > 2), total * 256)
    assert tail >= collapse
    print("8 parallel pairs, collapse", collapse, "tail beyond 2", tail)


# Four functions on ten bits. Positions 0 and 1 are shared.
# Each function switches between private coordinates and uses a hub sign.
B = 4
J = range(B)
WORDS = range(1 << (2 + 2 * B))


def masks(j):
    a = 1 << (2 + 2 * j)
    return 1 | a, 1 | (a << 1)


def f(j, x):
    return sign(x & masks(j)[(x >> 1) & 1])


def walsh(j):
    out = {}
    for m in WORDS:
        num = sum(f(j, x) * sign(m & x) for x in WORDS)
        if num:
            out[m] = Fraction(num, len(WORDS))
    assert len(out) == 4
    assert all(m & (3 << (2 + 2 * j)) for m in out)
    return out


def compare():
    chars = [walsh(j) for j in J]
    # The second law fixes parity across one private bit from each term.
    relation = sum(1 << (2 + 2 * j) for j in J)
    laws = [list(WORDS), [x for x in WORDS if sign(x & relation) == 1]]
    expectations = [Fraction(sum(sum(f(j, x) for j in J) ** 4 for x in law), len(law))
                    for law in laws]
    symbolic = [0, 0]
    profile = Counter()
    for word in product(J, repeat=4):
        singles = sum(word.count(j) == 1 for j in J)
        profile[singles] += 1
        for choice in product(*(chars[j].items() for j in word)):
            monomial = 0
            for mask, _ in choice:
                monomial ^= mask
            assert monomial.bit_count() >= singles
            weight = prod(z for _, z in choice)
            symbolic[0] += weight * (monomial == 0)
            symbolic[1] += weight * (monomial in (0, relation))
    assert symbolic == expectations and expectations[0] != expectations[1]
    # One common hidden bit, with all the private inputs copying it.
    copies = [x for x in WORDS if all(((x >> j) ^ x) & 1 == 0 for j in range(2, 10))]
    assert all(sum(f(j, x) for j in J) == B for x in copies)
    assert all(sum(sign(x & (1 << j)) for x in copies) == 0 for j in range(10))
    print("quadruples by singletons", sorted(profile.items()))
    print("fourth moments, uniform and one relation", *expectations)
    print("unbiased marginals with shared copy, tail beyond 1", 1)


if __name__ == "__main__":
    plane()
    compare()
