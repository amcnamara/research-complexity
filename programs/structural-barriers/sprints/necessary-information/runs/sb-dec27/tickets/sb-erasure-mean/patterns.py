"""Enumerate every distinct full-rank request family in two small spaces."""
from collections import Counter
from itertools import combinations, product
from fractions import Fraction as F
from counts import span, redraw


def masks(family):
    return [set(row) for row in family]


def counts_all(n, k):
    """Sum over actual uniform matrices. For each, record all successful subsets."""
    sides = [S for b in range(k, n+1) for S in combinations(range(n), b)]
    hist = [0]*(1 << len(sides))
    for rows in product(range(2**k), repeat=n):
        success = sum(1 << i for i, S in enumerate(sides)
                      if span(rows[j] for j in S) == k)
        hist[success] += 1
    # Superset sums, so each entry counts simultaneous success for its family.
    for i in range(len(sides)):
        bit = 1 << i
        for m in range(len(hist)):
            if not m & bit:
                hist[m] += hist[m | bit]
    return masks(sides), hist


def peel(sets):
    """Check the sufficient nestedness condition in order of the first possible pivot."""
    while len(sets) > 1:
        active = {v for v, degree in Counter(x for S in sets for x in S).items()
                  if degree >= 3}
        for j, pivot in enumerate(sets):
            extra = [S & (active - pivot) for S in sets]
            if all(A <= B or B <= A for A, B in combinations(extra, 2)):
                sets = sets[:j]+sets[j+1:]
                break
        else:
            return False
    return True


def compare(n, k):
    sides, hist = counts_all(n, k)
    status = Counter()
    bad = Counter()
    for mask in range(1, len(hist)):
        S = [x for i, x in enumerate(sides) if mask >> i & 1]
        u = len(set.intersection(*S))
        m = tuple(sorted(map(len, S)))
        actual = F(hist[mask], 2**(n*k))
        bound = redraw(k, m, u)
        eligible = peel(S)
        status["all"] += 1
        status["nested"] += eligible
        if actual < bound:
            assert not eligible
            bad[len(S)] += 1
        assert eligible or len(S) >= 5
    print("N,K", n, k, "families", dict(status), "violations by L", dict(bad))
    return bad


if __name__ == "__main__":
    for n, k in [(4, 2), (5, 3)]:
        bad = compare(n, k)
        assert bad[6] > 0
