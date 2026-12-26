"""Small exhaustive checks of the colour recurrence and of the random trials."""
from functools import cache
from itertools import combinations, product
from math import isqrt


def check(v, labels):
    # A label is (group, colour). Different groups never use a common slot.
    colours = list(dict.fromkeys(labels))
    parts = [set(x for x in range(v) if labels[x] == c) for c in colours]
    pairs = list(combinations(range(v), 2))
    allowed = [(x, y) for x, y in pairs if labels[x][0] == labels[y][0]
               and labels[x] != labels[y]]
    choices = []
    for size in range(v//2 + 1):
        for sub in combinations(allowed, size):
            used = [x for edge in sub for x in edge]
            if len({labels[x] for x in used}) == 2*size:
                choices.append((set(sub), set(used)))
    cases = touches = 0
    for active in range(1 << v):
        off = {i for i in range(v) if not (active >> i & 1)}
        for mask in range(1 << len(pairs)):
            miss = {e for i, e in enumerate(pairs) if mask >> i & 1}

            @cache
            def score(C):
                if not C:
                    return 0
                a, *rest = C
                best = len(off & parts[a]) + score(tuple(rest))
                for b in rest:
                    if colours[a][0] != colours[b][0]:
                        continue
                    left = score(tuple(c for c in rest if c != b))
                    for x in parts[a]:
                        for y in parts[b]:
                            if (min(x, y), max(x, y)) in miss:
                                extra = off & (parts[a] | parts[b]) - {x, y}
                                best = max(best, left + 1 + len(extra))
                return best

            direct = max(len(sub) + len(off-used) for sub, used in choices if sub <= miss)
            assert direct == score(tuple(range(len(colours))))
            naive = len(off) + max(len(sub) for sub, _ in choices if sub <= miss)
            touches += naive > direct
            cases += 1
    return cases, touches


def trial(r, g, L):
    # Each of r disjoint pairs uses two fresh labels.
    total = hits = good = 0
    for labels in product(range(g*L), repeat=2*r):
        internal = [(x, y) for x, y in zip(labels[::2], labels[1::2]) if x//L == y//L]
        endpoints = [x for edge in internal for x in edge]
        count = sum(endpoints.count(x) == endpoints.count(y) == 1 for x, y in internal)
        hits += count
        good += 8*g*count > r
        total += 1
    # Conditional on distinct endpoint colours, avoid both in every
    # other internal pair. Clear the denominators in the exact mean.
    assert hits * g*L*(g*g*L*L)**(r-1) == (
        total*r*(L-1)*(g*g*L*L-4*(L-1))**(r-1))
    assert 8*g*hits >= 3*r*total and 4*g*good >= total
    return total, hits, good


def estimates():
    for b in range(1, 33):
        for r in range(1, 4097):
            g = isqrt((r-1)//b) + 1
            assert b*(g-1)**2 < r <= b*g*g
            assert g*g + 4*r <= 5*b*g*g
            for d in (2*r-1, 2*r):
                assert (4*r)**2 >= g*g*min(d*d, b*d)


if __name__ == "__main__":
    for colours in ([0, 1, 2, 0, 3], [0, 1, 2, 4, 5], [0, 0, 0, 0, 1]):
        print(colours, check(5, [divmod(c, 4) for c in colours]))
    for params in ((1, 1, 8), (2, 2, 8), (3, 2, 8)):
        print(params, trial(*params))
    estimates()
    print("131072 parameter checks")
