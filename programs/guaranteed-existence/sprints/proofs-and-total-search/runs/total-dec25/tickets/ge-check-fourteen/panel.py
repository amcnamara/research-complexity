"""Direct projected atom tables on two adjacent count links.

Weights at this stage are for exact partial matchings, not events
requiring a subset of their edges. The projection includes both copies
of an activity and the cuts on both sides of three possible mismatches.
"""

from collections import Counter
from fractions import Fraction as F
from math import comb, factorial, lcm

from boundary import falling


def activities(n, c):
    # Atom weight for a fixed activity set from the generalized urn.
    for r in range(2*n+1):
        weight = falling(c, r)*falling(2*n-c, 2*n-r)/factorial(2*n)
        # Only the first bit has a distinguished position in our tests.
        for first in (0, 1):
            if 0 <= r-first < 2*n:
                labels = list(range(1, 1+r-first))
                if first:
                    labels.insert(0, 0)
                yield labels, weight * comb(2*n-1, r-first)


def table(rows, cols, n, H, read):
    # Count exact active partial matchings by their occupied columns
    # and the cut values they induce. Each row is unused or matched once.
    counts = {(0, 0): 1}
    for i in rows:
        choices = [(1 << j, read(i, j)) for j in cols]
        new = Counter(counts)
        for (used, bits), mult in counts.items():
            if used.bit_count() == n+1:
                continue
            for b, value in choices:
                if not b & used:
                    new[used | b, bits | value] += mult
        counts = new
    # Möbius inversion. Count all extensions of this exact matching.
    cap = min(n+1, len(rows), len(cols))
    wt = []
    for s in range(cap+1):
        wt.append(sum((-1)**j * comb(len(rows)-s, j) * comb(len(cols)-s, j)
                      * factorial(j) / F(falling(H, s+j)) for j in range(cap-s+1)))
    histogram = Counter()
    for (used, bits), mult in counts.items():
        histogram[used.bit_count(), bits] += mult
    result = Counter()
    for (s, bits), mult in histogram.items():
        result[bits] += wt[s]*mult
    assert sum(result.values()) == 1
    return result


def panel(n):
    # 0 active terminal row 0, 1 its first internal bit,
    # 2 the first internal bit of terminal column 0.
    # 3 active earlier row 0, 4 and 5 the first internal bits of
    # the two columns controlled by bit 0. 6,7,8 are earlier row 0
    # cuts after 1, 2n and 2n+1 slots.
    c = n+F(1, 2**n)

    def terminal(i, j):
        return (2 if i == 0 and j > 0 else 0) | (4 if j == 0 and i > 0 else 0)

    def doubled(i, j):
        return ((16 if j == 0 and i > 0 else 0)
                | (32 if j == 2*n and i > 0 else 0)
                | (64 if i == 0 and j >= 1 else 0)
                | (128 if i == 0 and j >= 2*n else 0)
                | (256 if i == 0 and j > 2*n else 0))

    v = [F(0)] * 512
    for current, wc in activities(n, c):
        tail = table(current, range(n), n, c, terminal)
        cols = current + [j+2*n for j in current]
        for prev, wp in activities(n, 2*c-n):
            base = int(0 in current) + 8*int(0 in prev)
            early = table(prev + list(range(2*n, 3*n)), cols, n, 2*c, doubled)
            for r, x in tail.items():
                for s, y in early.items():
                    v[base | r | s] += x*y*wc*wp
    assert sum(v) == 1
    return v


def hadamard(xs):
    y = xs.copy()
    for j in range(len(y).bit_length()-1):
        b = 1 << j
        for i in range(len(y)):
            if i & b:
                y[i ^ b], y[i] = y[i ^ b]+y[i], y[i ^ b]-y[i]
    return y


def violation(x):
    # Each triple names one facing pair of steps. None denotes the
    # fixed initial one of terminal column zero.
    for a, b, c, d in [(0, 1, None, 2), (3, 6, 0, 4), (7, 8, 0, 5)]:
        for u, v in [(a, b), (c, d)]:
            if u is not None and x[u] == 0 and x[v] == 1:
                return True
        h = (x[a], x[b], x[c] if c is not None else 1, x[d])
        if -1 not in h and ((h[:2] == (1, 0)) != (h[2:] == (1, 0))):
            return True
    return False


def faces(raw, ext, mask=()):
    if len(raw) == 1:
        yield mask, raw[0], ext[0]
        return
    for b in (0, 1):
        yield from faces(raw[b::2], ext[b::2], mask+(b,))
    def combine(a):
        return [x+y for x, y in zip(a[::2], a[1::2])]
    yield from faces(combine(raw), combine(ext), mask+(-1,))


def audit(n):
    v = panel(n)
    scale = lcm(*(x.denominator for x in v))
    x = [int(y*scale) for y in v]
    ch = hadamard(x)
    keep = [y if j.bit_count() <= n else 0 for j, y in enumerate(ch)]
    assert max(map(abs, keep)) < 2*scale
    new = hadamard(keep)
    base = scale*len(v)
    assert sum(new) == base
    peak = F(0)
    tally = Counter()
    for z, old, cur in faces(x, new):
        k = len(z)-z.count(-1)
        tally["tested"] += 1
        assert abs(cur) <= 2*base
        assert abs(cur) <= base << k
        if k <= n:
            assert cur == old*len(v)
        if violation(z):
            tally["violation"] += 1
            tally["changed"] += cur != old*len(v)
            tally["zero to nonzero"] += old == 0 and cur != 0
            assert abs(cur) << n <= base << k
            peak = max(peak, F(abs(cur), base << k))
    assert tally["tested"] == 3**9 and tally["zero to nonzero"]
    print("n", n, dict(tally), "max lifted violation", peak)


if __name__ == "__main__":
    for size in (2, 3, 4):
        audit(size)
