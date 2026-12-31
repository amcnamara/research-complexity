"""Exact finite identities for signed crossing slacks and split intervals."""
from itertools import combinations, product
from fractions import Fraction
from math import comb


def labels(d, k):
    return [frozenset(a) for a in combinations(range(d), k)]


def clip(x):
    return min(1, max(0, x))


def signed(d, ell):
    sets = labels(d, ell)
    n0 = n1 = pairs = 0
    for a, x in product(sets, repeat=2):
        t = len(a & x)
        words = ([1] + [-int(i in a and i in x) for i in range(d)]
                 + [2 * int(i in a and j in a and i in x and j in x)
                    for i, j in combinations(range(d), 2)])
        assert sum(words) == (1-t)**2
        if t == 1:
            assert sum(max(0, -w) for w in words) == 1
            n1 += 1
        n0 += (t == 0)
        for size in (1, 2, 3, 5, len(words)):
            blocks = [sum(words[k:k+size]) for k in range(0, len(words), size)]
            cap = sum(map(clip, blocks))
            if t == 0:
                assert cap >= 1
            if t == 1:
                assert cap <= sum(max(0, -w) for w in blocks)
        pairs += 1
    assert n0 == len(sets)*comb(d-ell, ell)
    assert n1 == len(sets)*ell*comb(d-ell, ell-1)
    assert n1*(d-2*ell+1) == n0*ell**2
    return pairs


def thresholds():
    # All signed outer products on an integer grid in dimensions 1 to 3.
    count = 0
    for rank in (1, 2, 3):
        vectors = list(product(range(-2, 3), repeat=rank))
        columns = vectors[::3]
        matrix = [[sum(a*b for a, b in zip(x, y)) for y in columns]
                  for x in vectors]
        for t in (1, 2, 3, 4):
            patterns = {tuple(w > t for w in row) for row in matrix}
            assert len(patterns) <= sum(comb(len(columns), i) for i in range(rank+1))
        for row in matrix:
            for w in row:
                assert 4*clip(Fraction(w, 4)) == sum(2*w > 2*t+1 for t in range(4))
                count += 1
    return count


def common(d, ell):
    # Unit scale, common interval points at either bound or halfway.
    # Multiply all scores by 2*t to compare integers.
    edges = list(combinations(range(d), 2))
    sets = labels(d, ell)
    t = 5
    pairs = blocks = 0
    for q in product(range(3), repeat=len(edges)):
        deficit = {}
        for a in sets:
            loss = [(2-x if i in a and j not in a else
                     x if j in a and i not in a else 0)
                    for (i, j), x in zip(edges, q)]
            deficit[a] = sum(loss)
            lo = [-t*y for y in loss]
            hi = loss*t
            assert sum(lo+hi) == 0
            assert sum(max(0, -x) for x in lo+hi) == t*deficit[a]
            for h, x in enumerate(lo):
                assert x + sum(hi[h::len(edges)]) == 0
            interleaved = [z for pair in zip(lo, loss) for z in pair]+loss*(t-1)
            for size in (1, 2, 3, 4):
                for raw in (lo+hi, interleaved):
                    value = sum(max(0, -sum(raw[k:k+size]))
                                for k in range(0, len(raw), size))
                    assert value >= t*deficit[a]-2*len(edges)*(size-1)
                    blocks += 1
        for a, b in combinations(sets, 2):
            assert deficit[a]+deficit[b] >= 2*len(a-b)**2
            pairs += 1
    return pairs, blocks


if __name__ == "__main__":
    print(sum(signed(d, ell) for d in range(4, 13)
              for ell in range(1, d//4+1)), "signed pairs")
    print(thresholds(), "threshold entries")
    a, b = zip(*(common(d, ell) for d, ell in ((3, 1), (4, 1), (4, 2))))
    print(sum(a), "opposite-deficit pairs,", sum(b), "split-block tests")
