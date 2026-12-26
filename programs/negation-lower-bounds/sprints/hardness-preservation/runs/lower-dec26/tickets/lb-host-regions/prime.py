"""Checks for exact alternatives over the prime field in small dimensions."""
from itertools import product, combinations
from collections import Counter
from math import cos, pi, prod
from random import Random


def independent(rows, p):
    pivots = {}
    for raw in rows:
        row = list(raw)
        for i in range(len(row)):
            v = row[i]
            if not v:
                continue
            if i not in pivots:
                pivots[i] = [(x * pow(v, -1, p)) % p for x in row]
                break
            row = [(x - v*y) % p for x, y in zip(row, pivots[i])]
    return len(pivots) == len(rows)


def check_bases(p, groups, marked):
    # Each group is a basis of the same two-dimensional output space.
    assert all(independent(rows, p) for rows in groups)
    all_rows = [r for rows in groups for r in rows]
    d = len(groups)
    chi = lambda v: (1 - marked) + marked*abs(cos(pi*v/p))
    avg = (sum(chi(v)**d for v in range(p))/p)**2
    fourier = sum(prod(chi((x*a + y*b) % p) for a, b in all_rows)
                  for x, y in product(range(p), repeat=2)) / p**2
    assert fourier <= avg + 1e-10
    # Even a target chosen after seeing all marked positions is allowed.
    adaptive = 0
    for mask in product((0, 1), repeat=len(all_rows)):
        rows = [v for v, take in zip(all_rows, mask) if take]
        counts = Counter((sum(bits[j]*a for j, (a, _) in enumerate(rows)) % p,
                          sum(bits[j]*b for j, (_, b) in enumerate(rows)) % p)
                         for bits in product((0, 1), repeat=len(rows)))
        mass = marked**len(rows) * (1 - marked)**(len(all_rows) - len(rows))
        adaptive += mass * max(counts.values()) / 2**len(rows)
    assert adaptive <= fourier + 1e-10
    return adaptive, fourier, avg


def colored():
    # Two independent equations at each of two colors. For a 1/4-bias
    # compare all target pairs using actual product masses.
    rng = Random(83766)
    count = equal = 0
    for p in (3, 5):
        bases = [r for r in combinations(product(range(p), repeat=2), 2)
                 if independent(r, p)]
        for trial in range(16):
            left, right = rng.choices(bases, k=2)
            if not trial:
                left = right = [(1, 0), (0, 1)]
            words = []
            for x, y, z, w in product((0, 1), repeat=4):
                vals = [(x*a+y*b) % p for a, b in left] + [(z*a+w*b) % p for a, b in right]
                words.append((vals, 3**(4-x-y-z-w)))
            for target in product(range(p), repeat=4):
                num = sum(m for v, m in words
                          if (v[0] == target[0] or v[2] == target[2])
                          and (v[1] == target[1] or v[3] == target[3]))
                assert num <= 15**2
                count += 1
                equal += num == 15**2
    return count, equal


if __name__ == "__main__":
    rng = Random(315)
    print("colored systems, equalities:", *colored())
    masks = trials = 0
    for p in (3, 5, 7):
        bases = [r for r in combinations(product(range(p), repeat=2), 2)
                 if independent(r, p)]
        for d, rate in product((1, 2, 3, 4), (1/4, 1/2, 1)):
            for _ in range(3):
                check_bases(p, rng.choices(bases, k=d), rate)
                trials += 1
                masks += 4**d
    print("basis systems, masks:", trials, masks)
