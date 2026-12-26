"""Independent finite controls for the two boundaries and state normalizations."""
from collections import Counter
from itertools import product
from math import prod

DEGREES = (0, 1, 2, 4)
K = 4
UNIT = 1 << 32  # scale per vertex for both masses and the contrast control
VERTICES = frozenset(range(7))


def endpoints(edges, piece):
    return {e: next(iter(piece & e)) for e in edges if len(piece & e) == 1}


def classify(edges, piece, d):
    """Compute components directly in the induced graph, including invalid ones."""
    boundary = endpoints(edges, piece)
    live = {v for v in piece if d[v]}
    blocks, short, closed = set(), False, 0
    while live:
        component = {live.pop()}
        while True:
            extra = {v for e in edges if e & component for v in e & live}
            if not extra:
                break
            component.update(extra)
            live -= extra
        size = sum(d[v] for v in component)
        contacts = frozenset(e for e, v in boundary.items() if v in component)
        if contacts:
            blocks.add((contacts, min(size, K)))
        else:
            short |= size < K
            closed += 1
    return frozenset(blocks), closed, short


def coarse(state):
    return frozenset(group for group, _ in state)


def merge(edge, left, right):
    kept = set()
    joined, size = set(), 0
    for group, amount in (*left, *right):
        if edge in group:
            joined.update(group-{edge})
            size += amount
        else:
            kept.add((group, amount))
    if joined:
        kept.add((frozenset(joined), min(size, K)))
    return frozenset(kept), int(not joined and size > 0), not joined and 0 < size < K


def masses(edges, hierarchy, counts):
    if isinstance(hierarchy, int):
        piece = frozenset([hierarchy])
    else:
        a, x, y = masses(edges, hierarchy[0], counts)
        b, z, w = masses(edges, hierarchy[1], counts)
        piece = a | b
        edge, = (e for e in edges if e & a and e & b)
        fine, rough = Counter(), Counter()
        for l, r in product(x, z):
            s, c, failed = merge(edge, l, r)
            if failed:
                counts["rejections"] += 1
                continue
            delta = sum(k for _, k in (*l, *r))-sum(k for _, k in s)-K*c
            assert delta >= 0
            counts["strict"] += int(delta > 0)
            counts["two open"] += int(len(s) == 2)
            counts["closures"] += c
            fine[s] += x[l]*z[r]
        for l, r in product(y, w):
            # No rejection for the pinned coarse weights.
            generic = lambda g: frozenset((block, K) for block in g)
            s, c, _ = merge(edge, generic(l), generic(r))
            assert y[l]*w[r] % 4**(K*c) == 0
            rough[coarse(s)] += y[l]*w[r] // 4**(K*c)

    # Rebuild the full masks on this piece for comparison with *both* recursions.
    direct, all_marks = Counter(), Counter()
    for degrees in product(DEGREES, repeat=len(piece)):
        state, closed, bad = classify(edges, piece, dict(zip(piece, degrees)))
        total = sum(degrees)
        if not bad:
            direct[state] += 1 << (32*len(piece)-8*total)
        all_marks[coarse(state)] += 1 << (32*len(piece)-6*total-2*K*closed)
    if len(piece) > 1:
        assert direct == fine and all_marks == rough
    return piece, direct, all_marks


def transfer(edges, piece, r, pattern):
    """Use raw integer message passing and compare with a full-rank formula."""
    ext = endpoints(edges, piece)
    start, end = ext.values()
    assert start != end
    # Every original rooted tree has seven internal vertices and eight leaves.
    # A deterministic leaf transmits its bit. The hidden internal indices are
    # summed. Each internal factor is UNIT plus the indicator of a zero sum.
    bits = {i: (2 if i == 0 else 3)-sum(i in e for e in edges) for i in VERTICES}
    assert sum(bits.values()) == 8 and min(bits.values()) >= 0
    offset = {i: bits[i]*((pattern >> i) & 1) for i in piece}

    def message(i, parent, t):
        kids = [next(iter(e-{i})) for e in edges if i in e and e <= piece
                and parent not in e]
        tables = [message(j, i, t) for j in kids]
        ans = [0]*r
        for vals in product(range(r), repeat=len(kids)):
            value = prod(table[k] for table, k in zip(tables, vals))
            shift = sum(vals)+offset[i]+t*(i == end)
            for s in range(r):
                ans[s] += value*(UNIT+int((s+shift) % r == 0))
        return ans

    # Every proper set of active constraints is independent. The full set
    # leaves a permutation matrix on the two exposed edges.
    flat = ((r*UNIT+1)**len(piece)-1)//r
    rows = [[entry-flat for entry in message(start, -1, t)] for t in range(r)]
    for row in rows + list(zip(*rows)):
        assert set(row) == {0, 1} and sum(row) == 1


def test(name, pairs, hierarchy, five):
    edges = list(map(frozenset, pairs))
    counts = Counter()
    whole, exact, rough = masses(edges, hierarchy, counts)
    assert whole == VERTICES and set(exact) == set(rough) == {frozenset()}
    for mass in (exact, rough):
        assert UNIT**7 < sum(mass.values()) < 2*UNIT**7
    assert all(counts[k] for k in ["rejections", "strict", "two open", "closures"])
    for r, pattern in product((3, 8, 17), (0, 37, 127)):
        transfer(edges, frozenset(five), r, pattern)
    print(name, dict(counts), "full-rank transfers", 9)


if __name__ == "__main__":
    test("comb", [(i, i+1) for i in range(6)],
         ((0, ((1, 2), (3, (4, 5)))), 6), [1, 2, 3, 4, 5])
    test("balanced", [((i-1)//2, i) for i in range(1, 7)],
         (((((3, 1), 0), (2, 5)), 4), 6), [0, 1, 2, 3, 5])
