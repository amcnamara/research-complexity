"""Exact checks of fixed-winner mixtures and the grouped obstruction."""

from itertools import combinations, product
from math import comb
from fractions import Fraction


def g(j):
    return (j - 1) * (j - 2) // 2


def direct():
    tests = 0
    for s, t in product((0, 1), repeat=2):
        for j in range(40):
            loss = t - s*t + (s-t)*j + comb(j, 2)
            assert loss == g(s+1-t+j) >= 0
            if s == 0 and t == 1:
                assert loss == g(j)
            else:
                assert loss == comb(j, 2) + (s-t)*j
            tests += 1
    return tests


def escape(r):
    # Physical locations 2i and 2i+1 carry y_i and 1-y_i.
    fillers = list(range(2*r, 3*r))
    columns = [frozenset(2*i + 1-bit for i, bit in enumerate(y))
               for y in product((0, 1), repeat=r)]
    masks = []
    for i in range(r):
        block = {2*i, 2*i+1}
        for extra in [()] + [(j,) for j in range(2*r) if j not in block]:
            for pad in combinations(fillers, r-2-len(extra)):
                masks.append(block.union(extra, pad))
    assert len(masks) == len(set(map(frozenset, masks)))
    pairs = list(map(frozenset, combinations(range(3*r), 2)))
    # Weights 1,2,4,... separate distinct nonempty incidence profiles.
    weights = [sum(1 << i for i, a in enumerate(masks) if e <= a) for e in pairs]
    assert min(weights) > 0 and len(set(weights)) == len(pairs)
    for e in pairs:
        assert set.intersection(*(a for a in masks if e <= a)) == e
    for a in masks:
        assert len(a) == r
        for x in columns:
            assert g(len(x & a)) == 0
    order = sorted(range(len(pairs)), key=weights.__getitem__)
    for y in columns:  # index the logical rows by their complementary encodings
        orig = {j for j in y if j % 2 == 0}
        c = orig.union(fillers[:r-len(orig)])
        # Unnormalized weights twice the anchor weights and one pure mask.
        after = [2*w + int(e <= c) for w, e in zip(weights, pairs)]
        assert sorted(range(len(pairs)), key=after.__getitem__) == order
        for x in columns:
            assert g(len(x & c)) == g(len(x & orig))
    return len(masks), len(pairs), len(masks)*len(columns), len(columns)**2


def count():
    # Sum over the layers containing the fixed label. Check the trace
    # multiplicity upper bound, including the extreme layers.
    tests = 0
    for m in range(1, 65):
        assert sum(Fraction(comb(m-1, h), 3**h) for h in range(m)) == Fraction(4, 3)**(m-1)
        for d in range(5):
            for h in range(m):
                j = min(m-1, h+2*d)
                bound = 3**h * Fraction(9, 2)**d
                assert 2**(h+d) * Fraction(3, 2)**j <= bound
                tests += 1
    return tests


def scale():
    for n in range(12, 5001):
        k = 3*(n//12)
        size = comb(k, 2)
        assert 4*(n+1)**8 > 2*n*size*(size+1)*(n+1)**2
        assert g(n+2) <= (n+1)**2
    # A negative endpoint changes across two masks. Include a mixed tie.
    for i in range(21):
        w = Fraction(i, 20)
        h = max(0, 2*w-1)
        delta = w-h
        for x, q, q2 in product(range(2), repeat=3):
            # Endpoint costs 0 and 2w-1. The test word has pure losses x,0.
            t = h-(2*w-1)*q
            assert t == w*(1-q) + (1-w)*q - delta
            for mult in (1, 7, 10**20):
                p = q + mult*q2
                loss = (1+mult)*h-(2*w-1)*p
                assert loss == t+mult*(h-(2*w-1)*q2)
                assert loss + w*x >= t + w*x >= 0


if __name__ == "__main__":
    print("direct losses", direct())
    for size in range(4, 7):
        print("r, anchor masks, pairs, anchor cells, mixed cells", size, *escape(size))
    print("layer bounds", count())
    scale()
    print("scales and endpoint ties passed")
