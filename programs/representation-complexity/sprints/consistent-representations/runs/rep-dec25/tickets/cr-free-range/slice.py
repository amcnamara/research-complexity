"""Finite slicing and maximum-estimate tests. Vertex IDs are postorder."""
from fractions import Fraction as F
from itertools import product
from math import prod
from random import Random

rng = Random(69133)
stats = dict(pieces=0, empty=0, maxchecks=0, zero=0, outputs=0, both=0)


def tree(n, mode):
    ch = {}
    def make(count):
        below = ()
        if count > 1:
            a = [1, count//2, rng.randrange(1, count)][mode]
            below = (make(a), make(count-a))
        v = len(ch)
        ch[v] = below
        return v
    make(n)
    return ch


def split(ch, component, marked, t):
    pending, out, cuts = {}, [], []
    root = max(component)
    for v in sorted(component):
        part = {v}
        for child in ch[v]:
            part |= pending.pop(child, set())
        if v != root and len(marked & part) >= t:
            out.append(part)
            cuts.append(v)
        else:
            pending[v] = part
    out.append(pending.pop(root))
    assert not pending and sum(map(len, out)) == len(component)
    assert set.union(*out) == component
    assert len(cuts)*t <= len(marked & component)
    assert max(len(marked & p) for p in out) <= 2*t
    return out, cuts


def decompose(ch, marked, b, l):
    outer, pins = split(ch, set(ch), marked, b*l)
    pieces, inner = [], []
    for block in outer:
        parts, cuts = split(ch, block, marked, 2*b)
        assert len(cuts) <= l
        for part in parts:
            assert len(marked & part) <= 4*b
            stats["pieces"] += 1
            stats["empty"] += not any(not ch[i] for i in part)
        pieces.extend(parts)
        inner.extend(cuts)
    stats["both"] += bool(pins and inner)
    return pieces, pins+inner


def table(ch, marked):
    return {(i, h, t, x): rng.choice([0, F(1, 2**70), 1, 2**80] if i in marked
                                     else [0, F(1, 2), 1, 1])
            for i in ch for h in range(2)
            for t in product(range(2), repeat=len(ch[i]))
            for x in range(1 if ch[i] else 2)}


def contract(ch, p, marked, entries, data, pins, check):
    # The state on edge i is indexed by its lower vertex i.
    root = max(p)
    q = total = 0
    for bits in product(range(2), repeat=len(p)-1):
        states = dict(pins)
        states.update(zip(sorted(p-{root}), bits))
        def factor(i):
            return entries[i, states[i], tuple(states[j] for j in ch[i]), data.get(i, 0)]
        ordinary = prod(factor(i) for i in p-marked)
        special = prod(factor(i) for i in p & marked)
        total += ordinary*special
        if ordinary:
            q = max(q, special)
    if check:
        assert F(1, 2**len(p))*q <= total <= 2**len(p)*q
        assert (not q) == (not total)
        stats["maxchecks"] += 1
        stats["zero"] += not q
    return total


def replay():
    for mode, n in product(range(3), (4, 5)):
        ch = tree(n, mode)
        leaves = [i for i in ch if not ch[i]]
        marked = {i for i in ch if i % 3 != 2}
        # Fixed small thresholds exercise both cut operations.
        parts, cuts = decompose(ch, marked, 1, 3)
        entries = table(ch, marked)
        for word in product(range(2), repeat=n):
            x = dict(zip(leaves, word))
            pins = {max(ch): 0}
            expected = contract(ch, set(ch), marked, entries, x, pins, False)
            actual = 0
            for labels in product(range(2), repeat=len(cuts)):
                pins.update(zip(cuts, labels))
                actual += prod(contract(ch, p, marked, entries, x, pins, True) for p in parts)
            assert actual == expected
            stats["outputs"] += 1


def counts():
    runs = 0
    for mode, n in product(range(3), (2, 7, 32, 95, 310, 800)):
        ch = tree(n, mode)
        for a in (0, 1, 10, 50, 100):
            marked = {i for i in ch if rng.randrange(100) < a}
            for b in (1, 2, 4, 8, 16, 32):
                l = (b+1).bit_length()-1
                assert 2**l <= b+1
                decompose(ch, marked, b, l)
                runs += 1
    print("shape and mark tests", runs, stats)


if __name__ == "__main__":
    replay()
    counts()
