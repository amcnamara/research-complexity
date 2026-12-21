"""Exact small path and face checks for the fair Markov parity transfer."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product
from math import comb, prod


def parity(word):
    return word.bit_count() % 2


def faces():
    checked = 0
    for bits, size in [(3, 3), (6, 20)]:
        face = [x for x in range(2**bits) if x.bit_count() == bits // 2]
        assert len(face) == size
        for requested in ([0, 1] if bits == 3 else [0]):
            translations = [x for x in range(2**bits) if parity(x ^ face[0]) == requested]
            counts = Counter(t ^ x for t in translations for x in face)
            assert len(counts) == 2**(bits-1)
            assert all(parity(w) == requested and c == size for w, c in counts.items())
            checked += sum(counts.values())
    return checked


def signs(n, rho):
    theta = (1+rho*rho)/2
    mean = rho/theta
    sections = defaultdict(Counter)
    total = Counter()
    rows = 0
    for x in product([-1, 1], repeat=n):
        weight = Q(1, 2)*prod((1+rho*a*b)/2 for a, b in zip(x, x[1:]))
        from_edges = 0
        for kept in product([0, 1], repeat=n-1):
            if any(k and a != b for k, a, b in zip(kept, x, x[1:])):
                continue
            p = rho**sum(kept)*(1-rho)**(n-1-sum(kept))
            from_edges += p/2**(n-sum(kept))
        assert from_edges == weight
        active = [i for i in range(1, n-1, 2) if x[i-1] == x[i+1]]
        report = tuple(0 if i in active else a for i, a in enumerate(x))
        polar = tuple(x[i]*x[i-1] for i in active)
        total[len(active)] += weight
        sections[report][polar] += weight
        rows += 1
    h = (n-1)//2
    assert total == {j: comb(h, j)*theta**j*(1-theta)**(h-j) for j in range(h+1)}
    for report, table in sections.items():
        norm = sum(table.values())
        assert len(table) == 2**report.count(0)
        for z, w in table.items():
            assert w == norm*prod((1+mean*s)/2 for s in z)
    return rows, len(sections)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    print("face translations", faces())
    res = [signs(n, rho) for n in range(1, 9)
           for rho in [Q(1, 73), Q(1, 4), Q(3, 4), Q(81, 82)]]
    print("sign rows and conditional sections", *map(sum, zip(*res)))
