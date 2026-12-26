"""Finite adverse checks of the corrected-cell argument. Standard library only."""
from itertools import product

# Words are sets of coordinates. Truth tables are sets of words.
X = range(8)
ALL = 255


def table(pred):
    return sum(1 << x for x in X if pred(x))


def holds(t, x):
    return (t >> x) & 1


def entries(t):
    return (x for x in X if holds(t, x))


def subsets(mask):
    sub = mask
    while True:
        yield sub
        if not sub:
            return
        sub = (sub - 1) & mask


UP = [table(lambda y: x & y == x) for x in X]
DOWN = [table(lambda y: x & y == y) for x in X]
MONO = frozenset(t for t in range(256)
                 if all(not UP[x] & ~t for x in entries(t)))
assert len(MONO) == 20


def enabled_bits(t, j):
    # Union over guesses of enable(x) AND t(x with j set to the guess).
    out = 0
    for x in X:
        for ones in subsets(j):
            if x & ones == ones and holds(t, (x & ~j) | ones):
                out |= 1 << x
    return out


ENABLED = [[enabled_bits(t, j) for t in range(256)] for j in X]


def checks_on_cube():
    sources = lists = pairs = faces = exits = 0
    for a, b, guard in product(MONO, repeat=3):
        f = a | (b & ~guard)
        if a & ~b or f not in MONO:
            continue
        sources += 1
        s = b ^ a
        yes, no = s & f, s & ~f
        assert yes == s & ~guard and no == s & guard
        # All guard-valid lists, including entries away from the cell.
        ins = [table(lambda y: holds(a, y | z)) for z in X]
        rem = [table(lambda y: holds(b, y & w)) for w in X]
        for high in subsets(guard):
            lists += 1
            caught, con = 0, ALL
            for z in entries(high):
                caught |= UP[z]
                con &= ins[z]
            assert not f & ~con and not (caught & no & con)
        for low in subsets(ALL ^ guard):
            lists += 1
            caught, dis = 0, 0
            for w in entries(low):
                caught |= DOWN[w]
                dis |= rem[w]
            assert not dis & ~f and not (caught & yes & ~dis)

        for x, y in product(entries(yes), entries(no)):
            assert x & y not in (x, y)
            # Each one-bit path toward the join or meet must leave S
            # at or before the guard changes. Check every such edge.
            for v in X:
                for i in (1, 2, 4):
                    if v & i:
                        continue
                    h = v | i
                    if holds(guard, v) or not holds(guard, h):
                        continue
                    if x & v == x and h | (x | y) == x | y:
                        assert holds(a, h)
                        exits += 1
                    if h | y == y and (x & y) & v == (x & y):
                        assert not holds(b, v)
                        exits += 1

        for p, q in product(MONO, repeat=2):
            pairs += 1
            cell = s & p & ~q
            # On a guessed face the local bit must equal f on the cell.
            # Elsewhere let it take either worst possible value, even
            # allowing nonmonotone leakage. The OR is increasing in it.
            must, may = cell & f, ALL ^ (cell & ~f)
            for apply in ENABLED:
                faces += 1
                assert not must & ~apply[b & p & must]
                assert not no & ~q & apply[b & p & may]

    assert sources == 2288 and exits
    print("sources, single lists, mask pairs, guessed sets, exit edges",
          sources, lists, pairs, faces, exits)


def specific_examples():
    # x1 is the answer and x2 is the guard. x3 is irrelevant.
    x1, x2 = (table(lambda x: x & i) for i in (1, 2))
    a, b, guard = x1 & x2, x1 | x2, x2
    s = b ^ a
    # Unit nonnegative test x2 with cutoff one. At word 1 the score
    # is strictly below cutoff, at incomparable word 2 it is a tie.
    assert holds(s, 1) and holds(s, 2)
    assert not holds(guard, 1) and holds(guard, 2)
    # One row and column with P=1,Q=0. Guess x2. Zero branch gives 1
    # and one branch gives 0 (empty lists). Dropping B admits word 2.
    wrong_zero = 2 & ~2
    assert wrong_zero == 0 and not holds(b, wrong_zero)
    assert ENABLED[2][b & ~guard] == x1
    assert holds(ENABLED[2][ALL ^ guard], 2)
    # P=x1,Q=0 with T=0 and empty lists. Omitting P leaks at word 2.
    assert not (s & x1 & guard)
    assert holds(b, 2) and not holds(b & x1, 2)
    # Reverse the two active labels with T=x1. Use lists outside
    # the masked part of S by requiring x3 for the high error and
    # excluding x3 for the low error, in distinct overlapping cells.
    x3 = table(lambda x: x & 4)
    masks_p, masks_q = (ALL, x3), (0, x3)
    acc = 0
    both = outside = empty = 0
    for p in masks_p:
        row = ALL
        for q in masks_q:
            cell = s & p & ~q
            zh, wl = cell & guard & ~x1, cell & ~guard & x1
            both += bool(zh and wl)
            empty += not cell
            z, w = 2, 5
            assert not zh & ~UP[z] and not wl & ~DOWN[w]
            assert holds(guard, z) and not holds(guard, w)
            outside += bool(zh and not holds(cell, z))
            outside += bool(wl and not holds(cell, w))
            upper = b & table(lambda x: holds(a, x | z))
            lower = a | table(lambda x: holds(b, x & w))
            branch = (upper & ~x1) | (lower & x1)
            signal = q | (p & branch)
            assert signal == q | (p & x1)
            row &= signal
        acc |= row
    assert both == 3 and outside == 2 and empty == 1
    assert a | (b & acc) == x1
    # A redundant switch with many shared uses. Only the low three
    # coordinates are accessed, so padding by unused inputs is inert.
    for frozen in (0, ALL, ALL ^ guard):
        val = x1
        for _ in range(50):
            val |= x1 & frozen
        assert val == x1
    print("both error types, outside witnesses, empty cells", both, outside, empty)


def constant_masks():
    # S is precisely the second layer. The two true pairs and the
    # selected two false pairs have equal degree in every coordinate.
    yes, no = (3, 12), (5, 10)
    for x in range(16):
        a, b = x.bit_count() >= 3, x.bit_count() >= 2
        g = bool(x & 3) and bool(x & 12)
        f = x & 3 == 3 or x & 12 == 12
        assert f == (a or (b and not g))
        if x in yes + no:
            assert b and not a and (f == (x in yes))
    for i in range(4):
        assert sum(holds(x, i) for x in yes) == sum(holds(x, i) for x in no) == 1
    print("constant masks, empty lists: balanced pair obstruction checked")


def kind(pos, crossing):
    if pos == crossing:
        return "bit"
    if pos // 3 == crossing // 3:
        return "one"
    if pos % 3 == crossing % 3:
        return "zero"
    return "free"


def grid():
    totals = []
    for marked in range(512):
        total = 0
        for c in range(9):
            free = sum(holds(marked, t) for t in range(9) if kind(t, c) == "free")
            total += 1 << (4 + holds(marked, c) - free)
        totals.append(total)
    assert totals[0] == 144 and max(totals[1:]) == 128

    # An integer p denotes p / 2**200. Test at the boundary and
    # one unit to each side, with signs, zeros and tied magnitudes.
    m = 1 << 200
    raw = range(27)
    weights = (
        [0] * 27,
        [1] * 27,
        [(-1)**t * (m + t % 3 - 1) for t in raw],
        [m if t == 4 else -m - 1 if t == 23 else 0 for t in raw],
        [(-1)**(t // 3) * (1 << (8*t)) for t in raw],
    )
    cases = ties = 0
    totals = [0] * len(weights)
    best = None
    for cross in product(range(9), repeat=3):
        labels = [kind(t % 9, cross[t // 9]) for t in raw]
        cost = 0
        for idx, w in enumerate(weights):
            deficit = d = 0
            order = []
            for t in sorted(raw, key=lambda t: -abs(w[t])):
                if labels[t] == "bit":
                    order.append(t // 9)
                    deficit += 1
                if labels[t] == "free":
                    deficit -= 1
                d = max(d, deficit)
            j = sum(1 << i for i in order[:d])
            cost += 2**d
            totals[idx] += 2**d
            lo = sum(min(0, w[t]) for t in raw if labels[t] == "free")
            hi = sum(max(0, w[t]) for t in raw if labels[t] == "free")
            base = sum(w[t] for t in raw if labels[t] == "one")
            for ones in subsets(j):
                scores = [base + sum(w[9*i+cross[i]] for i in range(3) if holds(x, i))
                          for x in X if x & j == ones]
                boundary = min(scores) + hi
                assert max(scores) + lo <= boundary
                for threshold in (boundary - 1, boundary, boundary + 1):
                    use_high = boundary >= threshold
                    fill = [t for t in raw if labels[t] == "free" and (w[t] > 0) == use_high]
                    offset = sum(w[t] for t in fill)
                    assert all((score + offset >= threshold) == use_high for score in scores)
                    ties += threshold == boundary
                    cases += 1
        best = cost if best is None else min(best, cost)
    assert sum(totals) <= 73 * len(weights) * 729
    print("prefix patterns, worst nonempty scaled total", 512, 128)
    print("cutoffs, ties, costs summed over 729 grids, best joint cost",
          cases, ties, totals, best)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run without Python optimization")
    checks_on_cube()
    specific_examples()
    constant_masks()
    grid()
