"""Finite checks for (14), (15) and the path / cycle summation."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, permutations
from math import comb, factorial, perm


def matching(edges):
    return len({i for i, j in edges}) == len(edges) == len({j for i, j in edges})


def parts(hits, changed, prescribed):
    """Return chains and cycles, keeping the prescribed slot order."""
    pairs = hits
    slots = [a for a in range(len(pairs)) if pairs[a] in changed]
    links = {a: b for a in slots for b in slots if (pairs[b][0], pairs[a][1]) in prescribed}
    assert len(set(links.values())) == len(links)
    assert all(a != b for a, b in links.items())
    seen = set()
    paths, cycles = [], []
    for a in slots:
        if a in links.values():
            continue
        path = [a]
        while path[-1] in links:
            path.append(links[path[-1]])
        seen.update(path)
        paths.append(tuple(path))
    for a in slots:
        if a not in seen:
            cycle = [a]
            while links[cycle[-1]] != a:
                cycle.append(links[cycle[-1]])
            seen.update(cycle)
            cycles.append(tuple(cycle))
    assert set(slots) == seen
    assert len(prescribed) == 2*len(slots) - len(links)
    assert len(paths) == len(prescribed) - len(slots)
    return tuple(paths), tuple(cycles)


def prices(n, m, pool):
    """Count directly over (D, pi) pairs, then condition on (H, changed, A)."""
    assert len(pool) == n
    counts = Counter()
    for pick in combinations(pool, m):
        if not matching(pick):
            continue
        rows, cols = (set(t) for t in zip(*pick))
        for p in permutations(range(n)):
            if {p[i] for i in rows} != cols:
                continue
            available = [(i, j) for i, j in enumerate(p) if (i, j) not in pool]
            for h in range(len(available)+1):
                for hits in combinations(available, h):
                    changed = tuple(e for e in hits if e[0] in rows)
                    ends = {(i, j) for i, j in pick if any(i == u or j == v for u, v in changed)}
                    counts[hits, changed, frozenset(ends)] += 1
    path_count = cycle_count = 0
    for (hits, changed, prescribed), count in counts.items():
        h, r, s = len(hits), len(changed), len(prescribed)
        paths, cycles = parts(hits, changed, prescribed)
        path_count += any(len(path) > 1 for path in paths)
        cycle_count += bool(cycles)
        fixed = set(hits) - set(changed)
        legal = sum(matching(prescribed.union(left, fixed))
                    for left in combinations(pool - prescribed, m-s))
        assert count == legal * factorial(m-r) * factorial(n-m-h+r)
        conditional = Fraction(legal, comb(n-s, m-s))
        price = Fraction(perm(m, s), perm(n, s)*perm(m, r)*perm(n-m, h-r))
        assert conditional * price == Fraction(count, factorial(n))
    assert path_count and cycle_count
    return len(counts), sum(counts.values()), path_count, cycle_count


def reveal():
    # Force two new edges, one changed and one unchanged input pair.
    # Show a third new edge and another pair in the complement.
    pool = [(i, i) for i in range(6)] + [(4, 6), (6, 5)]
    groups = defaultdict(Counter)
    candidates = [tuple(pool[:2])+d for d in permutations(pool[2:], 2)
                  if matching(d)]
    for d in candidates:
        rows, cols = zip(*d)
        complement = sorted(set(range(7))-set(rows))
        for image in permutations(range(4)):
            if image[0] != 1:
                continue
            for targets in permutations(set(range(7))-set(cols)):
                for pair in zip(complement, targets):
                    groups[image, d[2], pair][d[3]] += 1
    for (_, third, pair), freqs in groups.items():
        options = {d[-1] for d in candidates if d[2] == third and matching((*d, pair))}
        assert set(freqs) == options and set(freqs.values()) == {factorial(2)}
    return len(groups), sum(sum(f.values()) for f in groups.values())


def weighted():
    # Allow the pool to depend on the entire hit set. Only the common
    # degree bounds and E are needed in the component count.
    n = 5
    theta = Fraction(3, n)
    reservoir = {(i, i) for i in range(n)} | {(i, (i+1) % n) for i in range(n)}
    reservoir.update({(1, 0), (2, 1)})
    eligible = reservoir - {(0, 1)}
    pools = {}
    rows, cols = Counter(), Counter()
    for h in range(4):
        for hits in combinations(sorted(eligible), h):
            if not matching(hits):
                continue
            pool = sorted(reservoir.difference(hits))
            if sum(i+j for i, j in hits) % 2:
                pool.reverse()
            pool = pool[:n]
            pools[hits] = pool
            rows |= Counter(i for i, j in pool)
            cols |= Counter(j for i, j in pool)
    total = Counter()
    for hits, pool in pools.items():
        for r in range(len(hits)+1):
            for changed in combinations(hits, r):
                fixed = set(hits) - set(changed)
                for s in range(r, min(3, 2*r)+1):
                    for prescribed in combinations(pool, s):
                        if not matching(fixed.union(prescribed)):
                            continue
                        if any(not any(i == u or j == v for u, v in changed) for i, j in prescribed):
                            continue
                        if any(not any(i == u for i, j in prescribed) or
                               not any(j == v for i, j in prescribed) for u, v in changed):
                            continue
                        paths, cycles = parts(hits, changed, prescribed)
                        total[len(hits)-r, paths, cycles] += theta**(s-r)
    single = sum(rows[i] * cols[j] for i, j in eligible)
    left = max(sum(rows[i] for i, j in eligible if j == x) for x in range(n))
    right = max(sum(cols[j] for i, j in eligible if i == x) for x in range(n))
    for (unchanged, paths, cycles), weight in total.items():
        bound = len(eligible)**unchanged * len(reservoir)**sum(map(len, cycles))
        for path in paths:
            bound *= theta * (single if len(path) == 1 else
                              len(reservoir)**(len(path)-1) * left * right)
        assert weight <= bound
    assert any(cycles for _, _, cycles in total)
    assert any(len(path) >= 2 for _, paths, _ in total for path in paths)
    return len(pools), len(total)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    for pool in ({(i, i) for i in range(6)},
                 {(0, 0), (0, 1), (1, 1), (2, 2), (3, 3), (4, 3)}):
        print("classes, tuples, linked path classes, cycle classes", prices(6, 3, pool))
    print("forced reveal classes and tuples", reveal())
    print("varying pools and patterns", weighted())
