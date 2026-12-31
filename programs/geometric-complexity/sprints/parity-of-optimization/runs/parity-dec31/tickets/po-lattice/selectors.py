"""Incidence, unit-gap and multiplicity checks for specified selector faces only."""

from collections import Counter
from itertools import combinations, product

from replay import det, rank


def slot_word(i, b):
    """Label of the prescribed vertex, with explicit product coordinates."""
    ones = tuple(t for t, bit in enumerate(b) if bit)
    out = Counter({("selector", i): 1})
    out.update(("tag", t) for t in ones)
    out.update(("cross", i, t) for t in ones)
    out.update(("product", a, b) for a, b in combinations(ones, 2))
    return out


def patch(bs):
    """Check all competitors' signed gaps at these specific small test prices."""
    m = len(bs[0])
    slots = range(len(bs))
    for x in product((0, 1), repeat=m):
        for subset in product((0, 1), repeat=len(bs)):
            r = sum(subset)
            dist = sum(sum(a != b for a, b in zip(x, bs[i], strict=True))
                       for i in slots if subset[i])
            score = sum(1 - sum(bs[i]) +
                        sum((2*t - 1)*z for t, z in zip(bs[i], x, strict=True))
                        for i in slots if subset[i]) - r*(r - 1)
            assert 1 - score == (r - 1)**2 + dist
            assert (score == 1) == (r == 1 and dist == 0)

    # Read just the prescribed exposed factors, without generating the hull.
    doubled = Counter({("cross", j, a): m - 1 for j in slots
                       for a in range(m) if bs[j][a]})
    assert all(t % 2 == 0 for t in doubled.values())
    for i in slots:
        b = bs[i]
        face = Counter({("selector", i): 1})
        for a, v in enumerate(b):
            assert v*(2*v-1) - (1-v)*(2*v-1) == 1
            face["tag", a] += v
            face["cross", i, a] += v
        for a, c in combinations(range(m), 2):
            for u, v in product((0, 1), repeat=2):
                loss = (b[a]-u)*(2*b[a]-1) + (b[c]-v)*(2*b[c]-1)
                assert loss == int(b[a] != u) + int(b[c] != v)
            face["cross", i, a] += b[a]
            face["cross", i, c] += b[c]
            face["product", a, c] += b[a]*b[c]
        for j in slots:
            if i != j:
                for a in range(m):
                    face["cross", j, a] += (m-1)*bs[j][a]
        assert face == doubled + slot_word(i, b)


def identity(labels, row_words, axes):
    rows, seen = [], set()
    for i, r in enumerate(labels):
        words = row_words(r)
        seen.update((j, b) for j, b in enumerate(words))
        row = 0
        for j, c in enumerate(labels):
            # Differences against the zero-th slot cancel all common translations.
            cols = axes(c)
            vol = abs(det([[int(t == u)*words[t+1][a] for t in range(len(cols))]
                           for u, a in enumerate(cols)]))
            assert vol == int(i == j)
            row |= vol << j
        rows.append(row)
    assert rank(rows) == len(labels)
    return len(seen)


def tables(k):
    m = 3
    idx = list(product(range(m), repeat=k))
    units = [tuple(int(t == a) for t in range(m)) for a in range(m)]
    assert identity(idx, lambda r: [(0,)*m] + [units[a] for a in r],
                    lambda c: c) == 1 + m*k
    bits = list(product((0, 1), repeat=k))
    count = identity(bits,
                     lambda r: [tuple(t == a for a in r for t in (0, 1)) + (0,)]*(k+1),
                     lambda c: [2*t + a for t, a in enumerate(c)])
    assert count == (k+1)*2**k
    print(f"k={k} independent rank={m**k}, disjoint rank={2**k}, words={count}")


def fault():
    # Exact second price in the cone of the same actual face.
    for r in range(9):
        for a, b in product((0, 1), repeat=2):
            value = 2*r + 2*r*a - r*b + 2*b - 2*a*b - 5*r*(r-1)
            assert value <= 4
            assert (value == 4) == (r == 1 and a == 1 and b == 0)
    # Second tag turns on in its single segment and stays off in every pair.
    assert -1 + 2 > 0
    for a, b in product((0, 1), repeat=2):
        score = 2*a - b - 2*a*b
        assert score <= 2 and (score == 2) == (a == 1 and b == 0)
    print("alternate price has true support 4 and test support odd")


if __name__ == "__main__":
    words = list(product((0, 1), repeat=3))
    for assignment in product(words, repeat=3):
        patch(assignment)
    print("512 simultaneous prescriptions passed for k=2, m=3")
    for size in (2, 4):
        tables(size)
    fault()
