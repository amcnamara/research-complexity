"""Exact controls for the supervisor's mask observation lemma, u=4, r=2."""
from fractions import Fraction
from itertools import product


def rank(vectors):
    pivots = {}
    for v in vectors:
        row = list(map(Fraction, v))
        for i in range(len(row)):
            a = row[i]
            if not a:
                continue
            if i in pivots:
                row = [x - a * y for x, y in zip(row, pivots[i])]
            else:
                pivots[i] = [x / a for x in row]
                break
    return len(pivots)


def unit(i, j):
    return tuple(int(t == 4 * i + j) for t in range(16))


def evaluate(x, y):
    return tuple(sum(x[4 * i + j] * y[j] for j in range(4)) for i in range(4))


def edge_case(x):
    # First column and one scalar, a projection with no common two-column factor.
    return tuple(x[t] if t % 4 == 0 else (x[1] + x[6] if t == 1 else 0)
                 for t in range(16))


def main():
    first = [unit(i, 0) for i in range(4)]
    good = first + [unit(i, 1) for i in range(4)]
    bad = first + [tuple(a - b for a, b in zip(unit(i, j+1), unit(j, i+1)))
                   for i in range(3) for j in range(i+1, 3)]
    probes = list(product((-1, 0, 1), repeat=4))
    basis = [tuple(int(i == j) for j in range(4)) for i in range(4)]
    assert rank(good) == 8 and rank(bad) == 7
    assert rank(evaluate(x, basis[0]) + evaluate(x, basis[1]) for x in good) == 8
    assert rank(sum((evaluate(x, y) for y in basis[:3]), ()) for x in bad) == 7
    maximum = max(rank(evaluate(x, v) + evaluate(x, w) for x in bad)
                  for v, w in product(probes, repeat=2))
    assert maximum == 6
    # Coordinate row cuts. The argument for all row spaces is in the report.
    for mask in range(16):
        outside = [i for i in range(16) if not mask & (1 << (i // 4))]
        assert 7 - rank([x[i] for i in outside] for x in bad) <= 2 * mask.bit_count()
    images = [edge_case(unit(i, j)) for i in range(4) for j in range(4)]
    assert rank(images) == 5 and all(edge_case(x) == x for x in images)
    for a in probes:
        assert rank(edge_case(tuple(x * y for x in a for y in z)) for z in basis) <= 2
    stacked = [sum((images[4 * i + j] for i in range(4)), ()) for j in range(4)]
    assert rank(stacked) == 3
    print(len(probes)**2, "observation pairs, maximum rank", maximum, "of 7")
    print("16 coordinate cuts, 81 edge-case queries, joint rank 3")


if __name__ == "__main__":
    assert __debug__, "Run with assertions enabled"
    main()
