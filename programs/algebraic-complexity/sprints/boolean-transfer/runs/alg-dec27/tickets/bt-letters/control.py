"""The supervisor's disjoint-pair control, tested independently."""

from itertools import combinations, product
from random import Random

from products import check, fold, image, oriented, parity, prefix


def assign(q, columns):
    assert q >= 4 and not (q & (q-1))
    assert 0 not in columns and len(set(columns)) == len(columns)
    used = [set() for _ in range(4)]
    answer = {}
    for j, c in enumerate(columns):
        t = j % 4
        assert len(used[t]) < q//2
        a = next(v for v in range(q) if v not in used[t] and v ^ c not in used[t])
        used[t].update((a, a ^ c))
        answer[c] = (t, a)
    return answer


def entry(u, h, c, pairing):
    t, a = pairing[c]
    return parity(u & c) * (1-2*parity(u & a)) * (1-2*parity(h & t))


def gram(q, columns):
    pairs = assign(q, columns)
    # Pack the positive and negative parts into two bit sets per column.
    packed = []
    for c in columns:
        pos = neg = 0
        for u, h in product(range(q), range(4)):
            v = entry(u, h, c, pairs)
            pos = (pos << 1) | (v == 1)
            neg = (neg << 1) | (v == -1)
        assert not (pos & neg) and (pos | neg).bit_count() == 2*q
        packed.append((pos, neg))
    for (a, b), (c, d) in combinations(packed, 2):
        assert (a & c).bit_count() + (b & d).bit_count() == (
            (a & d).bit_count() + (b & c).bit_count())


def full(q, cols):
    n = len(cols)
    words = range(1 << n)
    bits = [[(x >> j) & 1 for x in words] for j in range(n)]
    terms = []
    masks = {}
    for c in sorted(set(cols)):
        group = [z for a, z in zip(cols, bits) if a == c]
        if c:
            masks[c] = prefix(terms, group, 2*q)
        else:
            for z in group:
                oriented(terms, z, 2*q)
    if q >= 4:
        pairs = assign(q, list(masks))
        for u, h in product(range(q), range(4)):
            z = [sum(entry(u, h, c, pairs)*v[x] for c, v in masks.items()) for x in words]
            assert all((v % 2) == parity(u & image(cols, x)) for x, v in enumerate(z))
            fold(terms, z, 1, True)
    assert len(terms) <= 4*n+8*q*max(0, len(masks)-1).bit_length()
    count = check(terms, n, lambda x, y: 2*q*((x ^ y).bit_count()-bool(image(cols, x ^ y))))
    print(f"q={q} N={n} distinct={len(masks)} terms={len(terms)} pairs={count}")


def joint():
    # No two column tuples agree, but every individual letter repeats its columns.
    cols = list(product((1, 2, 3), repeat=3))
    assert len(cols) == len(set(cols)) == 27
    assert all(len(set(row)) == 3 for row in zip(*cols))
    # Directly signing a single copy of each character can already fail
    # at two coordinates when the number of shared incidences is odd.
    a, b = (1, 1, 1), (2, 1, 1)
    both = sum(parity(u & i) * parity(u & j) for i, j in zip(a, b) for u in range(4))
    assert both == 5
    assert all(sum(signs) for signs in product((-1, 1), repeat=both))
    print("27 distinct triples, no common merge, 5 shared incidences in the two-column test")


if __name__ == "__main__":
    rng = Random(103)
    for d in range(2, 10):
        q = 1 << d
        cols = list(range(1, q))
        gram(q, cols)
        rng.shuffle(cols)
        gram(q, cols)
    print("16 exact Gram identities up to 512 symbols")
    full(1, [0, 0, 0])
    full(2, [1, 1, 0, 1, 1])
    full(4, [1, 1, 2, 3, 1, 0])
    full(8, [7, 3, 2, 1, 6, 5, 4])
    full(32, [25, 25, 13, 6, 27, 0])
    joint()
