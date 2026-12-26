"""A whole integral list matching the budget tests on the original cube.
The first label fails the quadratic identity on a single four-corner test.
The small list is a feasibility control. Its number of labels is not asymptotic.
"""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb
from random import Random


def B(n):
    return comb(n, n // 2)


def bits(x):
    return x.bit_count()


def partition_words(n):
    cells = [[] for _ in range(4)]
    for x in range(1 << (2 * n)):
        i = 2 * (bits(x >> n) % 2) + bits(x % (1 << n)) % 2
        cells[i].append(x)
    return cells


def rotation(S, n):
    best = None
    mask_counts = 0
    failure = 0
    success = 0
    for g in partition_words(n)[0]:
        d = [bits(g >> n), bits(g % (1 << n))]
        budget = B(d[0]) * B(n - d[0]) * B(d[1]) * B(n - d[1])
        hit = sorted(x for x in S if x ^ g in S)
        assert len(hit) <= budget
        mask_counts += 1
        # One prescribed parity of the negative count on both flipped sides.
        parity = {((bits((x & g) >> n) % 2), bits((x & g) % (1 << n)) % 2) for x in hit}
        assert len(parity) <= 1
        if not hit or min(d) == 0 or max(d) == n:
            continue
        for x, y in product(hit, repeat=2):
            z = (x & ~g) | (y & g)
            w = (y & ~g) | (x & g)
            if z in S and z ^ g in S:
                success += 1
            else:
                failure += 1
                if best is None:
                    best = (g, x, y, z, w)
    assert best is not None
    print(
        "Masks",
        mask_counts,
        "ordered first-corner failures",
        failure,
        "successes",
        success,
    )
    g, x, y, z, w = best
    assert x in S and x ^ g in S and y in S and y ^ g in S
    assert z not in S or z ^ g not in S
    # For all quadratic monomials the sum over the original four points
    # equals the sum over the swapped four. Include fields and the constant.
    masks = [a for a in range(1 << (2 * n)) if bits(a) <= 2]

    def moments(vertices):
        return [sum((-1) ** bits(v & a) for v in vertices) for a in masks]

    assert moments([x, x ^ g, y, y ^ g]) == moments([z, z ^ g, w, w ^ g])
    print("g,x,y,z,w", best, "matched moments", len(masks))
    return best


def layer(group, partners, units, R):
    out = [set() for _ in range(R)]
    for side, counts in ((group, [9] * len(group)), (partners, units)):
        j = 0
        for x, k in zip(side, counts, strict=True):
            for _ in range(k):
                assert x not in out[j]
                out[j].add(x)
                j = (j + 1) % R
    return out


def example():
    n = 6
    m = 4 ** (n - 1)
    cells = partition_words(n)
    klass = [
        x for x in cells[0] if bits(x >> n) % 4 == 0 and bits(x % (1 << n)) % 4 == 0
    ]
    assert len(klass) == 256
    rng = Random(398)
    main = set(rng.sample(klass, 192))
    assert len(main) <= B(n) ** 2
    rotation(main, n)
    rest = [x for x in cells[0] if x not in main]
    rng.shuffle(rest)
    holes = set(rest[:18])
    groups = [rest[18:377], rest[377:718], rest[718:]]
    assert list(map(len, groups)) == [359, 341, 114]
    bucket = []
    for j, group in enumerate(groups):
        heights = [[4] * 162 + [3] * (m - 162), [3] * m, [1] * m][j]
        bucket += layer(group, cells[j + 1], heights, 64)
    W = min(B(d) * B(n - d) for d in range(0, n + 1, 2)) ** 2
    assert W == 144
    assert min(map(len, bucket)) > 0 and max(map(len, bucket)) <= W <= B(n) ** 2
    assert (
        max(map(len, bucket)) < min(B(k) * B(n - k) for k in range(0, n + 1, 2)) * 2**n
    )
    assert max(map(len, bucket)) < min(
        B(k) * B(2 * n - k) for k in range(0, 2 * n + 1, 2)
    )
    mass = Counter({x: 9 for x in main})
    for part in bucket:
        mass.update(part)
    for x in cells[0]:
        assert mass[x] == (0 if x in holes else 9)
    P = {x: v for v, cell in zip((9, 3, 3, 1), cells, strict=True) for x in cell}
    assert sum(P.values()) == sum(mass.values()) == 16 * m
    assert all(mass[x] >= P[x] for cell in cells[1:] for x in cell)
    tv = F(sum(abs(P[x] - mass[x]) for x in P), 2 * 16 * m)
    assert tv == F(162, 16 * m) < F(1, 100)
    weights = [F(9 * len(main), 16 * m)] + [F(len(part), 16 * m) for part in bucket]
    assert sum(weights) == 1
    print("List size", len(weights), "largest bucket", max(map(len, bucket)), "TV", tv)


if __name__ == "__main__":
    example()
