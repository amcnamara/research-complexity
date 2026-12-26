"""Finite checks of the common-address obstruction and shifted grids."""
from itertools import combinations_with_replacement


def grids():
    cases = 0
    for m in range(1, 12):
        for r in range(1, m+1):
            starts = range(m-r+1)
            for bad in range(1 << len(starts)):
                costs = [sum((bad >> p) & 1 for p in starts if p % (r+1) == off)
                         for off in range(r+1)]
                offset = costs.index(min(costs))
                assert (r+1)*costs[offset] <= bad.bit_count()
                blocks = [range(p, p+r+1) for p in starts if p % (r+1) == offset]
                weights = [q for block in blocks for q in block]
                assert len(weights) == len(set(weights))
                assert set(weights) <= set(range(m+1))
                assert m+1-len(weights) <= 2*r
                cases += 1
    print("grids", cases)


def crossing():
    total = 0
    for d in range(1, 7):
        for row in combinations_with_replacement(range(13), d+1):
            w = row[::-1]
            for p in range(2*w[-1]+1, w[0]+1):
                assert any(2*w[i] >= p and 2*d*(w[i]-w[i+1]) >= p
                           for i in range(d))
                total += 1
    print("decreasing paths with starts", total)


def rebinding():
    total = extremes = 0
    m = 18
    # q,a are fixed from a low true reply. Q,C denote a simultaneous
    # negative reply after moving the no all the way to its upper test.
    for r in range(1, 6):
        for s in range(r):
            for w in range(1, m+1):
                u = m-w
                for W in range(w+1, min(m, w+r)+1):
                    v = m+r-W
                    for q in range(1, w+1):
                        for a in range(m-q, m+s-q+1):
                            for Q in range(q+1, min(W, m+s-a)+1):
                                for C in range(a, m+s-Q+1):
                                    loss = w-q
                                    assert loss <= min(a-u, C-u, W-Q+r, C-v+r)
                                    assert Q-q + C-a <= s
                                    total += 1
                                    extremes += (loss > 2*r)
    print("integer bindings and large shifts", total, extremes)


def easy():
    # h=x_1. Retain the first s+2 coordinates, address m-1. One
    # mandatory yes bit, s+1 freely varying bits in a surviving no.
    pairs = nodes = 0
    for r in range(2, 9):
        for s in range(1, r):
            g = r-s
            d = r//g+1
            m = 10*r*d+10
            a = m-1
            for p in range(4*r*d+1, m-2*r-3):
                keep = (1 << (s+2))-1
                pos = (((1 << (p-1))-1) << (s+2)) | 1
                neg = (((1 << (p+r-s-1))-1) << (s+2)) | (keep-1)
                assert pos.bit_count() == p and neg.bit_count() == p+r
                assert (pos | neg) >> m == 0
                u = m-p
                for i in range(d+1):
                    delta = neg.bit_count()-pos.bit_count()
                    assert (pos & 1) == 1 and neg & 1 == 0
                    assert delta == (r if i == 0 else s)
                    assert m <= pos.bit_count()+u <= neg.bit_count()+u <= m+r
                    assert (pos & keep).bit_count()+a == m
                    assert (neg & keep).bit_count()+a == m+s
                    if i == 0:
                        assert a-u >= p/(4*d)
                        assert (neg & ~keep).bit_count() >= p/(4*d)
                    pos, neg, u = pos & keep, neg & keep, a+g
                    nodes += 1
                assert pos.bit_count() == 1 and neg.bit_count() == s+1
                pairs += 1
    print("easy pairs and paired nodes", pairs, nodes)


if __name__ == "__main__":
    grids()
    crossing()
    rebinding()
    easy()
