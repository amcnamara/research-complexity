"""Finite controls for restrictions of the designated matching sites."""
from itertools import product
from itertools import permutations

BITS = (1, 2, 4, 8)
WORDS = range(16)


def value(f, x):
    return (f >> x) & 1


def support(f):
    return {i for i in BITS if any(value(f, x) != value(f, x | i) for x in WORDS)}


def restrict_shared(pair):
    # Multiply the mass by four throughout. Supports are never recomputed.
    fixed, live = 0, set(BITS)
    def units(i, terms):
        return 4 >> sum(i in sets[f] for f in terms)
    initial = sum(units(i, pair) for i in live)
    for pos, f in enumerate(pair):
        remaining = pair[pos:]
        before = sum(units(i, remaining) for i in live)
        if value(f, fixed) != value(f, fixed | sum(live)):
            affected = sorted(sets[f] & live)
            x = fixed
            for j, pivot in enumerate(affected):
                if value(f, x | pivot):
                    break
                x |= pivot
            else:
                raise AssertionError("missing pivot")
            left, right = set(affected[:j]), set(affected[j+1:])
            if sum(units(i, remaining) for i in left) >= sum(units(i, remaining) for i in right):
                live -= right | {pivot}
            else:
                fixed = x | pivot
                live -= left | {pivot}
        after = sum(units(i, remaining[1:]) for i in live)
        assert before <= after + 2
        for old in pair[:pos+1]:
            assert value(old, fixed) == value(old, fixed | sum(live))
    assert 4*len(live) >= initial - 2*len(pair)
    return 4*len(live) == initial - 2*len(pair)


def moment(f):
    terms = [x for x in WORDS if value(f, x) and all(
        not value(f, x-i) for i in BITS if i & x)]
    k = max(map(int.bit_count, terms), default=0)
    chosen, used = 0, 0
    for t in terms:
        if t & used == 0:
            chosen += 1
            used |= t
    score = 0
    for pins in product((0, 1, 2), repeat=4):  # 2 leaves the coordinate free
        ones = sum(i for i, p in zip(BITS, pins) if p == 1)
        live = sum(i for i, p in zip(BITS, pins) if p == 2)
        active = {i for i in BITS if i & live and any(
            value(f, (x & live) | ones) != value(f, (x & live) | ones | i)
            for x in WORDS)}
        # Reconstruct the sliced disjunction on all remaining assignments.
        sliced = {t & live for t in terms if not t & ~(ones | live)}
        minimal = {t for t in sliced if not any(u != t and u & t == u for u in sliced)}
        assert active == {i for i in BITS if any(t & i for t in minimal)}
        score += len(active)**2
    if k == 0:
        assert score == 0
    elif k == 1:
        assert 4*score == chosen*(chosen+1)*2**chosen*3**(4-chosen)
    return len(terms)


def spare_labels():
    # Two sites on a rooted edge. 0 is the root, 1,2 are the outward
    # and inward labels of the other site. Use all four reserved labels
    # even when the corresponding site was not chosen.
    total = 0
    for selected in (1, 2, 3):
        arcs = {(i, i) for i in range(1, 7)} | {(0, 1), (2, 0)}
        if selected & 1:
            arcs.update(((0, 3), (4, 0)))
        if selected & 2:
            arcs.update(((1, 5), (6, 2)))
        for word in range(4):
            here = set(arcs)
            if word & 1:
                here.add((3, 4))
            if word & 2:
                here.add((5, 6))
            accepted = 0
            for perm in permutations(range(7)):
                if all(e in here for e in enumerate(perm)):
                    accepted += 1
                    assert selected & 1 or perm[3] == 3
                    assert selected & 2 or perm[5] == 5
                total += 1
            assert accepted == (selected & word).bit_count()
    return total


if __name__ == "__main__":
    print("two-site permutation checks", spare_labels())
    tables = [f for f in range(1 << 16) if all(
        value(f, x) <= value(f, x | i) for i in BITS for x in WORDS)]
    assert len(tables) == 168
    sets = {f: support(f) for f in tables}
    tight = sum(restrict_shared(pair) for pair in product(tables, repeat=2))
    assert tight > 0
    print("ordered summary pairs, sharp cases", len(tables)**2, tight)
    print("restrictions, largest number of minterms", len(tables)*81, max(map(moment, tables)))
