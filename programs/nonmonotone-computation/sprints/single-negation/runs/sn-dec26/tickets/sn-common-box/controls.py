"""Small exact checks of the common-product argument. Python standard library only."""
from fractions import Fraction
from itertools import combinations, product


def positive_probability(n, W, plus, minus):
    """Probability of a strictly positive sum by exact trinomial expansion."""
    from math import comb

    zero = W - plus - minus
    assert min(zero, plus, minus) >= 0
    numerator = sum(
        comb(n, a) * comb(n-a, b) * plus**a * minus**b * zero**(n-a-b)
        for a in range(n+1) for b in range(min(a, n-a+1)))
    return Fraction(numerator, W**n)


def walks():
    # q = delta/W. Maximize the adverse drift by taking minus-plus = 2D.
    # The grid includes expected sample sizes only just above a whole number.
    drops = []
    near = []
    for D in (1, 2, 4, 16):
        u = 3*D
        for whole in range(4, 19):
            step = 128*u
            for extra in (0, 2, step//2, step-2):
                W = whole*step + extra
                n = W//step
                for delta in sorted({4*step + 2, W-2, W}):
                    if 4*step < delta <= W:
                        drops.append(positive_probability(n, W, delta//2-D, delta//2+D))
                # At the near boundary, a union bound needs only the chance
                # of some disagreement, even if every sign goes the wrong way.
                near.append(positive_probability(n, W, 4*u, 0))
    assert min(drops) > Fraction(1, 6) and max(near) <= Fraction(1, 32)
    assert positive_probability(8, 4096, 0, 4096) == 0  # remove drift control
    print("walks", len(drops), "far,", len(near), "near, extrema",
          round(float(min(drops)), 6), round(float(max(near)), 6))


def trial(Y, Z, edges, colors):
    # edges is keyed by (winner,loser) with a signed list index.
    # Positive goes from winner to loser. Negative reverses that direction.
    # Keep a slot per target color, even when the target itself is not good.
    slots = {x: {} for x in Y + Z}
    bad = set()
    for (y, z), sign in edges.items():
        if not sign:
            continue
        x, to = (y, z) if sign > 0 else (z, y)
        c = colors[to]
        if c in slots[x]:
            bad.add(x)
        slots[x][c] = abs(sign)

    winners, losers = set(Y) - bad, set(Z) - bad
    palette = set(colors.values())
    # Two pessimistic choices for all unconstrained product values. OR and
    # AND are union and intersection on the sets of points receiving one.
    points = set(Y + Z)
    answer_min, answer_max = set(), set()
    both = empty = boxes = 0
    for a in palette:
        min_along, max_along = points.copy(), points.copy()
        for b in palette:
            U, V = {}, {}
            for y in winners:
                if colors[y] == a:
                    U.setdefault(slots[y].get(b, 0), set()).add(y)
            for z in losers:
                if colors[z] == b:
                    V.setdefault(slots[z].get(a, 0), set()).add(z)
            pair_min, pair_max = set(), set()
            for i, rows in U.items():
                row_min, row_max = points.copy(), points.copy()
                for j, cols in V.items():
                    boxes += 1
                    witness = {abs(edges[y, z]) for y, z in product(rows, cols)} - {0}
                    assert witness <= {i, j}
                    both += len(witness) == 2
                    empty += i == j == 0
                    row_min &= rows
                    row_max &= points - cols
                pair_min |= row_min
                pair_max |= row_max
            min_along &= pair_min
            max_along &= pair_max
        answer_min |= min_along
        answer_max |= max_along
    assert winners <= answer_min <= answer_max
    assert not losers & answer_max
    return boxes, both, empty, len(bad)


def group_tests():
    Y, Z = (0, 1), (2, 3)
    all_pairs = list(product(Y, Z))
    counters = [0] * 4
    trials = 0
    # All simple directed subgraphs with three possible edge labels.
    for signs in product(range(-3, 4), repeat=4):
        edges = dict(zip(all_pairs, signs))
        for c in product(range(2), repeat=4):
            out = trial(Y, Z, edges, dict(enumerate(c)))
            counters = [x+y for x, y in zip(counters, out)]
            trials += 1
    assert all(counters)
    print("graph/color trials", trials, "boxes, two labels, no slots, nongood", counters)

    # With one color there is only one loser. All incoming edges land there
    # even though each vertex has at most one outgoing neighbor.
    Y, Z = tuple(range(300)), (300,)
    edges = {(y, 300): 1+y % 3 for y in Y}
    assert trial(Y, Z, edges, {x: 0 for x in Y+Z}) == (3, 0, 0, 0)

    # Deleting entire outgoing neighborhoods before coloring. Correctness
    # must survive if the residual circuit errs at every removed point.
    Y, Z = tuple(range(10)), tuple(range(10, 22))
    edges = {(y, z): (1 if y == 0 and z < 18 else
                      -2 if z == 18 and 1 <= y < 7 else 0)
             for y, z in product(Y, Z)}
    active = set(Y + Z)
    repaired = []
    for x in Y + Z:
        if x not in active:
            continue
        out = {z if x == y else y for (y, z), s in edges.items()
               if (x == y and s > 0 or x == z and s < 0)} & active
        if len(out) > 3:
            repaired.append((x, out))
            active -= out
    assert len(repaired) == 2
    ON, OFF = set(Y), set(Z)
    result = (active & ON) | (OFF - active)
    for x, out in repaired:
        if x in ON:
            result &= (ON | (OFF - out))
        else:
            result |= out
    assert result == ON


def endpoints(length, h):
    Y, Z = [], []
    for x in range(1 << length):
        if h(x):
            if all(not h(x ^ (1 << j)) for j in range(length) if x >> j & 1):
                Y.append(x)
        elif all(h(x | (1 << j)) for j in range(length) if not x >> j & 1):
            Z.append(x)
    return Y, Z


def valid_raw(x, n):
    """Two data bits and n rail pairs. Return (valid, H, tag)."""
    lo = (x >> 2) & ((1 << n)-1)
    hi = x >> (2+n)
    valid = (lo ^ hi) == (1 << n)-1
    label = int(bool(hi & lo) or (valid and x & 3 == 3))
    return valid, label, hi


def pooling():
    n, k = 5, 3
    raw = [valid_raw(x, n) for x in range(1 << (2*n+2))]
    Y, Z = endpoints(2*n+2, lambda x: raw[x][1])
    assert (len(Y), len(Z)) == (37, 144)
    addresses = (1, 2, 3)

    def answers(x, index):
        valid, label, tag = raw[x]
        code = tag & 7 if tag >> k == index else 0
        ans = [label]  # weight one
        for j in range(k):
            v = (code >> j) & 1
            ans += [v, 1-v]*4 if valid else [label]*8
        return ans

    arrays = {x: [answers(x, i) for i in addresses] for x in Y + Z}
    for y, z in product(Y, Z):
        scores = [(sum(a)-sum(b), sum((1-u)*v for u, v in zip(a, b)))
                  for a, b in zip(arrays[y], arrays[z])]
        assert min(g for g, _ in scores) >= 1
        assert min(B for _, B in scores) == 0

    def side(x, i, parity):
        valid, _, tag = raw[x]
        return valid and tag >> k == i and (tag & 7).bit_count() % 2 == parity

    minima = []
    for i in addresses:
        U = [x for x in Y if side(x, i, 0)]
        V = [x for x in Z if side(x, i, 1)]
        assert U and V and all(x & 3 == 3 for x in U) and all(x & 3 != 3 for x in V)
        assert not any(all(y >> j & 1 for y in U) and
                       all(not z >> j & 1 for z in V) for j in range(2*n+2))
        delta = []
        for y, z in product(U, V):
            a, b = arrays[y][i-1], arrays[z][i-1]
            assert sum(a)-sum(b) == 1
            delta.append(sum((1-u)*v for u, v in zip(a, b)))
        minima.append(min(delta))
    mixes = 0
    for weights in product(range(12), repeat=3):
        if not sum(weights):
            continue
        assert max(w*B for w, B in zip(weights, minima)) > sum(weights)
        mixes += 1
    print("pooling", len(Y)*len(Z), "extremal pairs, minima", minima, "mixtures", mixes)


def diagonal():
    checks = 0
    for t in range(1, 9):
        words = list(product((0, 1), repeat=t))
        counts = lambda x, marker, v: tuple(x + marker + j for j in v)
        eligible = lambda a, b: all(i != j+1 for i, j in zip(a, b))
        for v in words:
            assert counts(1, 0, v) == counts(0, 1, v)
            assert eligible(v, v)
        for v, w in combinations(words, 2):
            assert not (eligible(v, w) and eligible(w, v))
            checks += 1
    print("diagonal conflicts", checks)


if __name__ == "__main__":
    walks()
    group_tests()
    pooling()
    diagonal()
