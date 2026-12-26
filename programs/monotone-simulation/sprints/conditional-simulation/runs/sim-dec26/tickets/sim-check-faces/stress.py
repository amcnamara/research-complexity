"""Finite structural controls for the window review. Run without -O."""
from itertools import product


def upsets(n):
    for mask in range(1 << (1 << n)):
        if all(mask >> (x | (1 << i)) & 1 for x in range(1 << n)
               if mask >> x & 1 for i in range(n)):
            yield mask


def check_table(n, rows, rule):
    """Each two-bit child votes with its first bit.

    Charge the minimum positive-part overlap over all pivotal contexts.
    This tests the numerical hypothesis of the quota proof. The literal's
    intrinsic circuit width is zero regardless of this contextual charge.
    """
    words = range(1 << (2*n))
    accepted = [rule([(x >> (2*i)) & 1 for i in range(n)]) for x in words]
    tables = []
    for i in range(n):
        bit = 1 << (2*i)
        tables.append([(x, x + 2*bit, x + bit, x + 3*bit) for x in words
                       if not x & (3*bit) and not accepted[x] and accepted[x+bit]])
        assert tables[-1]
    yes = [x for x in words if accepted[x]]
    no = [x for x in words if not accepted[x]]
    tested = positive = full = 0
    for rank in rows:
        prices = [max(0, min(max(rank[a], rank[b]) - min(rank[c], rank[d])
                             for a, b, c, d in contexts)) for contexts in tables]
        p, t = min(rank[x] for x in yes), max(rank[x] for x in no)
        assert sum(prices) <= max(0, t-p)
        positive += any(prices)
        full += all(prices)
        tested += 1
    return tested, positive, full


def tables():
    # All isotone tables with values in {0,1,2} on two two-bit children.
    masks = list(upsets(4))
    nested = [(a, b) for a in masks for b in masks if a & b == b]
    assert (len(masks), len(nested)) == (168, 7581)
    pairs = [[(a >> x & 1) + (b >> x & 1) for x in range(16)] for a, b in nested]
    for k in (1, 2):
        print("two children, quota", k, check_table(2, pairs, lambda v: sum(v) >= k))

    # On three children, sum three increasing predicates of the three second
    # bits and add a gate on the votes. Include nonadditive ranks and ties.
    predicates = list(upsets(3))
    assert len(predicates) == 20
    indices = [sum((x >> (2*i+1) & 1) << i for i in range(3)) for x in range(64)]
    rows = []
    for terms in product(predicates, repeat=3):
        r = [sum(m >> i & 1 for m in terms) for i in range(8)]
        for coupled in (False, True):
            rows.append([r[i] + int(coupled and x & 21 == 21) for x, i in enumerate(indices)])
    for k in (1, 2, 3):
        print("three children, quota", k, check_table(3, rows, lambda v: sum(v) >= k))
    for name, rule in (("AND of OR and literal", lambda v: (v[0] or v[1]) and v[2]),
                       ("OR of AND and literal", lambda v: v[0] or (v[1] and v[2]))):
        print(name, check_table(3, rows, rule))


# Surrogate with four graph bits, two two-bit children in each branch and
# 24 ignored bits. Every graph used in this control has a fixed label.
N, P, A, U, V = 36, 12, 12, 4, 4
IGN = N - A
# Only the first ignored bit and the conjunction of all ignored bits
# matter. Evaluate all raw inputs modulo that exact equivalence.
CLASSES = [(0, 0), (1, 0), (1, 1)]
WORDS = [(x, first, full) for first, full in CLASSES for x in range(1 << A)]
ONES = (1 << len(WORDS)) - 1


def packed(test):
    return int("".join(str(int(bool(test(*row)))) for row in reversed(WORDS)), 2)


INPUT = [packed(lambda x, f, h: x >> i & 1) for i in range(A)]
INPUT += [packed(lambda x, f, h: f), packed(lambda x, f, h: h)]


def graph(g):
    return g & 3 == 3 or g & 13 == 13


def label(x):
    return graph(x & 15) + bool(x & 80) + (x & 1280 == 1280) >= 2


def circuit(order):
    # First child votes with bit 4 and second with bit 6. The analogous
    # right votes are bits 8 and 10. Internally use the full 24-input AND
    # as one precomputed wire at a fixed additional price of 23 gates.
    gates = []

    def add(op, a, b=None):
        gates.append((op, a, b))
        return len(INPUT) + len(gates) - 1

    def meet(a, b):
        return add("&", a, b)

    def join(a, b):
        return add("|", a, b)

    def inv(a):
        return add("!", a)

    g = meet(0, join(1, meet(2, 3)))
    x, y = join(4, 6), meet(8, 10)
    root = join(meet(x, y), meet(join(x, y), g))
    if order:
        # At a no graph with X low, the transcript can hide the right auxiliaries.
        mask = join(g, x) if 9 in order or 11 in order else None
        probes = []
        for i in order:
            v = meet(mask, i) if i in (9, 11) else i
            probes.append((v, inv(v)))
        for v, w in probes:
            root = join(meet(root, v), meet(root, w))
        # Nested NOTs. The frozen source may answer incorrectly below
        # the first disagreement in its address.
        z = join(probes[0][1], probes[-1][1])
        nz = inv(z)
        root = join(meet(root, z), meet(root, nz))
    # Deliberately wrong on some words above the middle third.
    return gates, join(root, meet(13, 0))


def evaluate(dag, target=None):
    gates, end = dag
    wires, addr, paid = INPUT.copy(), [], IGN - 1
    for op, a, b in gates:
        if op == "!":
            addr.append(wires[a])
            if target is None:
                w = ONES ^ wires[a]
                paid += 1
            else:
                w = 0 if target[len(addr)-1] else ONES
        else:
            paid += 1
            w = wires[a] & wires[b] if op == "&" else wires[a] | wires[b]
        wires.append(w)
    if target is None:
        return addr + [wires[end]], paid
    result = wires[end] if target[-1] else ONES
    for bit, w in reversed(list(zip(target[:-1], addr, strict=True))):
        result = w & result if bit else w | result
        paid += 1
    return result, paid


def split(wires):
    # Partition the raw input classes by attained key, in order.
    groups = {(): ONES}
    for wire in wires:
        groups = {k + (b,): m & part for k, m in groups.items()
                  for b, part in enumerate((ONES ^ wire, wire)) if m & part}
    return groups


def ranks(dag, groups, domain, size):
    rows = [(k, mask & domain) for k, mask in groups.items() if mask & domain]
    rank = [0]
    for ((a, _), (b, _)) in zip(rows, rows[1:]):
        rank.append(rank[-1] + (a[-1] > b[-1]))
    scores = [2*r + key[-1] for r, (key, _) in zip(rank, rows)]
    assert scores == sorted(scores)
    # Every nonempty cut has a first key. Compare each suffix directly,
    # including those not selected by any score threshold.
    suffix = 0
    for k, mask in reversed(rows):
        suffix |= mask
        computed, price = evaluate(dag, k)
        assert price == size and computed & domain == suffix
    return {k: r for (k, _), r in zip(rows, rank)}, len(set(rank))


def windows():
    good = packed(lambda x, f, h: label(x))
    # Test one below, exactly at and beyond the threshold. Brute force
    # every ignored count against every required variation on both sides.
    cases = []
    rejected = 0
    for a, b in product(range(4), range(2, 5)):
        if a > b:
            continue
        kept = [g for g in range(16) if a <= g.bit_count() <= b]
        c = min(g.bit_count() for g in kept if graph(g))
        e = max(g.bit_count() for g in kept if not graph(g))
        needs = {g.bit_count() + up + V - down for g in kept
                 for up in range(1 + (U if g.bit_count() <= e else 0))
                 for down in range(1 + (V if c <= g.bit_count() else 0))}
        width = b-a+1 + max(0, V-c+a) + max(0, U-b+e)
        for d in range(8, 14):
            counts = [r for r in range(IGN+1) if all(P <= r+t < P+d for t in needs)]
            assert bool(counts) == (width <= d)
            if not counts:
                rejected += 1
                continue
            r = P-a + max(0, V-c+a) - V
            assert r == counts[0] and 0 < r < IGN
            cases.append((d, kept, e))
    # The cases and the first-r ignored positions are fixed before any DAG.
    results = []
    distinct = tails = 0
    for order in ((), (5, 7, 9, 11, 0, 12), (12, 0, 9, 11, 5, 7),
                  (13, 12, 5, 1, 11, 3), (2, 1, 12), (0, 1, 5, 7, 9, 11, 12),
                  (1, 0, 9, 11, 5, 7)):
        dag = circuit(order)
        wires, budget = evaluate(dag)
        assert wires[-1] != good
        groups = split(wires)
        keys = {g: tuple((w >> (g + (15 << 8) + (1 << A))) & 1 for w in wires)
                for g in range(16)}
        cached = {}
        for d, kept, e in cases:
            if d not in cached:
                def possible(x, first, full):
                    low, high = (IGN, IGN) if full else (first, IGN-1)
                    return x.bit_count()+low < P+d and P <= x.bit_count()+high

                domain = packed(possible)
                assert not (wires[-1] ^ good) & domain
                rr, m = ranks(dag, groups, domain, budget)
                cached[d] = rr, m
            rr, m = cached[d]
            face = sum(1 << (g + (15 << 8) + (1 << A)) for g in kept)
            ff, mi = ranks(dag, groups, face, budget)
            assert set(ff) == {keys[g] for g in kept} <= rr.keys()

            def rank(g, x, y):
                raw = g + (x << 4) + (y << 8) + (1 << A)
                return rr[tuple(w >> raw & 1 for w in wires)]

            def overlap(seq, pred):
                assert seq[0] == min(seq) and seq[15] == max(seq)
                t = max(val for i, val in enumerate(seq) if not pred(i))
                p = min(val for i, val in enumerate(seq) if pred(i))
                return max(t-p, 0)

            # Include all pivotal contexts on one mixed-weight no graph
            # so the two prices can also be charged on the product.
            vote_x = lambda x: bool(x & 5)
            vote_y = lambda y: y & 5 == 5
            h = next(g for g in kept if not graph(g) and g.bit_count() == e)
            xs = [(g, 15) for g in kept if not graph(g)]
            ys = [(g, 0) for g in kept if graph(g)]
            xs += [(h, y) for y in range(16) if vote_y(y)]
            ys += [(h, x) for x in range(16) if vote_x(x)]
            dx = min(overlap([rank(g, x, y) for x in range(16)], vote_x) for g, y in xs)
            dy = min(overlap([rank(g, x, y) for y in range(16)], vote_y) for g, x in ys)
            for g in kept:
                r = rr[keys[g]]
                assert (r >= dy if graph(g) else r+dx < m)
            assert mi + dx + dy <= m
            tails += rr[min(ff)] < dy or rr[max(ff)]+dx >= m
            if mi > 1:
                first = min(k for k in ff if k[-1])
                last = max(k for k in ff if not k[-1])
                assert first < last and rr[first] + mi - 1 <= rr[last]
                c = min(g.bit_count() for g in kept if graph(g))
                above = all(g.bit_count() != c for g in kept if keys[g] == first)
                below = all(g.bit_count() != e for g in kept if keys[g] == last)
                distinct += above or below
            results.append((mi, dx, dy, len(rr), len(wires)-1,
                            len({k[:-1] for k in rr})))
    assert distinct and tails
    print("extreme row away from weight extreme, external tails", distinct, tails)
    print("window tuples rejected, accepted before DAG choice", rejected, len(cases))
    print("circuit cases, no drops, both charges positive, missing codes, double labels",
          len(results), sum(j == 1 for j, *_ in results),
          sum(min(x, y) > 0 for _, x, y, *_ in results),
          sum(n < 2**q for *_, q, n in results),
          sum(k > n for *_, k, q, n in results))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions must be enabled")
    tables()
    windows()
