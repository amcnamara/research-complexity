"""Exact small sign-cube check of common zeros, weights and sparse cancellation."""

from fractions import Fraction
from itertools import product
from math import gcd, prod


WORDS = tuple(product((-1, 1), repeat=4))


def sample(scalar, second=lambda x: 0):
    return tuple((scalar(x), second(x), 0, 0) for x in WORDS)


def coefficients(f):
    # The linear basis is ordered first. Only output one may also contain
    # the other five characters of the first three inputs. Remove no values
    # without checking reconstruction in the full vector space.
    chars = [(i, (j,)) for i in range(4) for j in range(4)]
    chars += [(0, t) for t in [(), (0, 1), (0, 2), (1, 2), (0, 1, 2)]]
    row = tuple(sum(y[i] * prod(x[k] for k in t) for x, y in zip(WORDS, f))
                for i, t in chars)
    for x, y in zip(WORDS, f):
        restored = [0] * 4
        for a, (i, t) in zip(row, chars):
            restored[i] += a * prod(x[k] for k in t)
        assert restored == [len(WORDS) * v for v in y]
    return row


def ranks(rows):
    # Exact integer elimination. Keep a triangular basis along each branch.
    ans = [0] * (1 << len(rows))

    def extend(mask, basis, start):
        ans[mask] = len(basis)
        for j in range(start, len(rows)):
            v = rows[j]
            for k, pivot in basis:
                if v[k]:
                    v = tuple(pivot[k]*a - v[k]*b for a, b in zip(v, pivot))
            extra = ()
            if any(v):
                k = next(i for i, a in enumerate(v) if a)
                scale = gcd(*v)
                extra = ((k, tuple(t//scale for t in v)),)
            extend(mask | (1 << j), basis + extra, j + 1)
    extend(0, (), 0)
    return ans


def check():
    pairs = [(1, 1), (-1, -1), (1, -1), (-1, 1)]
    A, B, C, D = [sample(lambda x: int(x[:2] == t)) for t in pairs]
    E, F = [sample(lambda x: int(x[0] == s)) for s in (1, -1)]
    mixed = sample(lambda x: int(x[:2] == pairs[0]), lambda x: x[2] - x[3])
    linear = sample(lambda x: x[0]-x[1])
    atoms = [sample(lambda x: int(x[:3] == t+(s,)))
             for s in (1, -1) for t in pairs]
    # Add the linear basis at zero weight. Three singleton refinements plus
    # the two-sign table already generate all classes. The other five atoms
    # are extra tests in this very same space.
    tests = [A, B, C, D, E, F, mixed, linear] + atoms
    masks = range(1 << len(tests))
    bits = [1 << j for j in range(len(tests))]
    original = (1 << 11) - 1
    values = list(map(coefficients, tests))
    rank = ranks(values)
    quo = ranks([v[16:] for v in values])
    assert quo[original] == quo[-1] == 5
    assert (rank[3], quo[3]) == (2, 1)  # different lifts
    circuit = 1 + 4 + 32  # A+C-F is the first sign
    assert (rank[circuit], quo[circuit]) == (3, 2)
    assert all(quo[circuit-b] == 2 for b in (1, 4, 32))
    assert rank[1+4+16] == quo[1+4+16] == 2  # E=A+C
    assert rank[1+64] == 2 and quo[1+64] == 1

    # Killing a quotient basis specifies a unique retraction. Its full
    # kernel consists of the combinations of those five chosen lifts.
    zero_sets = {sum(b for b in bits if rank[m | b] == 5)
                 for m in masks if m.bit_count() == quo[m] == 5}
    killed = [m in zero_sets for m in masks]
    for b in bits:
        for m in masks:
            if not m & b:
                killed[m] |= killed[m | b]
    assert all(killed[m] == (rank[m] == quo[m]) for m in masks)
    assert not killed[3] and not killed[circuit] and killed[1+4+16]
    assert all(killed[b] for b in bits if b != 128)
    print("Masks, jointly killable, maximal zero sets, independent",
          len(masks), sum(killed), len(zero_sets),
          sum(rank[m] == m.bit_count() for m in masks))

    # A common retraction for each anchor. Its image on a function is
    # nonzero precisely when at least one vector difference is nonzero.
    activity = [sum(any(y) for y in f) for f in tests]
    assert activity == [4, 4, 4, 4, 8, 8, 10, 8]+[2]*8
    hits = [0]*len(tests)
    for i, x in enumerate(WORDS):
        flips = [WORDS.index(x[:k]+(-v,)+x[k+1:]) for k, v in enumerate(x)]
        vanishes = 0
        for j, f in enumerate(tests):
            if any(f[i] != f[t] for t in flips):
                hits[j] += 1
            else:
                vanishes |= bits[j]
        assert killed[vanishes]
    assert all(h <= 4*a for h, a in zip(hits, activity))
    assert hits[7] == 16
    print("Activity counts", activity, "anchored hits", hits)

    # Each of the 20 weightings is checked on every sublist. The exact minimum
    # is obtained by keeping the heaviest killable subfamily. Compare that
    # minimum with the integral of the intersection ranks over prefixes.
    weights = [[1]*16, [0]*8+[1]*8, [1, 1, 1, 1, 7, 7, 3, 0]+[2]*8,
               [2**i for i in range(16)]]
    weights += [[10**30 if j == k else (j+1)**2 for j in range(16)] for k in range(16)]
    strict = 0
    for w in weights:
        cost = [0]*len(masks)
        integral = [0]*len(masks)
        mass = [0]*len(masks)
        for m in range(1, len(masks)):
            pos = [j for j, b in enumerate(bits) if m & b]
            if not killed[m]:
                cost[m] = min(cost[m ^ bits[j]] + w[j] for j in pos)
            j = min(pos, key=w.__getitem__)
            r = m ^ bits[j]
            mass[m] = mass[r] + w[j]*activity[j]
            integral[m] = integral[r] + w[j]*(rank[m]-quo[m]-rank[r]+quo[r])
            assert integral[m] <= cost[m]
            if rank[m] == len(pos):
                assert integral[m] == cost[m]
            if integral[m] < cost[m]:
                strict += 1
            assert 16*cost[m] <= 4*mass[m]
        if w == weights[0]:
            assert cost[3] == cost[circuit] == 1
            assert cost[1+4+16] == 0
            assert cost[63] == 3 and integral[63] == 2  # A, B, C, D, E, F
        if w == weights[1]:
            assert cost[-1] == 3 and mass[-1] == 16
        if w in weights[:3]:
            print("Original and extended hit/activity",
                  *(Fraction(16*cost[m], mass[m]) for m in [original, -1]))
    assert strict > 0
    print("Weightings, strict failures of the dependent rank shortcut", len(weights), strict)


if __name__ == "__main__":
    check()
