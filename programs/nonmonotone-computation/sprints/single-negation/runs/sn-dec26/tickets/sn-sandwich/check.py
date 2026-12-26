"""Small, exact tests for sandwich.md. Standard library, assertions enabled."""

from itertools import combinations_with_replacement, product
from math import prod
from operator import and_, or_


def bits(mask):
    while mask:
        yield mask & -mask
        mask &= mask - 1


# Two rows, two marker pairs and a selector. The five disjoint ORs
# and their product form one tree D. A single AND reads D twice.
pairs = (3, 12, 48, 192, 768)
data, marker, u0, u1 = 15, 240, 256, 512
labels = data | marker
orders = tuple(product(*(tuple(bits(p)) for p in pairs)))
proofs = tuple(sum(order) for order in orders)
assert len(set(proofs)) == 32
# Gate identities are their disjoint-subtree label sets. The added root
# is handled separately, since it shares D's label set.
leaves = tuple(bits(1023))
gates = pairs + (15, 240, 255, 1023)
b = len(gates) + 1
root = tuple(product(proofs, repeat=2))
words = range(1024)
pure = tuple(a | b for a, b in product(bits(48), bits(192)))
perms = (6, 9)
target = {x for x in range(16) if any(x & p == p for p in perms)}
neg = set(range(16)) - target
# Constant column zero, constant column one, then two missing-row boards.
chosen = (5, 10, 3, 12)
assert set(chosen) <= neg
table = dict(zip(pure, chosen))


def hits(x, p):
    return bool(x & p)


def accepts(s):
    if not s & u1:
        return False
    if any(s & p == p for p in pairs[2:4]):
        return True
    return bool(s & data & ~table[s & marker])


# Covers are given by two independent maps to indices. Index bit 0
# tests the settled exterior. Each other index designates one inside label.
def row(s):
    keys = 1 | ((s & labels) << 1)
    return (keys if s & u1 else 0, keys)


def column(c):
    fits = [z for z, y in table.items() if not (c & labels & ~(z | y))]
    assert len(fits) <= 1
    if fits:
        z = fits[0]
        keys = (labels & ~(z | table[z])) << 1
    else:
        keys = 1
    return (keys, keys if c & u1 else 0)


def check_cuts():
    entries = len(root)
    used = int(any(accepts(a | b) for a, b in root))
    for gate in gates + leaves:
        # Inside, the exterior of this occurrence and the other complete D
        # are determined by their labels in this read-once tree.
        rows = {p & gate for p in proofs if p & gate}
        remaining = {p & ~gate for p in proofs if p & gate}
        contexts = tuple(product((0, 1), remaining, proofs))
        assert len(rows) * len(remaining) == sum(bool(p & gate) for p in proofs)
        keys = set()
        for s, (side, c, other) in product(rows, contexts):
            pair = (c | s, other) if not side else (other, c | s)
            assert pair[0] in proofs and pair[1] in proofs
            r, t = row(s)
            x, y = column(c | other)
            assert bool((r & x) | (t & y)) == accepts(pair[0] | pair[1])
            keys.update((0, i) for i in bits(r & x))
            keys.update((1, i) for i in bits(t & y))
            entries += 1
        # A leaf has just one row. It can merge all of its rectangles.
        used += bool(keys) if gate in leaves else len(keys)
    limit = 2 * (b - 1) * (1 + labels.bit_count()) + b + 2
    assert used <= limit
    print("nodes, entries, cover count, bound", len(gates + leaves) + 1, entries, used, limit)


def check_words():
    a_words, f_words, misses, jstar = set(), set(), set(), set()
    kw = {a | b for a, b in root if accepts(a | b)}
    relaxed = {a | b for a, b in root if (a | b) & u1}
    enabled, easy = set(), set()
    for x in words:
        d = all(hits(x, p) for p in pairs)
        conflict = any(x & p == p for p in (3, 12, 5, 10))
        c = conflict or x & (u0 | u1) == u0 | u1
        guard = conflict or hits(x, u0)
        a = d and c
        f = d and (c or not guard)
        assert f == (d and (conflict or hits(x, u1)))
        if f:
            f_words.add(x)
        if a:
            a_words.add(x)
        if f and not a:
            misses.add(x)
        if x & data in target and all(x & p for p in (48, 192, u1)):
            jstar.add(x)
        if any(w & x == w for w in kw):
            enabled.add(x)
        if any(w & x == w for w in relaxed):
            easy.add(x)
        assert (x in easy) == (d and hits(x, u1))
    assert a_words < f_words and len(f_words) < sum(all(x & p for p in pairs) for x in words)
    assert jstar == {x for x in words if any(m & x == m for m in misses)}
    assert jstar <= enabled <= easy
    assert a_words | enabled == a_words | easy == f_words
    assert all(y | z | u1 not in enabled for z, y in table.items())
    print("raw words, misses, closure, enabled, relaxed", len(words), len(misses),
          len(jstar), len(enabled), len(easy))


def check_choice():
    # All <=2-gate positive functions on ten bits, tested only at pure
    # marker restrictions with selector one. A two-gate output either
    # uses one first gate and a leaf, or reduces to a one-gate output.
    restricted = [z | u1 | x for z in pure for x in range(16)]
    base = {0, (1 << len(restricted)) - 1}
    for bit in leaves:
        base.add(sum(1 << i for i, x in enumerate(restricted) if x & bit))
    first = {op(a, b) for a, b in combinations_with_replacement(base, 2) for op in (and_, or_)}
    funcs = {op(a, b) for a, b in product(first, base) for op in (and_, or_)}
    req = sum(1 << i for i, x in enumerate(restricted) if x & data in target)
    competitors = {f for f in funcs if f & req == req}
    avoid = []
    for f in competitors:
        errors = [{y for y in neg if f >> (16 * i + y) & 1} for i in range(len(pure))]
        assert all(errors)
        assert any(y in err for y, err in zip(chosen, errors))
        avoid.append(prod(len(neg) - len(err) for err in errors))
        assert avoid[-1] <= (len(neg) - 1) ** len(pure)
    good = 0
    for values in product(sorted(neg), repeat=len(pure)):
        trap = sum(1 << (16 * i + y) for i, y in enumerate(values))
        good += all(f & trap for f in competitors)
    assert good and avoid
    print("distinct restrictions, competitors, tables, winning tables",
          len(funcs), len(competitors), len(neg) ** len(pure), good)
    # This board uses L=2. Check the elementary size estimates separately
    # at the proof's L=4m for the first 509 m values.
    for m in range(4, 513):
        assert 9 * m + 4 + 2 ** (m + 1) <= 2 ** (m + 3)
        assert (2 * m + 7) * 2 ** (m + 2) < 2 ** (3 * m)


if __name__ == "__main__":
    check_cuts()
    check_words()
    check_choice()
