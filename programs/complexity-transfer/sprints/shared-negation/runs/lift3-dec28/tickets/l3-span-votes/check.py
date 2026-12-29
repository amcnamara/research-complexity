"""Finite controls for span votes. Standard library only, no search for separators."""

from collections import Counter
from itertools import combinations, product
from math import comb
from random import Random


def members(bits):
    while bits:
        low = bits & -bits
        yield low.bit_length() - 1
        bits ^= low


def subsets(bits):
    sub = bits
    while True:
        yield sub
        if not sub:
            return
        sub = (sub - 1) & bits


def odd(bits):
    return bits.bit_count() % 2


def add(space, x):
    return space | frozenset(y ^ x for y in space)


def span(vectors, init=frozenset({0})):
    for x in vectors:
        init = add(init, x)
    return init


def signed_counts():
    # All subspaces in the binary plane, all binary row choices and initial spaces.
    spaces = (frozenset({0}), *(frozenset({0, x}) for x in (1, 2, 3)),
              frozenset(range(4)))
    joins = {(s, t): span(t, s) for s, t in product(spaces, repeat=2)}
    count = 0
    for n in range(1, 4):
        for initial in spaces:
            r = 3 - len(initial).bit_length()
            bound = sum(comb(n - 1, j) for j in range(r))
            for rows in product(tuple(product(spaces, repeat=2)), repeat=n):
                gap = Counter()
                for bits in range(1 << n):
                    space = initial
                    for i, row in enumerate(rows):
                        space = joins[space, row[bits >> i & 1]]
                    gap[space] += (-1) ** odd(bits)
                # Optimize over all binary readouts by taking the positive terms.
                assert sum(gap.values()) == 0
                assert sum(max(0, x) for x in gap.values()) <= bound
                count += 1
    return count


class Host:
    def __init__(self, v, edges):
        self.v = v
        self.p = 16 * v
        self.edges = tuple(edges)
        self.all = (1 << self.p) - 1
        self.inc = [sum(1 << e for e, pair in enumerate(self.edges) if i in pair)
                    for i in range(v)]
        assert all(bits.bit_count() == 4 for bits in self.inc)
        self.address = [tuple(sorted(subsets(bits))) for bits in self.inc]
        self.rows = [65535 << (16 * i) for i in range(v)]
        self.ports = [{a: 1 << (16 * i + j) for j, a in enumerate(addresses)}
                      for i, addresses in enumerate(self.address)]
        self.allowed = {}
        for i, bits in enumerate(self.inc):
            for s in subsets(bits):
                for b in (0, 1):
                    self.allowed[i, s, b] = sum(port for a, port in self.ports[i].items()
                                                if odd(a & s) == b)

    def incidence(self, edges):
        return sum(odd(edges & row) << i for i, row in enumerate(self.inc))

    def assignment(self, x):
        return sum(self.ports[i][x & row] for i, row in enumerate(self.inc))

    def column(self, s, b):
        return sum(self.allowed[i, s & row, b >> i & 1]
                   for i, row in enumerate(self.inc))

    def touching(self, nodes):
        return sum(1 << e for e, pair in enumerate(self.edges)
                   if set(pair).intersection(nodes))

    def internal(self, nodes):
        return sum(1 << e for e, pair in enumerate(self.edges) if set(pair) <= nodes)


def grow(mask, available, target):
    assert not mask & available
    while mask.bit_count() < target:
        first = available & -available
        assert first
        mask |= first
        available ^= first
    return mask


def tiny_placements(g):
    # Encode all 1024 coherent assignments by bit sets to check upward membership.
    covers = [0] * g.p
    offsets = set()
    for x in range(1 << len(g.edges)):
        for j in members(g.assignment(x)):
            covers[j] |= 1 << x
        offsets.add(g.incidence(x) ^ 1)  # charge the first vertex
    assert offsets == {b for b in range(1 << g.v) if odd(b)}

    def contains(mask):
        possible = (1 << (1 << len(g.edges))) - 1
        for row in g.rows:
            any_tuple = 0
            for j in members(mask & row):
                any_tuple |= covers[j]
            possible &= any_tuple
        return bool(possible)

    count = 0
    default = 723
    x = g.assignment(default)
    for n in range(2, g.v + 1):
        for nodes in combinations(range(g.v), n):
            active = sum(1 << i for i in nodes)
            tree = g.internal(set(nodes)) & g.inc[nodes[0]]
            exterior = g.all ^ sum(g.rows[i] for i in nodes)
            for b in subsets(active):
                col = g.column(tree, b)
                mask = (col & ~exterior) | (x & exterior)
                for w in range(g.v + 7 * n, g.p - 8 * n + 1):
                    mask = grow(mask, exterior & ~mask, w)
                    assert mask.bit_count() == w and mask & ~col == 0
                    assert contains(mask) == (b not in offsets)
                    count += 1

    pairs = []
    for w in range(g.v, g.p - 16 + 1):
        base = x if w <= g.p - 30 else grow(x, g.all ^ x, w + 16)
        local_pairs = []
        for i in range(g.v):
            for e in members(g.inc[i]):
                a, b = g.edges[e]
                j = i ^ a ^ b
                rows = g.rows[i] | g.rows[j]
                if w <= g.p - 30:
                    pos = grow(x, g.all & ~(rows | x), w)
                    neg = (pos & ~g.rows[i]) | (g.assignment(default ^ (1 << e)) & g.rows[i])
                else:
                    if base & rows != rows or i > j:
                        continue
                    rhs = g.incidence(default & (1 << e))
                    pos = base & g.column(1 << e, rhs)
                    neg = base & g.column(1 << e, rhs ^ (1 << i))
                assert pos.bit_count() == neg.bit_count() == w
                assert contains(pos) and not contains(neg)
                assert not neg & ~g.column(1 << e, 1 << (j if default >> e & 1 else i))
                local_pairs.append((pos, neg))
                if w <= g.p - 30:
                    break
        assert len(local_pairs) >= (g.v if w <= g.p - 30 else 2 * g.v - 4)
        pairs.append((w, local_pairs))
    return count, pairs, covers


def cut_lists(g, u, high):
    # Every vertex subset is connected in the complete control graph.
    out = [(0, 1 << i) for i in range(g.v)]
    if not high:
        out.extend((1 << e, 1 << i) for e, pair in enumerate(g.edges) for i in pair)
    for t in range(1, (u // 8 if high else u) + 1):
        for group in combinations(range(g.v), t):
            nodes = set(group)
            edge_mask = g.internal(nodes) if high else g.touching(nodes)
            rows = sum(1 << i for i in nodes) if high else (1 << g.v) - 1
            out.extend((s, b) for s in subsets(edge_mask) for b in subsets(rows) if odd(b))
    return out


def clause_controls(g, covers):
    low = cut_lists(g, 2, False)
    high = cut_lists(g, 24, True)
    for cuts, m, limit, incidence in (
        (low, 8, 6 * g.v * 2**20, 11 * 2**20),
        (high, 3, 2 * g.v * 2**21, 2 * 2**21),
    ):
        assert len(cuts) <= limit
        touches = Counter()
        for s, b in cuts:
            clause = g.all ^ g.column(s, b)
            hits = 0
            for j in members(clause):
                hits |= covers[j]
            assert hits.bit_count() == 1 << len(g.edges)
            rows = [i for i, row in enumerate(g.rows) if row & clause]
            assert 1 <= len(rows) <= m
            touches.update(rows)
        assert max(touches.values()) <= incidence
    # For each dense column find a listed cut containing the whole column.
    # This also checks coverage for all its downward modifications.
    high_masks = {g.column(s, b) for s, b in high}
    columns = dense = 0
    for s in range(1 << len(g.edges)):
        for b in range(1 << g.v):
            if odd(b):
                col = g.column(s, b)
                columns += 1
                if col.bit_count() >= g.p - 24:
                    assert any(col & ~mask == 0 for mask in high_masks)
                    dense += 1
    return len(low), len(high), columns, dense


def localize():
    # K4,4. Two multiple rows, either adjacent or with four shared outside neighbors.
    g = Host(8, product(range(4), range(4, 8)))
    default = 0xACD3
    coherent = g.assignment(default)
    counts = []
    for multi, parts in (({0, 1}, ({0}, {1})), ({0, 4}, ({0, 4},))):
        touched = g.touching(multi)
        outside = sum(1 << i for i in range(g.v) if i not in multi)
        active = sum(g.rows[i] for i in multi)
        total = 0
        # All incident slopes, two choices outside, all odd demand patterns
        # compatible with the singleton tuples and nonempty multiple rows.
        for pattern in subsets(touched):
            for tail in (0, (1 << len(g.edges)) - 1 - touched):
                s = pattern | tail
                for flip in multi:
                    b = g.incidence(s & default) ^ (1 << flip)
                    col = g.column(s, b)
                    if not col & g.rows[flip]:
                        continue
                    mask = coherent & ~active
                    for i in multi:
                        mask = grow(mask, col & g.rows[i], mask.bit_count() + 2)
                    assert not mask & ~col and mask.bit_count() == g.v + 2
                    totals = 0
                    for part in parts:
                        local_s = s & g.touching(part)
                        part_rows = sum(1 << i for i in part)
                        local_b = (b & part_rows) | (g.incidence(local_s & default) & outside)
                        closed = part_rows | sum(1 << i for i in range(g.v)
                                                if i not in part and g.inc[i] & g.touching(part))
                        assert not local_b & ~closed
                        assert not mask & ~g.column(local_s, local_b)
                        totals ^= odd(local_b)
                    assert totals == 1
                    total += 1
        counts.append(total)
    return counts


def paired_spans(g, pairs, rng):
    checked = 0
    separated = 0
    for r in (1, 2, 3):
        for _ in range(20):
            labels = [rng.randrange(1 << r) if rng.randrange(8) == 0 else 0
                      for _ in range(g.p)]
            for w, tests in pairs:
                fails = 0
                for pos, neg in tests:
                    s, t = (span(labels[i] for i in members(x)) for x in (pos, neg))
                    fails += int(not s <= t)  # some target could separate
                    checked += 1
                assert fails <= (r if w <= g.p - 30 else 4 * r)
                separated += fails
    assert separated
    return checked, separated


def residuals(g, rng):
    count = reduced = 0
    for _ in range(80):
        x = g.assignment(rng.randrange(1 << len(g.edges)))
        menu = [tuple(rng.randrange(8) for _ in range(rng.randrange(1, 4)))
                if rng.randrange(4) else () for _ in range(g.p)]
        selected = {}
        s = span([])
        for i, row in enumerate(g.rows):
            for vec in menu[(row & x).bit_length() - 1]:
                if vec not in s:
                    selected[i] = vec
                    s = add(s, vec)
                    break
        exceptional = {i for i, row in enumerate(g.rows)
                       if any(vec not in s for p in members(row) for vec in menu[p])}
        for i in set(range(g.v)) - selected.keys():
            assert set(menu[(g.rows[i] & x).bit_length() - 1]) <= s
        for active in range(1, 1 << g.v):
            u = set(members(active))
            f = span(vec for p in members(x) if p // 16 not in u for vec in menu[p])
            rest = (vec for i in u - exceptional for p in members(g.rows[i]) for vec in menu[p])
            full = span(rest, f)
            k = len(u.intersection(selected))
            assert len(full) <= len(f) * 2**k
            reduced += bool(u - exceptional and k == 0)
            count += 1
    assert reduced
    return count, reduced


def batches(g):
    checked = nontrivial = 0
    for high, u in ((False, 0), (True, 24)):
        cuts = cut_lists(g, u, high)
        negatives = {g.column(s, b) for s, b in cuts}
        positives = {g.assignment(i) for i in range(0, 1 << len(g.edges), 109)}
        colors, occupied = [], []
        for s, b in cuts:
            clause = g.all ^ g.column(s, b)
            support = {i for i, row in enumerate(g.rows) if clause & row}
            for color, used in zip(colors, occupied):
                if not used.intersection(support):
                    used.update(support)
                    color.append(clause)
                    break
            else:
                colors.append([clause])
                occupied.append(support)

        for r in range(1, 5):
            groups = [color[i:i + r] for color in colors for i in range(0, len(color), r)]
            assert len(groups) * r <= len(cuts) + len(colors) * r
            nontrivial += sum(len(group) > 1 for group in groups)
            successes = Counter()
            for group in groups:
                labels = {}
                for i, clause in enumerate(group):
                    for port in members(clause):
                        assert port not in labels
                        labels[port] = 1 << i
                target = (1 << len(group)) - 1
                for word in positives | negatives:
                    enabled = {label for p, label in labels.items() if word >> p & 1}
                    vote = target in span(enabled)
                    assert vote == all(word & clause for clause in group)
                    successes[word] += vote
                    checked += 1
            b = len(groups)
            for word, yes in successes.items():
                correct = yes if word in positives else 2 * b - 1 - yes
                assert correct >= b  # add b-1 copies of constant false
    assert nontrivial
    return checked, nontrivial


def interval_positions():
    count = 0
    for v in range(5, 65):
        p = 16 * v
        for low in range(p - 16 + 1):
            depth = -1
            k = 0
            for top in range(max(low, v), p + 1):
                depth = max(depth, min(top - v, p - top))
                k = max(k, min((top - v) // 7, (p - top) // 8))
                u = min(top - v, p - low)
                assert depth == min(u, 15 * v // 2) and k >= u // 16
                count += 1
    return count


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    host = Host(5, combinations(range(5), 2))
    rng = Random(3)
    print("signed configurations", signed_counts())
    masks, families, cover = tiny_placements(host)
    print("placements, pairs", masks, sum(len(p) for _, p in families))
    print("clause lists, columns, dense", clause_controls(host, cover))
    print("localization across shared neighbors, adjacent", localize())
    print("pair tests, failures of inclusion", paired_spans(host, families, rng))
    print("residuals, zero charge with eligible rows", residuals(host, rng))
    print("batch votes, groups of size above one", batches(host))
    print("interval positions", interval_positions())
