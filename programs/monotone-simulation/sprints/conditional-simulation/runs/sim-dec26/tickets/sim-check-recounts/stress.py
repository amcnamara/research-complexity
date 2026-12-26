"""Small positive-test and loss checks. Python 3 standard library only."""

from collections import Counter
from itertools import combinations_with_replacement, product


def suffixes():
    """Truth vectors on two input bits. The final gate is the output."""
    full = 15
    sources = [0, full, 12, 10]
    counts = Counter()

    def evaluate(dag, boundary=None):
        values = sources[:]
        address = []
        used = 0
        for op, a, b in dag:
            x = values[a]
            if op == "~":
                value = full ^ x if boundary is None else full * (1 - boundary[len(address)])
                address.append(x)
            else:
                used += 1
                value = x & values[b] if op == "&" else x | values[b]
            values.append(value)
        return address, values[-1], used

    def check(dag):
        addr, ans, _ = evaluate(dag)
        keys = [tuple(v >> i & 1 for v in addr + [ans]) for i in range(4)]
        counts["circuits"] += 1
        for b in sorted(set(keys)):
            frozen, last, size = evaluate(dag, b)
            out = last if b[-1] else full
            for x, bit in reversed(list(zip(frozen, b[:-1]))):
                out = x & out if bit else x | out
                size += 1
            assert size == len(dag)
            assert out == sum(1 << i for i, key in enumerate(keys) if key >= b)
            counts["cuts"] += 1

    def visit(dag):
        check(dag)
        if len(dag) < 3:
            wires = range(len(sources) + len(dag))
            for a in wires:
                visit(dag + [("~", a, None)])
            for a, b in combinations_with_replacement(wires, 2):
                for op in "&|":
                    visit(dag + [(op, a, b)])

    visit([])
    print("suffixes", dict(counts))


def markers(scores):
    """Enter each retained stretch via the first score in that stretch."""
    cuts = ([], [])
    bit = 0
    for score in scores:
        if score % 2 != bit:
            bit = 1 - bit
            cuts[bit].append(score)
    return cuts


def value(cuts, score):
    return sum(cut <= score for cut in cuts)


def omissions():
    lists = ties = 0
    for n in range(1, 9):
        for bits in product(range(2), repeat=n):
            # Absolute changes from an initial zero give the full scores.
            scores = []
            for f in bits:
                z = scores[-1] if scores else 0
                scores.append(z + (z % 2 != f))
            for mask in range(1, 1 << n):
                kept = [s for i, s in enumerate(scores) if mask >> i & 1]
                even, odd = markers(kept)
                lists += 1
                ties += len(kept) != len(set(kept))
                assert len(even) <= len(odd) <= len(even) + 1
                drops = 0
                prev = 0
                for s in kept:
                    drops += prev > s % 2
                    prev = s % 2
                    assert value(even, s) == drops
                    assert value(odd, s) == drops + prev
                for cuts in even, odd:
                    for z in range(max(scores) + 1):
                        assert 0 <= value(cuts, z+2) - value(cuts, z) <= 1
    # Distinct final keys with equal score in two incomparable sublists.
    assert value(markers([1, 2])[0], 2) == 1
    assert value(markers([2])[0], 2) == 0
    print("omissions", lists, "with tied scores", ties)


# Two 3-bit words, one enable, 200 ignored inputs, 13 external fixed pins.
# These are toy functions, not instances of the K3 family.
D = 200
B = 95
EXTRA = 12
AUX = EXTRA + 1
ROWS = list(product(range(8), range(8), range(2)))


def vote(g):
    a, b, on = g
    return (a | (b * on)) & 1


def weight(g):
    return sum(x.bit_count() for x in g)


def rank(g, t, high):
    a, b, on = g
    k = (a >> 1).bit_count() + (on or high) * (b >> 1).bit_count()
    bonus = int(high and on and a & b & 1)
    base = int(t + 3*k + bonus >= B)
    if high:
        return base + (EXTRA if vote(g) else min(t, EXTRA))
    return base + (min(max(t-140, 0), EXTRA) if vote(g) else 0)


def trial(high, offsets, lo, hi, counts):
    # The external pins make each rank attainable with both answers.
    # Use min(rank, pin weight) for high and max(rank, pin weight) for low.
    c = AUX if high else 0
    n = 7 + D + AUX
    ws = [B + c + o for o in offsets]
    assert all(n <= 3*w <= 2*n for w in ws)
    drifts = [max(rank(g, D, high)-rank(g, 0, high) for g in ROWS if vote(g) == f)
              for f in (0, 1)]
    assert drifts == ([13, 1] if high else [1, 13])
    delta = min(drifts)

    def ref(g, w):
        return w - c - weight(g)

    def score(g, t):
        assert 0 <= t <= D
        return 2 * rank(g, t, high) + vote(g)

    layers = {w: markers(sorted(score(g, ref(g, w)) for g in ROWS)) for w in ws}
    R = sum(len(e) for e, _ in layers.values())
    h = len(ws)
    gamma_num = 2*h - R - (2*(hi-lo+1)-1)*delta
    P = {g: sum(value(e, score(g, ref(g, w))) for w, (e, _) in layers.items())
         for g in ROWS}
    assert all(0 <= v <= R for v in P.values())
    p = hi if high else lo

    def actual(g):
        on = g[2]
        return sum(value(o, score(g, w-c-on-g[1-on].bit_count()-p))
                   for w, (_, o) in layers.items())

    act = {g: actual(g) for g in ROWS}
    words = [a for a in range(8) if lo <= a.bit_count() <= hi]
    pairs = [(a, b) for a, b in product(words, repeat=2) if a & 1 and not b & 1]
    if gamma_num > 0 and pairs:
        # Fix the other pair before evaluating a whole vector of pivot gaps.
        tests = set()
        for other in pairs:
            for stage in (0, 1):
                fixed = other[stage]  # Later yes at stage zero, earlier no at stage one.
                for w, (_, cuts) in layers.items():
                    t = w-c-stage-fixed.bit_count()-p
                    scores = [score((fixed, i, 1) if stage else (i, fixed, 0), t)
                              for i in range(8)]
                    for cut in cuts:
                        tests.add(tuple((scores[a] >= cut) - (scores[b] >= cut)
                                        for a, b in pairs))
        # Include point masses, correlated distributions and extremely skewed laws.
        for seed in range(len(pairs)):
            for law in ([int(i == seed) for i in range(len(pairs))],
                        [10**80 if i == seed else i+1 for i in range(len(pairs))]):
                best = max(sum(x*y for x, y in zip(law, test)) for test in tests)
                assert best * 2 * (h+R) >= gamma_num * sum(law)
                counts["laws"] += 1

    for (a, b), (x, z) in product(pairs, repeat=2):
        Y, N = ((a, x, 0), (b, x, 1)), ((b, x, 0), (b, z, 1))
        bridge = P[N[0]] - P[Y[1]]
        assert bridge <= delta
        gap = 0
        for y, no in zip(Y, N):
            assert act[y] >= P[y] + h - high*(hi-lo)*delta
            assert act[no] <= P[no] + (1-high)*(hi-lo)*delta
            gap += act[y] - act[no]
        assert gap >= gamma_num
        counts["tuples"] += 1
        counts["reversed"] += bridge > 0
        counts["positive"] += gamma_num > 0
        counts["tight_positive"] += gap == gamma_num > 0
        if (a, b, x, z) == (1, 6, 1, 6) and (lo, hi) == (1, 2) and h == 3:
            assert (R, bridge, gap, gamma_num) == (2, 1, 1, 1)
            print("high" if high else "low", offsets, "P",
                  [P[g] for g in (Y[0], N[0], Y[1], N[1])],
                  "votes", [act[g] for g in (Y[0], N[0], Y[1], N[1])])


def pivots():
    for high in (0, 1):
        scores = {f: set() for f in (0, 1)}
        for g in ROWS:
            for t in (0, D):
                r = rank(g, t, high)
                for a in range(AUX+1):
                    scores[vote(g)].add(min(r, a) if high else max(r, a))
        assert all(rs == set(range(AUX+1)) for rs in scores.values())
        chosen = (-3, -2, 2) if high else (-8, -4, -3)
        counts = Counter()
        for offsets in (chosen, (-8,), (-4, 2), tuple(range(-9, 5)), (-10, -6, -3, 0, 5)):
            for lo, hi in combinations_with_replacement(range(4), 2):
                trial(high, offsets, lo, hi, counts)
        assert all(counts.values())
        print("high" if high else "low", dict(counts))


def threshold():
    # The three bit tests for majority have mean gap at least 1/3.
    # Use g=3/10 so that the repetition ceiling is nontrivial.
    yes = [x for x in range(8) if x.bit_count() >= 2]
    no = [x for x in range(8) if x.bit_count() < 2]
    pairs = list(product(yes, no))
    bits = [[x >> i & 1 for x in range(8)] for i in range(3)]
    gaps = [[test[y]-test[n] for y, n in pairs] for test in bits]
    assert min(map(min, gaps)) == -1
    T = (8 * 4 * 100 + 8) // 9
    weights = [1] * len(pairs)
    votes = []
    # Multiply all updated weights by 17*20 to stay in integer arithmetic.
    for _ in range(T):
        values = [sum(x*y for x, y in zip(d, weights)) for d in gaps]
        k = values.index(max(values))
        assert 10 * values[k] >= 3 * sum(weights)
        votes.append(bits[k])
        new = [w * 17**(1+b) * 20**(1-b) for w, b in zip(weights, gaps[k])]
        assert 400 * sum(new) <= 391 * 17 * 20 * sum(weights)
        weights = new
    assert sum(weights) < (17*20)**T
    totals = [sum(row[x] for row in votes) for x in range(8)]
    q = min(totals[x] for x in yes)
    assert max(totals[x] for x in no) < q
    for x in range(8):
        gates = 0
        unary = []
        for row in votes:
            bit = row[x]
            for i, prev in enumerate(unary):
                unary[i], bit = bit | prev, bit & prev
                gates += 2
            unary.append(bit)
        assert gates == T * (T-1)
        assert unary == [int(i < totals[x]) for i in range(T)]
        assert unary[q-1] == (x in yes)
    print("rounds, threshold, gates", T, q, gates)


if __name__ == "__main__":
    suffixes()
    omissions()
    pivots()
    threshold()
