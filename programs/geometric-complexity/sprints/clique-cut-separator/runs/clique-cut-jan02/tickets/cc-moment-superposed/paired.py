"""Exact row and mass checks. The proposal function receives decoded pairs alone."""
from itertools import combinations
from math import comb
from pathlib import Path
from random import Random
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "cc-moment-joint"))
from overlap import network


def proposal(rows, v, w=None):
    # The diagonal holds the singleton, in units of input mass.
    if w is None:
        return tuple(int(p > 0) for p in rows[v])
    return tuple(int(p+q > rows[i][i]) for i, (p, q) in enumerate(zip(rows[v], rows[w])))


def check(layers, pads, r, k, all_proposals=False):
    n = len(layers[0])
    assert n == len(layers[1])
    R = k//3
    masks = layers[0]+layers[1]
    col = [0]*k
    for i, row in enumerate(masks):
        assert len(row) == R
        for j in row:
            col[j] |= 1 << i
    mat = [[0]*k for _ in range(k)]
    for a, b in combinations(range(k), 2):
        cancel = 1 << ((2*a+5*b) % 100)
        left = (col[a] & col[b]).bit_count()+cancel
        mat[a][b] = mat[b][a] = left-cancel
    for i, row in enumerate(mat):
        s = sum(row)
        assert s % (R-1) == 0
        row[i] = s//(R-1)
        assert row[i] == col[i].bit_count()

    # Enumerate small lists before consulting the witness.
    if all_proposals:
        proposed = {proposal(mat, a) for a in range(k)}
        proposed.update(proposal(mat, a, b) for a, b in combinations(range(k), 2))
    a, b = pads
    outside = [(i, None) for i in range(k) if i not in a | b]
    matched = list(zip(sorted(a-b), sorted(b-a)))
    counts = [0]*(2*n)
    minimum = 512
    positive = 0
    for v, w in outside+matched:
        event = col[v] if w is None else col[v] & col[w]
        if w is not None:
            assert col[v] | col[w] == (1 << (2*n))-1
        support = proposal(mat, v, w)
        actual = [(bits & event).bit_count() for bits in col]
        assert support == tuple(int(t > 0) for t in actual)
        if all_proposals:
            assert support in proposed
        if event:
            positive += 1
            minimum = min(minimum, 512*min(t for t in actual if t)//event.bit_count())
            assert minimum >= 1
        while event:
            bit = event & -event
            counts[bit.bit_length()-1] += 1
            event -= bit
    assert set(counts) == {r}
    # Recover every pair independently by the weights of the split atoms.
    total = [[0]*k for _ in range(k)] if all_proposals else None
    if total is not None:
        for row, count in zip(masks, counts):
            for i, j in combinations(sorted(row), 2):
                total[i][j] += count
        assert all(total[i][j] == r*mat[i][j] for i, j in combinations(range(k), 2))
    return positive, len(matched), minimum, comb(k, 2)


def small():
    k, r = 24, 3
    common = set(range(5))
    # The markers of block j are the first two of its five local labels.
    first = [common | {base, base+1, base+i}
             for base in (5, 10, 15) for i in (2, 3, 4)]
    rng = Random(93)
    tests = {"identical": [], "padding": [(0, 5), (1, 6)],
             "all markers shared": [(7, 12), (8, 17), (14, 19)],
             "split markers": [(6, 11), (10, 15)],
             "padding and partial": [(0, 5), (6, 16), (2, 10), (15, 18)]}
    for label, moves in tests.items():
        image = list(range(k))
        for i, j in moves:
            image[i], image[j] = image[j], image[i]
        rename = lambda row: {image[i] for i in row}
        print(label, check((first, list(map(rename, first))), (common, rename(common)), r, k, True))
    for _ in range(90):
        images = [rng.sample(range(k), k) for _ in range(2)]
        layers = [[{p[i] for i in row} for row in first] for p in images]
        check(layers, [{p[i] for i in common} for p in images], r, k, True)
    print("Independent small relabelings", 90)


def graph_example():
    # Reduced parameters using all states of two triple pairs and nine records.
    r, copies = 85, 2
    R = 2*copies*r
    k = 3*R
    rng = Random(1609)
    pads, laws = [], []
    for bits in ([0, 1], [1, 1]):
        image = rng.sample(range(k), k)
        pad = set(image[3*r*copies:3*r*copies+R-r])
        pads.append(pad)
        laws.append([pad | {image[3*r*j+i] for i in sample}
                     for j in range(copies) for sample in network(bits, [(0, 1)], r)])
    print("Two independent sources", len(laws[0])+len(laws[1]),
          check(laws, pads, r, k))


if __name__ == "__main__":
    print("Positive proposals, paired labels, scaled minimum, observed pairs")
    small()
    graph_example()
