"""Finite equality checks for orbit coefficients, without optimization.

Each law is a uniform relabelling of one small subcubic graph. The vote
is degree zero or one. The order on queried sites of degree at least two
is a fixture for testing gap/tie accounting, unrelated to any machine.
"""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, permutations, product
from math import comb, prod

N, K = 6, 4
names = tuple(range(N))
sets = [tuple(a) for k in range(K + 1) for a in combinations(names, k)]


def project(answer, keep):
    ranks = sorted({r for x, r, _ in answer if x in keep and r >= 0})
    return tuple((x, ranks.index(r) if r >= 0 else -1, b)
                 for x, r, b in answer if x in keep)


def visible(answer):
    return {v for _, _, ball in answer for v, _ in ball}


def vote(answer, x):
    return len(next(b for y, _, b in answer if x == y)) <= 2


def images(edges, classes):
    """Enumerate the exact supports and orbit keys independently of folding."""
    g = [set() for _ in names]
    for x, y in edges:
        g[x].add(y)
        g[y].add(x)
    assert all(1 <= len(g[i]) <= 3 for i in names[1:]) and not g[0]
    ballots = sum(len(b) <= 1 for b in g)
    if len(classes) == 3:
        assert all((len(g[i]) <= 1) == (i < N // 2) for i in names)
    mass = {a: Counter() for a in sets}
    orbit = defaultdict(set)
    size = 0
    for parts in product(*(permutations(c) for c in classes)):
        size += 1
        new = {v: w for c, image in zip(classes, parts) for v, w in zip(c, image)}
        rows = []
        for v in names:
            u = g[v] | {v}
            ball = tuple(sorted((new[x], tuple(sorted(new[y] for y in g[x] & u)))
                                for x in u))
            rows.append((new[v], (v - 1) // 2 if len(g[v]) >= 2 else -1, ball))
        rows.sort()
        for a in sets:
            e = project(rows, {new[v] for v in a})
            mass[tuple(x for x, _, _ in e)][e] += 1
            orbit[a].add(e)
    key, prob = {}, {}
    for group in orbit.values():
        tag = min(group)
        for e in group:
            assert key.setdefault(e, tag) == tag
            freq = mass[tuple(x for x, _, _ in e)][e]
            assert prob.setdefault(tag, Fraction(freq, size)) == Fraction(freq, size)
    return mass, key, prob, ballots


def weighted(children, fixed, classes, key, stats):
    """Retain just initial-slot subsets and weight by binomial products."""
    pools = [sorted(set(c) - fixed) for c in classes]
    direct = Counter(key[e] for e in children)
    folded, slots = Counter(), Counter()
    for e in children:
        seen = visible(e)
        counts = [len(seen.intersection(u)) for u in pools]
        if any(list(sorted(seen.intersection(u))) != u[:m] for m, u in zip(counts, pools)):
            continue
        weight = prod(comb(len(u), m) for m, u in zip(counts, pools))
        slots[key[e]] += 1
        folded[key[e]] += weight
        stats["weighted_shapes"] += weight > 1
        stats["shapes"] += 1
    assert folded == direct
    stats["repeated_slots"] += max(slots.values()) > 1
    stats["named_terms"] += len(children)
    return folded


def check(edges, classes, stats):
    mass, key, prob, b = images(edges, classes)
    for a in sets:
        if len(a) == K:
            continue
        for x in set(names) - set(a):
            fine = tuple(sorted((*a, x)))
            extensions = defaultdict(list)
            for child in mass[fine]:
                extensions[project(child, a)].append(child)
            assert extensions.keys() == mass[a].keys()
            for e, children in extensions.items():
                fixed = visible(e) | {x}
                stats["visible"] += x in visible(e)
                stats["rows"] += 1
                stats["ties"] += any(len({r for _, r, _ in f if r >= 0})
                                     < sum(r >= 0 for _, r, _ in f) for f in children)
                terms = weighted(children, fixed, classes, key, stats)
                assert sum(count * prob[idx] for idx, count in terms.items()) == prob[key[e]]
    if len(classes) == 2:
        win = []
        for a in [(1,), (1, 2)]:
            terms = weighted(mass[a], set(a), classes, key, stats)
            # All queried bits must be one, a symmetric predicate for a pair.
            win.append(sum(count * prob[idx] for idx, count in terms.items()
                           if all(vote(idx, x) for x, _, _ in idx)))
        p, q = win
        mean = 1 + (N - 1) * p
        second = 1 + 3 * (N - 1) * p + (N - 1) * (N - 2) * q
        assert (mean, second) == (b, b * b)
        split = N * (N + 1) - (4 * N + 2) * mean + 4 * second
        centred = N**2 - 4 * N * mean + 4 * second
        assert split == (N - 2 * b) * (N + 1 - 2 * b)
        assert centred == (N - 2 * b)**2
        print("votes, split, four times square", b, int(split), int(centred))


if __name__ == "__main__":
    path = [(1, 3), (3, 4), (4, 5), (5, 2)]
    cycle = path + [(1, 2)]
    triangle = [(1, 2), (3, 4), (4, 5), (5, 3)]
    fork = [(1, 5), (2, 5), (3, 5), (3, 4)]
    for groups, fixtures in [([(0,), (1, 2), (3, 4, 5)], [path, triangle]),
                             ([(0,), names[1:]], [path, triangle, cycle, fork])]:
        stats = Counter()
        for edges in fixtures:
            check(edges, groups, stats)
        assert stats["ties"] and stats["repeated_slots"] and stats["visible"]
        print(len(groups), "classes", sorted(stats.items()))
