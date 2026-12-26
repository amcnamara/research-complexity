"""Edge-union classes, reduction to prefixes, and private-flag interpolation."""
from itertools import combinations, product
from collections import defaultdict


def paths(n):
    def edges(z):
        return frozenset((i, a, b) for i, (a, b) in enumerate(zip((0,)+z, z+(0,))))
    return {z: edges(z) for z in product(range(2), repeat=n)}


def classes(n):
    p = paths(n)
    masks = defaultdict(set)
    for u, a in p.items():
        for v, b in p.items():
            masks[a | b].add((u, v))
    for pairs in masks.values():
        x, y = next(iter(pairs))
        diff = [a != b for a, b in zip(x, y)]
        starts = [i for i in range(n) if diff[i] and (not i or not diff[i-1])]
        assert len(pairs) == 2**len(starts)
        for u, v in pairs:
            for i in range(n):
                assert sorted((u[i], v[i])) == sorted((x[i], y[i]))
                if i and diff[i-1] and diff[i]:
                    assert (u[i] == x[i]) == (u[i-1] == x[i-1])
    return p, masks


def prefix(t, q, p, masks):
    words = {}
    for choices in product(range(q), repeat=t):
        z = tuple(int(j < u) for u in choices for j in range(q))[:-1]
        words[z] = choices
    seen = defaultdict(set)
    for x, a in words.items():
        for y, b in words.items():
            key = tuple(tuple(sorted(w)) for w in zip(a, b))
            seen[key].add((x, y))
    for pairs in seen.values():
        a, b = next(iter(pairs))
        assert masks[p[a] | p[b]] == pairs
    return len(seen)


# At K=3 and b=1 a polynomial of degree <=2 on the unused flags
# is evaluated at all ones by the order-two Boolean difference formula.
def grid(size):
    active = range(size)
    targets = [frozenset(j) for d in range(3) for j in combinations(active, d)]
    checked = 0
    for monomial in targets:
        total = 0
        for subset in targets:
            for d in range(len(subset)+1):
                for x in combinations(subset, d):
                    total += (-1)**(len(subset)-d)*int(monomial.issubset(x))
        assert total == 1
        checked += 1
    return checked


if __name__ == "__main__":
    count = 0
    for n in range(1, 8):
        p, masks = classes(n)
        count += len(masks)
    print("unions", count)
    print("prefix classes", sum(prefix(t, q, *classes(t*q-1))
                                for t, q in ((2, 3), (2, 4), (3, 2), (1, 8))))
    print("interpolation monomials", sum(grid(s) for s in (0, 3, 6, 9, 12)))
