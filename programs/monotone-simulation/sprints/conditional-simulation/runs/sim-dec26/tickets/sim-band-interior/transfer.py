"""Exact tests of the shifted two-copy estimate, including a decreasing reference step."""
from itertools import product
from order import columns, E, O


def vote(x):
    return int(x & 1 or x & 6 == 6)


def label(data):
    x, y, flag = data
    return int(vote(x) or flag and vote(y))


def weight(data):
    x, y, flag = data
    return x.bit_count() + y.bit_count() + flag


def test(rank, anchors, ctr):
    rows = list(product(range(8), range(8), range(2)))
    y = {g: label(g) for g in rows}
    d = [max(rank(g, 20)-rank(g, 0) for g in rows if y[g] == f) for f in (0, 1)]
    cols = [columns([(rank(g, w-weight(g)), y[g]) for g in rows]) for w in anchors]
    R = sum(len(c[0]) for c in cols)
    P = {g: sum(E(col, rank(g, w-weight(g))) for w, col in zip(anchors, cols))
         for g in rows}
    # The shift for a fixed pivot depends only on the other input and flag.
    def actual(g, stage, side):
        other = g[1-stage]
        return sum(O(col, rank(g, w-other.bit_count()-stage-1-side), y[g])
                   for w, col in zip(anchors, cols))
    q = {(g, s): actual(g, g[2], s) for g in rows for s in (0, 1)}
    ballot = [x for x in range(8) if x.bit_count() in (1, 2)]
    pairs = [(a, b) for a, b in product(ballot, repeat=2) if vote(a) and not vote(b)]
    for (a, b), (c, e) in product(pairs, repeat=2):
        Y, N = [(a, c, 0), (b, c, 1)], [(b, c, 0), (b, e, 1)]
        assert P[N[0]] <= P[Y[1]] + min(d)
        ctr[1] += P[N[0]] > P[Y[1]]
        for s in (0, 1):
            gap = sum(q[g, s] for g in Y)-sum(q[g, s] for g in N)
            bound = 2*len(anchors)-R-3*d[s]
            assert gap >= bound
            ctr[0] += 1
            ctr[2] += bound > 0
            ctr[3] += gap == bound
            ctr[4] += gap == 0


def main():
    ctr = [0]*5
    for subset in (0, 1, 2, 3, 6, 127):
        for t in range(1, 16):
            def rank(g, z):
                bits = g[0]+8*g[1]+64*g[2]
                return int((bits & subset).bit_count()+z >= t)
            for a in ((8, 9, 10, 11, 12), (8, 10, 11, 14), (9, 10), (9,)):
                test(rank, a, ctr)
    for k in range(3):
        for bump in range(2):
            def r(g, z):
                return label(g)*bump + min(2, max(0, z-4-k)) + int(g[0] >= 6)
            test(r, (8, 9, 10, 11, 12, 13, 14, 15), ctr)
    assert all(ctr), ctr
    print("bounds, reversals, strict guarantees, equalities, ties", ctr)


if __name__ == "__main__":
    main()
