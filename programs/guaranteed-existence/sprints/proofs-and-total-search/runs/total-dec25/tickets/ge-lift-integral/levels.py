"""Small exact checks for the count-table law, atom bound and cutoff cost."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, prod
from random import Random


def central(n):
    return F(comb(n, n // 2), 2**n)


def columns():
    # With even r the torus integral in (25) is exactly central(r).
    # Within a group the columns are triangular, in permuted axes.
    rng = Random(814)
    trials = tight = 0
    for j in range(1, 4):
        for r in (2, 4, 6):
            for mix in (False, True):
                for scale in (1, 2):
                    counts = Counter({(0,) * j: 1})
                    for _ in range(r):
                        order = list(range(j))
                        rng.shuffle(order)
                        for i in range(j):
                            v = [0] * j
                            v[order[i]] = scale
                            for t in range(i):
                                v[order[t]] = (
                                    rng.choice([-1, 0, 1]) * scale if mix else 0
                                )
                            more = Counter()
                            for a, h in counts.items():
                                more[a] += h
                                more[tuple(x + y for x, y in zip(a, v))] += h
                            counts = more
                    assert sum(counts.values()) == 2 ** (r * j)
                    largest = F(max(counts.values()), 2 ** (r * j))
                    assert largest <= central(r) ** j
                    if not mix:
                        assert largest == central(r) ** j
                    tight += largest == central(r) ** j
                    trials += 1
    return trials, tight


def window(s, seed):
    # Compare averaging a frozen cutoff over every free-variable set
    # with the actual discrepancy of the intersected event.
    rng = Random(seed)
    m = 1 << s
    masks = [1 << i for i in range(s)]
    word = [tuple(1 - 2 * int(bool(x & j)) for j in masks) for x in range(m)]
    parity = [(-1) ** x.bit_count() for x in range(m)]
    H = []
    influence = 0
    for _ in range(3):
        a = [rng.randrange(-3, 4) for _ in range(s)]
        f = [1 if sum(u * v for u, v in zip(a, z)) >= -2 else -1 for z in word]
        total = 0
        for j, mask in enumerate(masks):
            flips = sum(f[x] != f[x ^ mask] for x in range(m))
            corr = sum(y * z[j] for y, z in zip(f, word))
            assert flips == abs(corr)
            total += flips
        assert total**2 <= s * m * m
        influence += total
        H.append(f)
    active = [int(all(f[x] == 1 for f in H)) for x in range(m)]
    coeff = {(i, j): rng.randrange(-2, 3) for i in range(s) for j in range(i + 1)}
    event = [int(sum(a * z[i] * z[j] for (i, j), a in coeff.items()) > 0) for z in word]
    gap = F(abs(sum(u * v * w for u, v, w in zip(active, event, parity))), m)
    tests = 0
    for u in range(1, s + 1):
        changes = 0
        for cols in combinations(masks, u):
            free = sum(cols)
            totals = Counter()
            sums = Counter()
            for x in range(m):
                totals[x & ~free] += active[x]
                sums[x & ~free] += event[x] * parity[x]
            for key, count in totals.items():
                assert abs(sums[key]) <= comb(u, u // 2)
                changes += 2 * count * ((1 << u) - count)
            tests += 1
        change = F(changes, comb(s, u) * m * (1 << u))
        assert change <= F(u * influence, s * m)
        assert gap <= central(u) + change
    return tests


def tuples(v, b):
    # The exact list on all tuples with the same mass schedule as in
    # the construction. No truncation is needed in these small sizes.
    N = b * v
    m = 4 ** (N - 1)
    rng = Random(N + 37 * b)
    cell = Counter()
    mass = Counter()
    w = 4 * central(v) ** (2 * b)
    mapped = {}
    for c in product(range(v + 1), repeat=2 * b):
        i = 2 * (sum(c[:b]) % 2) + sum(c[b:]) % 2
        size = prod(comb(v, t) for t in c)
        assert F(size, m) <= w
        weight = (
            9 * int(rng.randrange(225) >= 4),
            3 + int(rng.randrange(25) < 4),
            3,
            1,
        )[i]
        cell[i] += size
        mass[c] = size * weight
        mapped[c] = weight
    assert all(cell[i] == m for i in range(4))
    # Recover the same heights by uniformly spreading each tuple weight.
    words = Counter()
    for x in range(4**N):
        c = tuple(((x >> (i * v)) % (1 << v)).bit_count() for i in range(2 * b))
        words[c] += 1
    assert all(mass[c] == z * mapped[c] for c, z in words.items())
    assert sum(mass.values()) > 0
    return len(words), sum(words.values())


if __name__ == "__main__":
    print("Independent-column tests, sharp cases", columns())
    print(
        "Frozen restrictions",
        sum(window(s, 101 * s + j) for s in range(2, 10) for j in range(4)),
    )
    for b, v in ((2, 3), (3, 2), (4, 2)):
        print("Count groups per block", b, "tuples and words", tuples(v, b))
