"""Check the two-column rule and all binary controls on their finite supports."""
from itertools import combinations, cycle, product


def subsets(items):
    for size in range(len(items)+1):
        for selection in combinations(items, size):
            yield frozenset(selection)


def legal(a, b, demands):
    return all(a & d and b & d for d in demands)


def cut(a, b, demands, toggle):
    for w in demands:
        if a & b & w:
            continue
        if not any((u in toggle) == (v in toggle)
                   for u, v in product(w & (a-b), w & (b-a))):
            return False
    return True


def small():
    count = 0
    universe = frozenset(range(4))
    for split in (1, 2):
        a = frozenset(range(split))
        b = universe-a
        for demands in subsets([d for d in subsets(universe) if a & d and b & d]):
            for x in subsets(universe):
                assert legal(a ^ x, b ^ x, demands) == cut(a, b, demands, x)
                count += 1
    print(count, "four-label reallocations")


def forced_connected(a, b, demands):
    # Demands with exactly one possible witness pair already suffice.
    reached = {min(a ^ b)}
    edges = [w & (a ^ b) for w in demands
             if not w & a & b and len(w & a) == len(w & b) == 1]
    for _ in a ^ b:
        for edge in edges:
            if reached & edge:
                reached |= edge
    assert reached == a ^ b


def restricted():
    cells = frozenset(range(32))
    groups = [frozenset(range(i, i + 4)) for i in range(0, 16, 4)]
    core = cells - frozenset(range(16))
    tags = dict(zip(sorted(core), cycle(combinations(range(4), 2))))
    rare = [frozenset({4*i} | {c for c in core if i not in tags[c]}) for i in range(4)]
    regular = [g - {v} for g in groups for v in g]
    allowed = [core] + rare + regular
    tests = groups + [frozenset(p) for p in combinations(cells, 2)
                      if not any(set(p) <= f for f in allowed)]
    assert len(tests) == 324
    for a, b in combinations(rare, 2):
        forced_connected(cells - a, cells - b, tests)
    for a in regular:
        forced_connected(cells - core, cells - a, tests)
    print("Restricted pairs connected for six rare and sixteen regular comparisons.")


def controls():
    # The four stars and three perfect matchings in the new example.
    edges = list(combinations(range(4), 2))
    stars = [frozenset(i for i, e in enumerate(edges) if j in e) for j in range(4)]
    demands = stars + [frozenset({i, 5-i}) for i in range(3)]
    for a, b in combinations(stars, 2):
        forced_connected(a, b, demands)

    # A swap in any subset of eight blocks in the parent switch.
    a = frozenset(range(8))
    b = frozenset(range(8, 16))
    tests = [frozenset({i, i+8}) for i in a]
    for selected in subsets(tests):
        x = frozenset().union(*selected)
        assert legal(a ^ x, b ^ x, tests) and cut(a, b, tests, x)
    print("Six forced star comparisons and 256 independent block choices.")


if __name__ == "__main__":
    small()
    restricted()
    controls()
