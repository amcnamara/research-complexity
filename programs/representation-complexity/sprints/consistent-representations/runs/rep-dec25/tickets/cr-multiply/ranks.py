"""Exact row, column, scale and rank checks on three interleaved blocks."""
from fractions import Fraction
from itertools import product
from math import prod
from random import Random

from block import data, L


def g(z):
    return 1+8*z*(z-1)


def x(word):
    return L*sum(d*8**i for i, d in enumerate(data(word)[0]))


def pairs(mask):
    # Choose disjoint crossing pairs of core bits, in either orientation.
    edges = list(product(range(2), range(2, 4)))
    marked = set()
    chosen = []
    for i, (u, v) in enumerate(edges):
        if (mask >> u ^ mask >> v) & 1 and not marked.intersection((u, v)):
            chosen.append(i)
            marked.update((u, v))
    assert chosen
    vals = []
    for bits in product(range(2), repeat=len(chosen)):
        word = sum(b*((1 << edges[i][0])+(1 << edges[i][1]))
                   for b, i in zip(bits, chosen))
        for i, (u, v) in enumerate(edges):
            if i not in chosen:
                word |= (word >> v & 1) << (4+i)
                word |= (word >> u & 1) << (8+i)
        row, col = word & mask, word & ~mask
        assert x(row) == -x(col)
        vals.append((x(row), row, col))
    assert len(set(t for t, _, _ in vals)) == len(vals)
    return sorted(vals)


def value(row, col):
    return prod(g(x(a | b)) for a, b in zip(row, col))


def nonsingular(matrix):
    m = [list(map(Fraction, row)) for row in matrix]
    for i in range(len(m)):
        # Leading pivots are nonzero for the Kronecker minors here.
        assert m[i][i]
        for j in range(i+1, len(m)):
            q = m[j][i]/m[i][i]
            for l in range(i, len(m)):
                m[j][l] -= q*m[i][l]


def test(masks):
    grid = [pairs(mask) for mask in masks]
    minor = list(product(*(part[:2] for part in grid)))
    nonsingular([[value([r for _, r, _ in row], [c for _, _, c in col])
                  for col in minor] for row in minor])
    rows = probes = 0
    for sample in product(*grid):
        rows += 1
        ts, row, _ = zip(*sample)
        for j, part in enumerate(grid):
            col = [s[0][2] for s in grid]
            scale = prod(g(x(row[i] | col[i])) for i in range(len(grid)) if i != j)
            # Work with the square of the auxiliary variable.
            w2 = scale-1
            assert w2 >= 0
            for z, _, target in part:
                col[j] = target
                assert value(row, col) == (1+w2)*g(ts[j]-z)
                assert (1+w2)*g(Fraction(1, 2)) < 0
                probes += 1
    return rows, probes


def main():
    rng = Random(100019)
    masks = [(1, 2, 4), (3, 12, 5), (6, 9, 10)]
    masks += [tuple(16*rng.randrange(256)+rng.randrange(1, 15) for _ in range(3))
              for _ in range(64)]
    counts = [test(m) for m in masks]
    print("cuts and invertible minors", len(counts), "row tuples", sum(a for a, _ in counts),
          "column and forbidden-value checks", sum(b for _, b in counts))


if __name__ == "__main__":
    main()
