"""Small exact products in the two memory models and an adaptive decoder."""
from itertools import permutations, product

import numpy as np


def basis(k):
    return tuple(1 << i for i in range(k))


def shear(k, masks):
    # Low t input bits are untouched. Other coordinates collect the payload.
    return tuple(x ^ payload(x, masks) for x in range(2**k))


def payload(x, masks):
    y = 0
    for j, col in enumerate(masks):
        if x >> j & 1:
            y ^= col
    return y


def compose(functions):
    result = list(range(len(functions[0])))
    for f in functions:
        result = [f[x] for x in result]
    return result


def binary_storage():
    k, t = 6, 3
    # Three labels, three bits per label. Contributions are interleaved.
    alphabets = []
    for slot in range(3):
        choices = []
        for label in range(8):
            cols = [(label >> j & 1) << (slot+t) for j in range(t)]
            f = shear(k, cols)
            assert sorted(f) == list(range(2**k))
            choices.append(f)
        alphabets.append(choices)
    seen = set()
    for word in product(range(8), repeat=3):
        f = compose([choices[x] for x, choices in zip(word, alphabets)])
        data = tuple(f[v] >> t for v in basis(k)[:t])
        assert word == tuple(sum((a >> i & 1) << j for j, a in enumerate(data))
                             for i in range(3))
        seen.add(data)
    assert len(seen) == 512
    print("binary words", len(seen))


def permutation_storage():
    # Three disjoint blocks of four points, storing two images per block.
    choices = []
    for i in range(3):
        table = []
        base = 4*i
        for pair in permutations(range(base, base+4), 2):
            f = list(range(12))
            f[base:base+4] = list(pair)+[j for j in range(base, base+4) if j not in pair]
            table.append(f)
        choices.append(table)
    seen = set()
    for fs in product(*choices):
        f = compose(fs)
        seen.add(tuple(f[j] for j in (0, 1, 4, 5, 8, 9)))
    assert len(seen) == 12**3
    print("permutation words", len(seen))


def adaptive():
    # Two adaptive queries on products of all functions on three states.
    fs = list(product(range(3), repeat=3))
    scores = []
    for a, b, c in product(fs, repeat=3):
        f = compose([a, b, c])
        direct = (f[(f[0]+1) % 3] == 1)
        value = sum(int(f[0] == i) * int(f[(i+1) % 3] == 1) for i in range(3))
        assert value == direct
        scores.append(value)
    # Middle split of one common table.
    B = np.array(scores).reshape((27, 27, 27)).transpose((1, 0, 2)).reshape(27, -1)
    print("adaptive inputs", len(scores), "numerical middle rank", np.linalg.matrix_rank(B))


if __name__ == "__main__":
    binary_storage()
    permutation_storage()
    adaptive()
