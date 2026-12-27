"""Finite checks of the epoch and substitution arguments, independent of a machine."""
from collections import Counter
from itertools import combinations, product


def choose(a, b, c, d, w):
    """Anchor kind, anchor epoch, rank and selected epoch. A=[a,b], B=[c,d]."""
    if c <= a:
        return "past", a, 0, a
    if b < w and b <= d:
        return "future", b, 0, b
    assert a < c <= d <= b
    if 2 * (d - c + 1) < b - a + 1:
        return None
    j = (c - a - 1).bit_length()
    return "inside", a, j, a + 2**j


def intervals():
    tally = Counter()
    for w in range(20):
        for epoch in range(w + 1):
            for a, c in product(range(epoch + 1), repeat=2):
                for b, d in product(range(epoch, w + 1), repeat=2):
                    out = choose(a, b, c, d, w)
                    if out is None:
                        tally["shrink"] += 1
                        assert 2 * (d - c + 1) < b - a + 1
                    else:
                        kind, key, rank, h = out
                        tally[kind] += 1
                        assert a <= h <= b and c <= h <= d
                        assert (key == b and b < w) if kind == "future" else key == a
                        assert 0 <= rank <= w.bit_length()
    assert len(tally) == 4
    return dict(tally)


def substitutions():
    tally = Counter()
    # Each edit toggles one of three cells. The footprint of a walk returning
    # to cell one is an interval containing that cell, in a three-cell test.
    spans = [(1,), (0, 1), (1, 2), (0, 1, 2)]
    for writes in product(range(3), repeat=5):
        tapes = [(0, 0, 0)]
        for x in writes:
            cells = list(tapes[-1])
            cells[x] ^= 1
            tapes.append(tuple(cells))

        def life(t, span):
            a = max([0] + [i + 1 for i in range(t) if writes[i] in span])
            b = min([5] + [i for i in range(t, 5) if writes[i] in span])
            return a, b

        for h in range(len(tapes)):
            samples = [(t, span) for t, span in product(range(6), spans)
                       if life(t, span)[0] <= h <= life(t, span)[1]]
            for (t, span), (u, other) in combinations(samples, 2):
                if abs(u - h) > abs(t - h):
                    t, u, span, other = u, t, other, span
                agrees = all(tapes[t][x] == tapes[u][x] for x in span)
                if (t >= h) == (u >= h):
                    assert agrees
                    tally["same_side"] += 1
                    if span != other:
                        tally["different_footprints"] += 1
                elif not agrees:
                    tally["conflicts_without_side"] += 1
            for sign in (False, True):
                group = [(t, s) for t, s in samples if (t >= h) == sign]
                if not group:
                    continue
                far, span = max(group, key=lambda pair: abs(pair[0] - h))
                assert all(tapes[far][x] == tapes[t][x] for t, _ in group for x in span)
                tally["shared_donors"] += 1
    assert len(tally) == 4
    return dict(tally)


if __name__ == "__main__":
    print(intervals())
    print(substitutions())
