"""Check exact supports for the bridge example with small cyclic test hosts."""

from collections import Counter
from itertools import combinations, product
from math import comb


def host(d):
    # Left = hard, A, D. Right = hard, B, C. Each section starts at 0, d, 2d.
    ordinary = [[(x, x), (x, (x + 1) % d)] for x in range(d)]
    for j in range(d - 1):
        ordinary.append([(d + j + t, 2*d + j) for t in (0, 1)])
        ordinary.append([(2*d + j, d + j + t) for t in (0, 1)])
    bridges = [(d + a, d + a) for a in range(d)]
    return ordinary, bridges


def host_terms(d, flags):
    h = 3*d - 1
    rows = [[e for e in flags if e[0] == i] for i in range(h)]
    # Enumerate the two disconnected components separately.
    base = [p for p in product(*rows[:d]) if len({e[1] for e in p}) == d]
    paths = [p for p in product(*rows[d:]) if len({e[1] for e in p}) == h - d]
    terms = [x + y for x, y in product(base, paths)]
    assert len(terms) == 2*d and set().union(*terms) == set(flags)
    return {frozenset((i, e) for e in p) for i in range(d) for p in terms}


def compare(d, drop=None):
    m = d.bit_length() - 1
    assert d == 1 << m
    ordinary, bridges = host(d)
    flags = sum(ordinary, []) + bridges
    target = host_terms(d, flags)
    # Slots are ordered S, L, R, then m checks, then ordinary edge groups.
    slots = [list(range(d)) for _ in range(3)]
    slots += [[(a, b, a ^ b) for a, b in product(range(2), repeat=2)]
              for _ in range(m)]
    slots += ordinary
    vertices = [(i, a) for i, group in enumerate(slots) for a in group]
    for v in (64*d, 64*d + 1, 128*d - 1):
        k = (v + 1) // 2
        fillers = k - len(slots)
        isolates = v - fillers - len(vertices)
        assert min(fillers, isolates) >= 0
        assert comb(len(vertices), 2) + fillers * len(vertices) + comb(fillers, 2) \
            + isolates * (v - isolates) + comb(isolates, 2) == comb(v, 2)

    def wire(u, w):
        i, a = u
        j, b = w
        if i == j:
            return False
        if (i, j) == (1, 2):
            return a ^ b, bridges[a]
        if 3 <= j < 3 + m and i < 3:
            if i == 0 and j - 3 == drop:
                return True
            return (a >> (j - 3)) & 1 == b[i]
        if j >= 3 + m:
            if i == 0:
                return a, b
            if i == 1:
                return all(x != y for x, y in zip(bridges[a], b))
            if i >= 3 + m:
                return all(x != y for x, y in zip(a, b))
        return True

    edges = {(u, w): wire(u, w) for u, w in combinations(vertices, 2)}
    assert Counter(e for e in edges.values() if isinstance(e, tuple)) == Counter(
        product(range(d), flags))
    partial = [([], frozenset())]
    for i, group in enumerate(slots):
        expanded = []
        for chosen, required in partial:
            for a in group:
                vtx = i, a
                labels = [edges[u, vtx] for u in chosen]
                if False not in labels:
                    expanded.append((chosen + [vtx],
                                     required.union(x for x in labels if x is not True)))
        partial = expanded
    got = {term for _, term in partial}
    assert all(len(term) == 3*d - 1 for term in got | target)
    if drop is None:
        assert got == target
        assert all(sum(e in bridges for _, e in term) == 1 for term in got)
    else:
        # Equal-size supports mean each extra term is a concrete false positive.
        assert target < got
        for term in got - target:
            owners = {owner for owner, _ in term}
            assert len(owners) == 2
            x, y = owners
            assert x ^ y == 1 << drop
    return len(target), len(got - target)


if __name__ == "__main__":
    for d in (2, 4, 8):
        exact, _ = compare(d)
        false = [compare(d, drop)[1] for drop in range(d.bit_length() - 1)]
        print("d", d, "supports", exact, "false positives per dropped bit", false)
