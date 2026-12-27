"""Finite checks on 4-bit split spaces and adaptive corrected cubes."""
from collections import Counter
from itertools import combinations, product
from math import comb


def spaces():
    planes = {frozenset((0, a, b, a ^ b)) for a, b in combinations(range(1, 16), 2)}
    splits = [(v, w) for v in planes for w in planes if len(v & w) == 1]
    assert len(splits) == 560
    masks = [sum(1 << x for x in v | w) for v, w in splits]
    for size in (2, 3, 4):
        examples = [sum((mask & bad) == 0 for mask in masks)
                    for bad in (sum(1 << x for x in subset)
                                for subset in combinations(range(1, 16), size))]
        assert min(examples) > 0
        print("size", size, "sets", comb(15, size), "min avoiding", min(examples))
    return sorted(splits, key=lambda p: (sorted(p[0]), sorted(p[1])))


def parity(x, mask):
    return (x & mask).bit_count() % 2


def signature(x):
    # The two correcting columns are bit zero of words two and three.
    return parity(x, 0x2141) + 2*parity(x, 0x1482)


def leaf(x):
    a = parity(x, 0x5b79)
    b = parity(x, (0x42b0, 0x0801)[a])
    c = parity(x, (0x2100, 0x45d7, 0x5b79, 0x3312)[2*a+b])
    return 4*a+2*b+c


def shift(data, v, w):
    raw = v | (w << 4)
    correction = signature(raw)
    return data ^ raw ^ ((correction & 1) << 8) ^ ((correction >> 1) << 12)


def words(x):
    return tuple((x >> j) & 15 for j in (0, 4, 8, 12))


def corrected(splits):
    planted = [z | (z << 4) | (a << 8) | (b << 12)
               for z, a, b in product(range(16), repeat=3)]
    for i in (0, 13, 145, 399, 559):
        v_space, w_space = splits[i]
        seen = set()
        cubes = 0
        for x in planted:
            paths = Counter()
            z, _, a, b = words(x)
            bad = {a, b, a ^ 1, b ^ 1}
            avoid = len(bad) == 4 and not ({z ^ u for u in bad} & (v_space | w_space))
            for v, w in product(v_space, w_space):
                y = shift(x, v, w)
                assert signature(y) == signature(x)
                assert y not in seen
                seen.add(y)
                paths[leaf(y)] += 1
                if avoid:
                    assert len(set(words(y))) == (3 if v == w == 0 else 4)
            assert all(count % 2 == 0 for count in paths.values())
            cubes += avoid
        assert len(seen) == 16**4
        print("split", i, "cubes", len(planted), "isolated", cubes, "outputs", len(seen))


if __name__ == "__main__":
    corrected(spaces())
