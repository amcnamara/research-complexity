"""Finite controls for binary degree on distinct lists and the coset shift."""
from itertools import combinations, permutations, product
from math import comb
from random import Random


def restriction_rank():
    # Evaluation vectors of every monomial of degree at most three.
    n = 16 * 15 * 14 * 13
    data = [bytearray(n // 8) for _ in range(16)]
    for row, labels in enumerate(permutations(range(16), 4)):
        value = sum(x << (4*j) for j, x in enumerate(labels))
        for i, bits in enumerate(data):
            if value & (1 << i):
                bits[row // 8] |= 1 << (row % 8)
    cols = [int.from_bytes(col, "little") for col in data]
    for omit in (0, n // 64):
        all_rows = ((1 << n) - 1) ^ ((1 << omit) - 1)
        pivots = {}
        for degree in range(4):
            for selected in combinations(cols, degree):
                v = all_rows
                for col in selected:
                    v &= col
                while v.bit_length() in pivots:
                    v ^= pivots[v.bit_length()]
                assert v
                pivots[v.bit_length()] = v
        assert len(pivots) == sum(comb(16, i) for i in range(4))
        equality = all_rows
        for i in range(4):
            equality &= ~(cols[i] ^ cols[4+i])
        assert equality == 0
        print("remaining rows", n-omit, "rank", len(pivots), "degree four equality", 0)


def shifted(x, k, tail, u, v):
    y = list(x)
    fixed = {j for j, _ in tail}
    for j, value in enumerate(x):
        if j not in fixed and (value >> k) == (x[0] >> k):
            y[j] ^= u
    for index, (j, bit) in enumerate(tail):
        if (v >> index) & 1:
            y[j] ^= 1 << bit
    return tuple(y)


def favorable(x, k, tail):
    groups = {}
    for j, bit in tail:
        groups.setdefault(j, []).append(bit)
    if len(set(x)) != len(x):
        return False
    forbidden = set()
    for j, bits in groups.items():
        for flags in product((0, 1), repeat=len(bits)):
            y = x[j] ^ sum(c << b for c, b in zip(flags, bits))
            if y in forbidden or (y >> k) == (x[0] >> k):
                return False
            forbidden.add(y)
    return not any(v in forbidden for j, v in enumerate(x) if j not in groups)


def cubes(w, k, tail, lists):
    m, b = 1 << w, 2*w
    assert k > w and k + len(tail) < b
    possible = [j for j in range(1, m) if all(l != j for l, _ in tail)]
    # Monomial j uses the heavy mask on j, and the designated toggles.
    # Extras use another mask, another tail, or smaller total degree.
    heavy = (1 << k) - 1
    extras = [((heavy ^ 1) | (1 << k), tail), (heavy ^ 1, tail)]
    if tail:
        extras.append((heavy, tail[:-1] + ((tail[-1][0], b-1),)))
    all_sets = [sum(1 << j for j in subset)
                for size in range(len(possible)+1)
                for subset in combinations(possible, size)]
    successes = [0]*len(all_sets)
    total = clean = 0
    for x in lists:
        good = favorable(x, k, tail)
        clean += good
        total += 1
        observed = 0
        expected = sum(1 << j for j in [0]+possible if x[j] >> k == x[0] >> k)
        extra_parity = [0]*len(extras)
        for u in range(1 << k):
            for v in range(1 << len(tail)):
                y = shifted(x, k, tail, u, v)
                assert shifted(y, k, tail, u, v) == x
                if good:
                    assert len(set(y)) == m
                if all(y[j] & (1 << h) for j, h in tail):
                    observed ^= sum(1 << j for j in [0]+possible if y[j] & heavy == heavy)
                for a, (mask, toggles) in enumerate(extras):
                    if y[0] & mask == mask and all(y[j] & (1 << h) for j, h in toggles):
                        extra_parity[a] ^= 1
        assert not any(extra_parity)
        assert observed == expected
        if good:
            for i, subset in enumerate(all_sets):
                successes[i] += (observed & (1 | subset)).bit_count() % 2
    assert 0 < min(successes) < max(successes) == clean
    print("w", w, "k", k, "tail", tail, "lists", total, "shifts", total << (k+len(tail)),
          "coefficients", len(all_sets), "clean", clean, "min clean and odd", min(successes))


if __name__ == "__main__":
    restriction_rank()
    cubes(2, 3, (), product(range(16), repeat=4))
    rng = Random(427)
    for w, k, tail in ((3, 4, ((1, 0),)), (4, 5, ((1, 2), (1, 6))),
                        (4, 5, ((1, 0), (2, 1))), (4, 6, ((2, 6),))):
        sample = (tuple(rng.randrange(1 << (2*w)) for _ in range(1 << w))
                  for _ in range(160))
        cubes(w, k, tail, sample)
