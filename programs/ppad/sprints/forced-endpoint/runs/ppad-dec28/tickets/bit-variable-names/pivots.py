"""Exercise sparse substitutions, legal name differences, and mixed pivots."""
from itertools import product
from random import Random
from fields import pool

ELL = 18
NAME = 3*ELL
WIDTH = NAME+7
RAW = (1 << NAME)-1
N = 1 << 9


def triple(u, v, w):
    return ((u ^ (N+1)) << (2*ELL)) | ((v ^ (N+2)) << ELL) | (w ^ (N+3))


def span(vectors):
    s = {0}
    for x in vectors:
        s |= {y ^ x for y in s}
    return s


def combinations(equations):
    s = {tuple(0 for _ in equations[0])}
    for eq in equations:
        s |= {tuple(a ^ b for a, b in zip(x, eq)) for x in s}
    return s


def column(equations, i, change):
    return sum(((eq[i] & change).bit_count() % 2) << j
               for j, eq in enumerate(equations))


def apply(equations, word):
    value = 0
    for i, v in enumerate(word):
        value ^= column(equations, i, v)
    return value


def check(rng, names, differences, size, sparse, truth):
    count = 3*size+5
    records = range(count)
    # Mix sparse masks, arbitrary truth columns, and dense name-only masks.
    eqs = []
    for j in range(size):
        eq = [0]*count
        if j < sparse:
            for i in rng.sample(records, rng.randint(1, size)):
                eq[i] = rng.randrange(1, 1 << WIDTH)
        elif j < sparse+truth:
            eq = [rng.getrandbits(WIDTH) for _ in records]
        else:
            eq = [rng.getrandbits(NAME) for _ in records]
        eqs.append(eq)
    if size >= 3:
        eqs[0] = [x ^ y for x, y in zip(eqs[0], eqs[-1])]

    def row():
        return triple(*rng.choices(names, k=3)) | (rng.getrandbits(7) << NAME)

    witness = [row() for _ in records]
    target = apply(eqs, witness)
    active = set(records)-{0}
    masks = combinations(eqs)
    iterations = 0
    while True:
        sets = [{i for i in active if eq[i] & RAW} for eq in masks]
        selected = next((s for s in sets if 0 < len(s) <= size), None)
        if selected is None:
            break
        active -= selected
        iterations += 1
    assert iterations <= size and count-1-len(active) <= size**2
    cols = {(i, j): column(eqs, i, 1 << j) for i in active for j in range(WIDTH)}
    full = span(cols.values())
    chosen = []
    image = {0}
    for (i, j), c in cols.items():
        if j >= NAME and c not in image:
            chosen.append((i, 1 << j))
            image |= {y ^ c for y in image}
    truth_count = len(chosen)
    used = set()
    while image != full:
        i, change, c = next((i, d, c) for i in active-used for d in differences
                            if (c := column(eqs, i, d)) not in image)
        used.add(i)
        chosen.append((i, change))
        image |= {y ^ c for y in image}
    assert len(chosen) <= size
    baseline = [row() if i in active else w for i, w in enumerate(witness)]
    for i in used:
        baseline[i] = (baseline[i] & ~RAW) | triple(0, 0, 0)
    achieved = set()
    for flips in product((0, 1), repeat=len(chosen)):
        out = baseline.copy()
        for bit, (i, change) in zip(flips, chosen):
            if bit:
                out[i] ^= change
        for i in used:
            labels = [((out[i] >> (ELL*j)) % (1 << ELL)) for j in (2, 1, 0)]
            assert len(set(labels)) == 3
            assert all((x ^ (N+j)) in names for j, x in enumerate(labels, 1))
        achieved.add(apply(eqs, out))
    assert len(achieved) == len(full) == 1 << len(chosen)
    assert target in achieved
    return iterations, truth_count, len(used), len(achieved)


def main():
    rng = Random(20261228)
    names = sorted(set().union(*pool()))
    differences = [x << (j*ELL) for j in range(3) for x in names if x]
    totals = [0]*4
    cases = 0
    for size in range(1, 6):
        for sparse in range(size+1):
            for truth in range(size-sparse+1):
                for _ in range(12):
                    vals = check(rng, names, differences, size, sparse, truth)
                    totals = [a+b for a, b in zip(totals, vals)]
                    cases += 1
    assert min(totals) > 0
    print("systems, sparse substitutions, truth and name pivots, tested assignments",
          cases, *totals)


if __name__ == "__main__":
    main()
