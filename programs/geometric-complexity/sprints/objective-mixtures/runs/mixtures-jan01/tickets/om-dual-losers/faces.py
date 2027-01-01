"""Tests using genuine mask rows, including the largest tight word levels."""
from itertools import combinations, product
from math import comb
from checks import mod_rank, dot, loss


def tight(r):
    k = 3*r
    pairs = list(combinations(range(k), 2))
    masks = [set(a) for a in combinations(range(k), r)]
    rows = [tuple(int(i in a and j in a) for i, j in pairs) for a in masks]
    needed = len(pairs)-1
    count = 0
    for size in range(2, 2*r+1):
        V = set(range(size))
        b = [2-r*((i in V)+(j in V))+r*(r-1)*(i in V and j in V) for i, j in pairs]
        assert all(b)
        zeros = [y for a, y in zip(masks, rows) if len(a & V) in (1, 2)]
        assert all(dot(y, b) == 0 for y in zeros)
        assert mod_rank(zeros) == needed
        count += len(zeros)
    zeros = [y for y in rows if y[0] == 0]
    assert mod_rank(zeros) == needed
    print("r", r, 2*r, "facet types of rank", needed, "tight rows", count+len(zeros))


def decompositions(r):
    # One actual mask per orbit, every mode and label set. Denominator
    # D clears the present and absent frequency averages and constants.
    labels = range(3*r)
    A = set(range(r))
    D = comb(r, 2)*(r-1)*(2*r-1)
    pairs = list(combinations(labels, 2))
    both = [int(i in A and j in A) for i, j in pairs]
    neither = [loss(0, 1, (i in A)+(j in A)) for i, j in pairs]
    present = [sum(x for edge, x in zip(pairs, both) if i in edge)*D//(r-1) for i in labels]
    absent = [sum(x for edge, x in zip(pairs, neither) if i in edge)*D//(2*r-1) for i in labels]
    one = sum(both)*D//comb(r, 2)
    assert all(a+b == one == D for a, b in zip(present, absent))
    entries = 0
    for bits in product((0, 1), repeat=3*r):
        V = {i for i in labels if bits[i]}
        W = set(labels)-V
        for s, t in product((0, 1), repeat=2):
            if (s, t) != (0, 1):
                value = D*sum(x for (i, j), x in zip(pairs, both) if i in V and j in V)
                value += (s-t)*sum(present[i] for i in V)
            elif len(V) == 0:
                value = one
            elif len(V) == 1:
                value = absent[next(iter(V))]
            elif len(V) <= 2*r:
                continue  # retained facets
            else:
                c = r-len(W)
                value = one*loss(0, 1, c)+(c-1)*sum(absent[i] for i in W)
                value += D*sum(x for (i, j), x in zip(pairs, neither) if i in W and j in W)
            assert value == D*loss(s, t, len(A & V)) >= 0
            entries += 1
    print("r", r, entries, "direct conic identities")


def convex_control():
    # Two pair words, zero, and the mode 01 empty word. Use the hull
    # of the four negative slopes plus the segment of a single
    # frequency difference. Keep even redundant endpoint sums.
    rows = []
    for mask in combinations(range(9), 3):
        rows.append([0, int(0 in mask and 1 in mask), int(0 in mask and 2 in mask),
                     1, int(3 in mask)-int(4 in mask)])
    rows += [[a+b for a, b in zip(x, y)] for x, y in combinations(rows, 2)]
    # Weights 1 and M on {0,1,3} and {0,2,4}, in both orders.
    M = 10**55
    rows += [[0, 1, M, M+1, 1-M], [0, M, 1, M+1, M-1]]
    count = tight = strict = 0
    for y in rows:
        for m, n in ((1, 1), (3, 2), (10**40, 1), (1, 10**40)):
            for side in (0, 1):
                gap = max(0, y[4])-side*y[4]
                main = [(m+n)*v+m*gap for v in y[:4]]
                for x, z in product(range(4), repeat=2):
                    raw = m*(y[z]+gap)+n*y[x]
                    assert (m+n)*raw == m*main[z]+n*main[x]
                    count += 1
                    tight += raw == 0
                    if z == 3:
                        assert raw > 0
                        strict += 1
    print(count, "convex tests,", tight, "zeros,", strict, "strict-vertex tests")


if __name__ == "__main__":
    for size in (3, 4, 5):
        tight(size)
        decompositions(size)
    convex_control()
