"""Exhaust small pairs of rows, then test one list against several image families."""

from fractions import Fraction
from itertools import combinations, product
from random import Random


def rows(m):
    return [(a, h) for a in range(1, 2**m) for h in range(1, a.bit_count() + 1)]


def value(row, x):
    a, h = row
    t = (a & x).bit_count()
    return t * (2 * h - t)


def determinant(w, v, i, j, k):
    return (w[j] - w[i]) * (v[k] - v[i]) - (v[j] - v[i]) * (w[k] - w[i])


def coverage(m):
    """Each triple certifies a subset of row pairs, recorded by a bitmask."""
    words = range(2**m)
    scores = [[value(row, x) for x in words] for row in rows(m)]
    hits = {triple: 0 for triple in combinations(words, 3)}
    count = 0
    smallest = 1
    for w, v in combinations(scores, 2):
        count += 1
        for i in words:
            assert 4 * sum(w[j] != w[i] for j in words) >= len(words)
            for j in words:
                if w[i] == w[j]:
                    continue
                good = sum(determinant(w, v, i, j, k) != 0 for k in words)
                assert 4 * good >= len(words)
        total = 0
        for t in hits:
            if determinant(w, v, *t):
                hits[t] |= 1 << (count - 1)
                total += 6
        assert 16 * total >= len(words) ** 3
        smallest = min(smallest, Fraction(total, len(words) ** 3))
    print(m, "bits, row pairs, least ordered triple fraction", count, smallest)
    return hits, (1 << count) - 1


def bit(x, i):
    return (x >> i) & 1


def pack(x, indices):
    return sum(bit(x, i) << j for j, i in enumerate(indices))


def maps():
    """Map original words to binary images. Leave fractional images out."""
    for dropped in combinations(range(5), 2):
        kept = [i for i in range(5) if i not in dropped]
        for weights in product(range(4), repeat=3):
            if sum(weights) > 3:
                continue
            image = {}
            for x in range(32):
                y = pack(x, kept)
                if sum(w * bit(y, i) for i, w in enumerate(weights)) == pack(
                    x, dropped
                ):
                    image[x] = y
            yield "register", image
        for pattern in range(4):
            yield (
                "pin",
                {x: pack(x, kept) for x in range(32) if pack(x, dropped) == pattern},
            )
        # Every word survives. Complement all retained bits by one pivot.
        # The pair product for z = pivot is ab - (a+b)z + z.
        yield "flip", {x: pack(x, kept) ^ (7 * bit(x, dropped[0])) for x in range(32)}
        # Average two principal maps differing only at one retained bit.
        # Unequal bits give fractional images, so use only agreeing words.
        one, two = kept[0], dropped[0]
        yield (
            "average",
            {x: pack(x, kept) for x in range(32) if bit(x, one) == bit(x, two)},
        )


def replay(hits, goal):
    seed = Random(9051)
    draws = [tuple(seed.randrange(32) for _ in range(3)) for _ in range(8192)]
    totals = {}
    last = 0
    for tag, image in maps():
        assert set(image.values()) == set(range(8))
        known = 0
        for index, (x, y, z) in enumerate(draws, start=1):
            if x in image and y in image and z in image:
                key = tuple(sorted((image[x], image[y], image[z])))
                known |= hits.get(key, 0)
            if known == goal:
                last = max(last, index)
                break
        assert known == goal
        totals[tag] = totals.get(tag, 0) + 1
    return totals, last


if __name__ == "__main__":
    coverage(2)
    print("tested images and sufficient prefix", replay(*coverage(3)))
    coverage(4)
