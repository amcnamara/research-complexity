"""Exact terminal and optional cut checks from signed atoms, not from
the defect equation. The miniature uses n=3 and tests of degree two."""

from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import combinations, permutations, product
from math import comb, lcm, prod

n = 3
delta = Fraction(1, 2**n)


def fall(a, k):
    return prod(a-i for i in range(k))


@cache
def kernel(available, h):
    # Invert the extension counts of one fixed matching at each size.
    weights = {}
    for s in range(min(available, n), -1, -1):
        supersets = sum(comb(available-s, t-s)*fall(n-s, t-s)*w
                        for t, w in weights.items())
        weights[s] = Fraction(1, fall(h, s)) - supersets
    return weights


def distribution(optional):
    h = n if optional else n + delta
    rows = n+1 if optional else 2*n
    flags = [(1,)*rows] if optional else product((0, 1), repeat=rows)
    for mask in flags:
        active = tuple(i for i, bit in enumerate(mask) if bit)
        a = len(active)
        weight = Fraction(1)
        if not optional:
            weight = prod((h-j)/(a-j) for j in range(rows+1) if j != a)/comb(rows, a)
        for size, value in kernel(a, h).items():
            for left, right in product(combinations(active, size), permutations(range(n), size)):
                edges = dict(zip(left, right, strict=True))
                inverse = dict(zip(right, left, strict=True))
                right_on = tuple(int(j in inverse) if optional else 1 for j in range(n))
                word = list(right_on if optional else mask)
                # A missing active port descends in its first slot.
                lcuts = []
                rcuts = []
                for i, bit in enumerate(mask):
                    middle = [int(j < edges.get(i, 0)) for j in range(n-1)]
                    word.extend(middle)
                    lcuts.append([bit, *middle, 0])
                for j, bit in enumerate(right_on):
                    middle = [int(i < inverse.get(j, 0)) for i in range(rows-1)]
                    word.extend(middle)
                    rcuts.append([bit, *middle, 0])
                failures = {}
                for i, j in product(range(rows), range(n)):
                    d = lcuts[i][j] - lcuts[i][j+1]
                    e = rcuts[j][i] - rcuts[j][i+1]
                    assert min(d, e) >= 0
                    if d != e:
                        failures[i, j] = d-e
                yield value * weight, word, failures


def audit(optional):
    atoms = list(distribution(optional))
    denominator = lcm(*(mass.denominator for mass, _, _ in atoms))
    packed = [(int(mass*denominator), word, errors) for mass, word, errors in atoms]
    assert sum(mass for mass, _, _ in packed) == denominator
    rows = n+1 if optional else 2*n
    width = len(packed[0][1])
    checks = 0
    for d in range(3):
        for required in combinations(range(width), d):
            signed = Counter()
            total = 0
            for mass, word, errors in packed:
                if all(word[k] for k in required):
                    total += mass
                    for cell, direction in errors.items():
                        signed[cell] += direction*mass
            assert 0 <= total <= (2 if optional else 1)*denominator
            if optional and required == (0,):
                assert (denominator - total)*n == -denominator
            if not d and not optional:
                assert (1 << n)*sum(signed.values()) == denominator
            for i, j in product(range(rows), range(n)):
                gap = signed[i, j]
                if optional or j != 0:
                    assert gap == 0
                else:
                    assert 0 <= (1 << n)*gap <= total
                checks += 1
    print("optional" if optional else "terminal", "atoms", len(atoms),
          "raw bits", width, "signed cell comparisons", checks)


if __name__ == "__main__":
    audit(False)
    audit(True)
