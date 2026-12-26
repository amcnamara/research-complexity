"""Exhaustive checks of the one-hot producer and one additional shared AND.

Small fixture with q=5, d=1, L=2. Labels are bits 0..19, selector bits
20 and 21. Both syntax and raw checks use the same input coordinates.
"""
from itertools import product
from math import prod

q = 5
left = (1 << 10) - 1
right = left << 10
u0, u1 = 1 << 20, 1 << 21
selector = u0 | u1
data = left | right
all_bits = data | selector
by_value = [sum(1 << (i*q + v) for i in range(4)) for v in range(q)]
graphs = [value | u0 for value in by_value]
nodes = {}


def bits(x):
    while x:
        yield x & -x
        x &= x - 1


def tree(op, children):
    if len(children) == 1:
        return children[0]
    split = len(children) // 2
    a = tree(op, children[:split])
    b = tree(op, children[split:])
    assert not a & b and a | b not in nodes
    if op == "OR":
        rows = nodes[a] + nodes[b]
    else:
        rows = tuple(s | t for s, t in product(nodes[a], nodes[b]))
    nodes[a | b] = rows
    return a | b


for leaf in bits(all_bits):
    nodes[leaf] = (leaf,)
points = [tree("OR", [1 << (i*q + v) for v in range(q)]) for i in range(4)]
blocks = [tree("OR", p) for p in (points[:2], points[2:])]
tree("AND", [tree("AND", blocks), tree("OR", [u0, u1])])
proofs = nodes[all_bits]
assert len(nodes) == 43 and len(proofs) == len(set(proofs)) == 200


def guard(x):
    return any(x & labels & left and x & labels & right for labels in by_value)


def test(x):
    b = bool(x & left and x & right and x & selector)
    collision = (x & left).bit_count() > 1 or (x & right).bit_count() > 1
    a = b and (collision or bool(x & u1))
    # Only the unique choices on clean inputs matter. Here the positive
    # guard is an OR of five matches of left and right value classes.
    g = guard(x)
    return b, a, b and (a or not g)


accept = {w for w in proofs if test(w)[2]}


def raw():
    # Among all choices of language the smallest must contain all these
    # misses. The largest may contain every optional proof.
    forced = {w for w in proofs if not test(w)[1] and test(w)[2]}
    optional = {w for w in proofs if test(w)[1]}
    assert accept == forced | optional and not forced & optional
    assert (len(forced), len(optional)) == (80, 100)
    for w in proofs:
        assert [v for v in proofs if not v & ~w] == [w]
    assert all(test(y)[1] and not any(w & y == w for w in accept) for y in graphs)
    # Independently store all enabled proofs in a bit vector. Product
    # witnesses from two different proofs always have a collision or u1.
    idx = {w: 1 << j for j, w in enumerate(proofs)}
    accepted = sum(idx[w] for w in accept)
    required = sum(idx[w] for w in forced)
    guard_zero = sum(idx[w] for w in proofs if not guard(w))
    assert guard_zero.bit_count() == 160
    assert all(guard(y) for y in graphs)
    # For the tied AND under the default rule, each accepted pair has
    # two low constituents. Every low proof can pair with itself.
    assert {v for v, w in product(proofs, repeat=2) if not guard(v | w)} == {
        w for w in proofs if not guard(w)}
    assert all(guard(v | w) or not (guard(v) or guard(w))
               for v, w in product(proofs, repeat=2))
    def cylinders(mask, offset):
        return [sum(i for w, i in idx.items() if not (w & mask) & ~(x << offset))
                for x in range(1 << mask.bit_count())]
    ltab = cylinders(left, 0)
    rtab = cylinders(right, 10)
    stab = cylinders(selector, 20)
    totals = [0] * 6
    for x in range(1 << 22):
        enabled = ltab[x & left] & rtab[(x & right) >> 10] & stab[x >> 20]
        b, a, f = test(x)
        low = bool(enabled & required)
        high = bool(enabled & accepted)
        doubled = high or enabled.bit_count() >= 2
        assert b == bool(enabled)
        assert (a or low) == (a or high) == f == doubled
        default = bool(enabled & guard_zero)
        assert default == bool(b and any(
            x & left & lv and x & right & ~lv for lv in by_value))
        assert f == (a or default)
        assert not default or high
        assert not (f and not high) or (x & u0 and not x & u1 and a)
        totals[0] += f and not a
        totals[1] += low
        totals[2] += high
        totals[3] += doubled
        totals[4] += b
        totals[5] += default
    print("raw, misses, forced enabled, maximal enabled, doubled, B, guard zero",
          1 << 22, *totals)


def matrix():
    first_entries = double_entries = 0
    first_count = 0
    # New root, with one column. Check the pair rule on every real row.
    double_count = 1
    for v, w in product(proofs, repeat=2):
        assert test(v | w)[2] == (v != w or v in accept)
        double_entries += 1
    # Subtrees in the read-once formula have disjoint label sets.
    # Each old exterior is specified by its labels. The new exterior
    # additionally specifies the other proof and the hole occurrence.
    for gate, rows in nodes.items():
        exteriors = {p & ~gate for p in proofs if p & gate}
        assert len(rows) * len(exteriors) == sum(bool(w & gate) for w in proofs)
        assert all((s | c) in nodes[all_bits] for s, c in product(rows, exteriors))
        first_entries += len(rows) * len(exteriors)
        # Build rectangles as sets of row and column indices. For cuts at
        # or above D or the selector, use one per row or column.
        cover = []
        if gate & selector or gate == data:
            if len(rows) <= len(exteriors):
                cover = [({s}, {c for c in exteriors if s | c in accept}) for s in rows]
            else:
                cover = [({s for s in rows if s | c in accept}, {c}) for c in exteriors]
        else:
            fits = {}
            for c in exteriors:
                allowed = [v for v, graph in enumerate(graphs) if not c & ~graph]
                assert len(allowed) <= 1
                if allowed:
                    fits[c] = allowed[0]
            cover = [(set(rows), exteriors - fits.keys())]
            # With d=1 a row has exactly one label. Its value suffices
            # inside a point, or one can compare per chosen point.
            for i in range(4):
                local = [s for s in rows if (s.bit_length() - 1) // q == i]
                for bit, val in product(range(q.bit_length()), range(2)):
                    cover.append(({s for s in local if ((s.bit_length()-1) % q >> bit) & 1 == val},
                                  {c for c, v in fits.items() if (v >> bit) & 1 != val}))
        first_count += sum(bool(rs and cs) for rs, cs in cover)
        for s, c in product(rows, exteriors):
            assert any(s in rs and c in cs for rs, cs in cover) == (s | c in accept)

        # The old subtree at either occurrence uses a single common row
        # code. Derive the forbidden index solely from the exterior.
        code = {s: i for i, s in enumerate(rows)}
        used = set()
        width = (len(rows) - 1).bit_length()
        for side, c, other in product(range(2), exteriors, proofs):
            forbidden = (code[other & gate] if other not in accept and other & ~gate == c
                         else None)
            for s, number in code.items():
                pair = (s | c, other) if side == 0 else (other, s | c)
                truth = test(pair[0] | pair[1])[2]
                if forbidden is None:
                    used.add("full")
                    covered = True
                else:
                    covered = False
                    for digit in range(width):
                        if (number ^ forbidden) & (1 << digit):
                            used.add((digit, (number >> digit) & 1))
                            covered = True
                assert covered == truth
                double_entries += 1
        assert len(used) <= 1 + 2*width
        double_count += len(used)
    print("nodes, entries, cover sizes before and after", len(nodes), first_entries, first_count,
          len(nodes)+1, double_entries, double_count)


def linear_fits():
    # q=11, d=2, L=2. Every pair in the first two groups determines
    # a unique affine polynomial. Check all words and all full graphs.
    field = 11
    choices = [[(i, v) for i in (2*g, 2*g+1) for v in range(field)] for g in range(4)]
    def fit(w, a, b):
        return all((a + b*i) % field == v for i, v in w)
    positives = total = 0
    for word in product(*choices):
        (i, v), (j, u) = word[:2]
        b = ((u-v)*pow(j-i, -1, field)) % field
        a = (v-b*i) % field
        positives += not fit(word, a, b)
        total += 1
    assert total == prod(map(len, choices)) and (total - positives) * field**2 == total
    negatives = 0
    for a, b in product(range(field), repeat=2):
        blocks = [[p for p in group if fit([p], a, b)] for group in choices]
        assert all(len(block) == 2 for block in blocks)
        assert all(fit(w, a, b) for w in product(*blocks))
        negatives += 1
    print("affine words, inconsistent, excluded graphs", total, positives, negatives)


if __name__ == "__main__":
    matrix()
    linear_fits()
    raw()
