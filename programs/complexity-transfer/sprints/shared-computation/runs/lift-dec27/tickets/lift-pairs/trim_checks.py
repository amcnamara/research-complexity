"""Exhaustive finite tests of the local obligations and erased edge charges."""

from itertools import combinations, product


def subsets(items):
    items = tuple(items)
    return [frozenset(a) for k in range(len(items)+1)
            for a in combinations(items, k)]


def box(a, b):
    return frozenset(product(a, b))


def fork_test():
    sides = subsets(range(2))
    pairs = list(product(sides, repeat=2))
    count = 0
    for (a, b), (u, v), (r, s) in product(pairs, repeat=3):
        lost = box(a, b)-box(u, v)-box(r, s)
        test = (box(a-u-r, b) | box(a-u, b-s) |
                box(a-r, b-v) | box(a, b-v-s))
        assert lost == test
        count += 1
    return count


def label_test():
    addresses = list(product(range(2), repeat=2))
    tables = list(product(range(2), repeat=4))
    count = 0
    for masks in product(subsets([0, 1]), repeat=2):
        bad = {(x, y) for x, y in product(addresses, tables)
               if any(y[2*i+x[i]] not in masks[i] for i in range(2))}
        boxes = [box([x for x in addresses if x[i] == a],
                     [y for y in tables if y[2*i+a] not in masks[i]])
                 for i, a in product(range(2), repeat=2)]
        assert bad == set().union(*boxes)
        count += len(addresses)*len(tables)
    return count


def erasures():
    # All ternary colorings of a 3 by 3 product as absent, kept or erased.
    full = frozenset(range(3))
    cells = list(product(full, repeat=2))
    choices = [(a, b, box(a, b)) for a in subsets(full) if a
               for b in subsets(full) if b]
    cases = 0
    for status in product(range(3), repeat=len(cells)):
        kept = {z for z, c in zip(cells, status) if c == 1}
        erased = {z for z, c in zip(cells, status) if c == 2}
        original = kept | erased
        for k in (1, 2):
            rate = min(len(rect & original)//min(len(a), len(b))
                       for a, b, rect in choices if min(len(a), len(b)) >= k)
            if not rate:
                continue
            holes = [(a, b) for a, b, rect in choices if not rect & kept]
            for order in [holes, holes[::-1]]:
                x = y = full
                consumed = set()
                for i, (a, b) in enumerate(order, 1):
                    u, v = a & x, b & y
                    hits = box(u, v) & original
                    assert hits <= erased and consumed.isdisjoint(hits)
                    consumed.update(hits)
                    if len(u) <= len(v):
                        x = x-u
                    else:
                        y = y-v
                    assert rate*(6-len(x)-len(y)) <= rate*k*i+len(consumed)
                assert all(not (a & x and b & y) for a, b in holes)
                cases += 1
    return cases


if __name__ == "__main__":
    print("fork and label points", fork_test(), label_test())
    print("eligible erasure sweeps", erasures())
