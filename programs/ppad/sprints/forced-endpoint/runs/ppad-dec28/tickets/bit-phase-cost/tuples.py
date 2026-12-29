"""Small finite checks for alternatives.md, swaps.md and cost.md."""
from collections import Counter
from itertools import combinations, permutations, product
from math import ceil, factorial, isqrt, log, prod


def halves(n):
    for s in combinations(range(n), n//2):
        yield tuple(int(i in s) for i in range(n))


def edges(n):
    return list(combinations(range(n), 2))


def powerset(a):
    for i in range(len(a)+1):
        yield from combinations(a, i)


def projections():
    # Every nonempty subfamily B of each balanced positive fiber at k = 4.
    # Each constrained row uses its own possible image list in this B.
    k = 4
    rows = range(k)
    count = tight = 0
    for x, z in product(halves(k), repeat=2):
        support = [i for i in rows if x[i]]
        fiber = [p for p in permutations(rows) if tuple(z[p[i]] for i in rows) == x]
        assert len(fiber) == factorial(k//2)**2
        for b in powerset(fiber):
            if not b:
                continue
            for u in powerset(support):
                image_sets = [{p[i] for p in b} for i in u]
                assert all(z[j] for images in image_sets for j in images)
                bound = factorial(k-len(u))*prod(map(len, image_sets))
                assert len(b) <= bound
                count += 1
                tight += int(len(b) == bound)
    print("common projections, tight:", count, tight)


def peeling():
    # All families with two coordinates, each indexing the edges on three sites.
    ground = list(product(edges(3), repeat=2))
    count = 0
    for a in powerset(ground):
        for q in (1, 2, 3, 4, 6):
            remaining = list(a)
            used = []
            while remaining:
                freq = Counter(atom for point in remaining for atom in enumerate(point))
                (i, pair), mass = freq.most_common(1)[0]
                if q*mass <= len(remaining):
                    break
                used.append((i, pair))
                remaining = [t for t in remaining if t[i] != pair]
            assert len(used) <= ceil(q*(1+2*log(3)))
            assert all(t in remaining or any(t[i] == e for i, e in used) for t in a)
            assert all(q*sum(t[i] == e for t in remaining) <= len(remaining)
                       for i in range(2) for e in edges(3))
            count += 1
    print("families and thresholds:", count)


def is_forest(part, n):
    labels = list(range(n))
    for i, j in part:
        a, b = labels[i], labels[j]
        if a == b:
            return False
        labels = [a if t == b else t for t in labels]
    return True


def forests():
    n = 6
    count = 0
    for a in powerset(edges(n)):
        parts = [[] for _ in range(isqrt(2*len(a)))]
        adj = {i: set() for i in range(n)}
        for i, j in a:
            adj[i].add(j)
            adj[j].add(i)
        while adj:
            v = min(adj, key=lambda i: len(adj[i]))
            for t, w in enumerate(sorted(adj.pop(v))):
                parts[t].append((min(v, w), max(v, w)))
                adj[w].remove(v)
        assert all(is_forest(part, n) for part in parts)
        assert sorted(e for part in parts for e in part) == list(a)
        count += 1
    print("graphs decomposed:", count)
    # Parallel forest batches with two independent row groups, one edge of
    # each forest per tuple. Each tuple's two tests use separate groups.
    batch = [((0, 1), (4, 5)), ((0, 2), (5, 6)), ((1, 3), (4, 7))]
    hist = Counter(tuple(int(x[a] == x[b] and x[c] == x[d])
                         for (a, b), (c, d) in batch)
                   for x in product(range(2), repeat=8))
    for bits in product(range(2), repeat=3):
        assert hist[bits] == 4*3**(3-sum(bits))
    print("independent tuple patterns:", len(hist))


def alternatives(d):
    # All choices of one swap per four-site group and all balanced words.
    n = 4*d
    groups = [range(4*g, 4*g+4) for g in range(d)]
    masks = list(product(range(2), repeat=d))
    wirings = []
    for swaps in product(*(combinations(g, 2) for g in groups)):
        p = list(range(n))
        for i, j in swaps:
            p[i], p[j] = p[j], p[i]
        wirings.append((p, swaps))
    total = yes = largest = 0
    for x in halves(n):
        used = set()
        for p, swaps in wirings:
            direct = all(not (x[i] and not x[p[i]]) for i in range(n))
            assert direct == all(x[i] == x[j] for i, j in swaps)
            # Guess one colour per group. Check that all other rows stay fixed.
            passes = [tuple(all(p[i] == i or x[i] == c for i in group)
                            for c in (0, 1)) for group in groups]
            verified = [mask for mask in masks
                        if all(passes[g][mask[g]] for g in range(d))]
            assert len(verified) == int(direct)
            used.update(verified)
            total += 1
            yes += int(direct)
        expected = prod(sum(sum(x[i] == c for i in group) >= 2 for c in (0, 1))
                        for group in groups)
        assert len(used) == expected
        largest = max(largest, len(used))
    assert largest == 2**d
    print("groups, tests, positives, maximum colour lists:", d, total, yes, largest)


if __name__ == "__main__":
    projections()
    peeling()
    forests()
    for size in (1, 2, 3):
        alternatives(size)
