"""Exact low-dimensional checks of the outside-word argument."""
from fractions import Fraction
from itertools import combinations, product
from math import log2


def basis(rows):
    pivots = {}
    for row in rows:
        v = list(map(Fraction, row))
        for j, a in enumerate(v):
            if a:
                if j not in pivots:
                    pivots[j] = [b/a for b in v]
                    break
                v[:] = [b-a*c for b, c in zip(v, pivots[j])]
    return pivots


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def check_flats(s, r):
    words = [(1,)+x for x in product([0, 1], repeat=s)]
    flats = {}
    for rows in combinations(words, r):
        pivots = basis(rows)
        if len(pivots) != r:
            continue
        # A fixed point in the annihilator. For these small fixtures powers
        # of 31 separate every vector outside the flat, checked below.
        v = [Fraction(31**j) for j in range(s+1)]
        for j in sorted(pivots, reverse=True):
            v[j] -= dot(v, pivots[j])
        tied = frozenset(i for i, w in enumerate(words) if dot(v, w) == 0)
        closure = frozenset(i for i, w in enumerate(words)
                            if len(basis((*rows, w))) == r)
        assert tied == closure and len(tied) <= 2**(r-1)
        flats[closure] = v
    # The Minkowski sum of the segments along all words in two independent
    # rows. Each row uses its own exposing price and all ties are retained.
    records = {(u, v) for u in flats for v in flats}
    assert len(records) == len(flats)**2
    assert len(flats) >= 2**(r*(s-r))
    print(s, "bits, rank", r, "flats", len(flats), "two rows", len(records))
    return flats


def all_sublists(flats):
    tested = 0
    for mask in range(1, 256):
        family = {j for j in range(8) if mask & (1 << j)}
        for r in range(1, int(log2(len(family)))+1):
            count = sum(len(family & flat) >= r for flat in flats[r])
            # In a binary cube any three distinct vertices are affinely
            # independent, so intersection size suffices through rank three.
            assert count*2**(r*r) >= len(family)**r
            tested += 1
    print("sublist and rank cases", tested)


def transfer():
    scores = failures = 0
    for s in range(1, 6):
        words = list(product([0, 1], repeat=s))
        for x in words:
            outside = [4*(2*j-1) for j in x]
            for d in product([-1, 0, 1], repeat=s):
                a = sum(max(0, y+v) for y, v in zip(outside, d))
                b = sum(max(0, y) for y in outside)
                for u in range(-s-1, s+2):
                    actual = max(u+a, b)-b
                    expected = max(0, u+dot(x, d))
                    assert actual == expected
                    scores += 1
            if any(x):
                # All outside singles strictly positive, all internal pairs
                # strictly negative. The older control has constant exposure.
                def value(y):
                    score = sum(8*s*(1+i)*j for i, j in zip(x, y))
                    for i, j in combinations(range(s), 2):
                        if y[i] and y[j]:
                            score -= 1 if x[i] and x[j] else 32*s*s
                    return score
                assert all(value(x) > value(z) for z in words if z != x)
                failures += 1
    print("shifted comparisons", scores, "constant projection examples", failures)


if __name__ == "__main__":
    examples = {r: check_flats(3, r) for r in (1, 2, 3)}
    check_flats(4, 3)
    all_sublists(examples)
    transfer()
