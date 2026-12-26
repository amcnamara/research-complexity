"""Finite face and contraction checks. Masks use fixed permutation tables."""
from collections import Counter
from itertools import combinations, permutations


def k33_patterns(opts, free):
    # The six minterms of a labelled K3,3. Each input names an incidence
    # between one even and one odd permutation, giving a second K3,3.
    if len(opts) != 6 or any(m.bit_count() != 3 for m in opts):
        return False
    a = opts[0]
    even = [m for m in opts if m == a or not m & a]
    odd = [m for m in opts if m not in even]
    return (len(even) == len(odd) == 3 and
            all((m & n).bit_count() == 1 for m in even for n in odd) and
            all(not m & n for group in (even, odd) for m, n in combinations(group, 2))
            and sum(even) == sum(odd) == free)


def contract(n, pins):
    # Connected components of pinned pairs that occur among minimum witnesses.
    comp = list(range(2*n))
    for u, v in pins:
        a, b = comp[u], comp[n+v]
        comp = [a if i == b else i for i in comp]
    return comp


def check_stars(n, comp, pairs, logical):
    projected = {key: (comp[u], comp[n+v]) for key, (u, v) in pairs.items()}
    assert all(u != v for u, v in projected.values())
    assert len({frozenset(e) for e in projected.values()}) == 9
    stars = {frozenset(k for k, e in projected.items() if v in e)
             for pair in projected.values() for v in pair}
    # The true stars are precisely the size-three transversals of all six
    # permutation masks (only three rows and three columns do this).
    indices = list(pairs)
    target = {frozenset(t) for t in combinations(indices, 3)
              if all(sum(e in m for e in t) == 1 for m in logical)}
    assert len(stars) == 6 and stars == target


def small():
    # All choices of nine surviving slots in a complete four by four graph.
    # Check the remaining seven pins for every binary assignment. Additional
    # supersets in the projected family are permitted by the test.
    total = good = discarded = 0
    orders = [sum(1 << (4*i+j) for i, j in enumerate(p)) for p in permutations(range(4))]
    for labels in combinations(range(16), 9):
        free = sum(1 << e for e in labels)
        available = ((1 << 16)-1) ^ free
        high = available
        while True:
            total += 1
            live = [a for a in orders if not a & (available ^ high)]
            masks = [a & free for a in live]
            if masks and min(map(int.bit_count, masks)) == 3:
                opts = [a for a in live if (a & free).bit_count() == 3]
                logical = sorted(set(a & free for a in opts))
                if k33_patterns(logical, free) and all(
                        any(m & a == m for m in logical) for a in masks):
                    pins = {divmod(e, 4) for e in range(16)
                            if high >> e & 1 and any(a >> e & 1 for a in opts)}
                    comp = contract(4, pins)
                    check_stars(4, comp, {e: divmod(e, 4) for e in labels},
                                [{e for e in labels if a >> e & 1} for a in logical])
                    good += 1
                    discarded += int(len(pins) < high.bit_count())
            if not high:
                break
            high = (high-1) & available
    assert total == 1464320 and 0 < discarded < good
    return total, good, discarded


def shared():
    # In each K3,3 replace row 0 by three left ports. One per copy is
    # used, leaving four unused ports in total for four common pinned
    # right vertices. Rows 1 and 2 have only free edges.
    families = []
    for j in range(2):
        edges = {(a, b): (5*j+(b if a == 0 else a+2), 3*j+b)
                 for a in range(3) for b in range(3)}
        opts = [set(enumerate(p)) for p in permutations(range(3))]
        families.append((edges, opts))
    projected = Counter()
    pins = set()
    for i, first in enumerate(families[0][1]):
        for j, second in enumerate(families[1][1]):
            taken = {families[q][0][e] for q, obj in enumerate((first, second)) for e in obj}
            left = set(range(10)) - {u for u, _ in taken}
            assert len(left) == 4
            for completion in permutations(left):
                pairs = set(zip(completion, range(6, 10)))
                pins.update(pairs)
                whole = pairs | taken
                assert {u for u, _ in whole} == {v for _, v in whole} == set(range(10))
                projected[i, j] += 1
    assert len(projected) == 36 and set(projected.values()) == {24}
    comp = contract(10, pins)
    blocks = []
    for edges, opts in families:
        check_stars(10, comp, edges, opts)
        blocks.append({v for x, y in edges.values() for v in (comp[x], comp[10+y])})
    assert len(pins) == 24 and len(blocks[0] & blocks[1]) == 1
    return sum(projected.values()), len(pins), len(blocks[0] & blocks[1])


def repeated():
    # Replace edge (0,0) with the path L0-R3-L3-R0. The middle link
    # is present. Both outer links test the same input bit.
    edges = {(i, j): 1 << (3*i+j) for i in range(3) for j in range(3)}
    logical = {sum(edges[i, j] for i, j in enumerate(p)) for p in permutations(range(3))}
    edges[0, 3] = edges[3, 0] = edges.pop((0, 0))
    edges[3, 3] = 0
    costs = {}
    for p in permutations(range(4)):
        if all(e in edges for e in enumerate(p)):
            mask = 0
            cost = 0
            for e in enumerate(p):
                mask |= edges[e]
                cost += int(edges[e] != 0)
            assert mask not in costs
            costs[mask] = cost
    assert set(costs) == logical
    assert all(cost == 3 + (mask & 1) for mask, cost in costs.items())
    return len(logical), sum(cost == 3 for cost in costs.values())


if __name__ == "__main__":
    print("cases, exact patterns, unused high pins", *small())
    print("shared optimum witnesses, pinned edges, shared vertices", *shared())
    print("repeated input logical witnesses, minimum physical cost witnesses", *repeated())
