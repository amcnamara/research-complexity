"""Finite checks of the two streams and their observation arguments."""
from collections import Counter, defaultdict
from itertools import combinations, permutations


def folded(m):
    """List head positions before each tick. Check every edge in the folded bags."""
    n = 1 << m
    visits = []
    group = []

    def tick(depth, data, work, stack):
        visits.append((data, work, stack))
        group.append(depth)

    # Input mode, unary length, then blank. Counter delimiters at 0 and m+1.
    for i in range(m + 2):
        tick(1, i, i, 0)
    for i in range(m, 0, -1):
        tick(1, m+1, i, 0)
    tick(1, m+1, 0, 0)
    for depths in (range(1, n+1), range(n, 0, -1)):
        for depth in depths:
            for i in range(m + 2):
                tick(depth, m+1, i, depth)
            for i in range(m, -1, -1):
                tick(depth, m+1, i, depth)
    active = len(group)
    for i in range(13):
        tick(0, m+1, 0, 1)
    assert all(all(abs(x-y) <= 1 for x, y in zip(prev, cur))
               for prev, cur in zip(visits, visits[1:]))
    latest = {}
    edges = {(i, i+1) for i in range(len(group)-1)}
    for i, row in enumerate(visits):
        for tape, cell in enumerate(row):
            key = tape, cell
            if key in latest:
                edges.add((latest[key], i))
            latest[key] = i
    by_depth = defaultdict(set)
    for i in range(active):
        by_depth[group[i]].add(i)
    bags = [{i, i+1} for i in range(len(group)-2, active-2, -1)]
    bags.extend(by_depth[i] | by_depth[i+1] for i in range(1, n))
    occurrence = defaultdict(set)
    for b, bag in enumerate(bags):
        for v in bag:
            occurrence[v].add(b)
    for v in range(len(group)):
        assert occurrence[v]
        assert len(occurrence[v]) == max(occurrence[v]) - min(occurrence[v]) + 1
    assert all(occurrence[i] & occurrence[j] for i, j in edges)
    assert max(map(len, bags)) == 10*m + 15
    return len(visits), len(edges), max(map(len, bags))


def butterfly(m):
    """Compare the two append tapes with the shift rule at every vertex."""
    n = 1 << m
    edges = []
    for layer in range(m):
        tapes = [[], []]
        for src in range(n):
            tape = int(src >= n//2)
            for bit in range(2):
                dst = (2*src + bit) % n
                edge = (layer*n+src, (layer+1)*n+dst)
                tapes[tape].append(edge)
                edges.append(edge)
        for dst, (left, right) in enumerate(zip(*tapes, strict=True)):
            assert left[1] == right[1] == (layer+1)*n+dst
            assert left[0] == layer*n + dst//2
            assert right[0] == left[0] + n//2
    assert len(set(edges)) == 2*m*n
    paths = Counter()
    for src in range(n):
        for dst in range(n):
            k = src
            for i in range(m):
                b = (dst >> (m-i-1)) & 1
                u = (k*2+b) % n
                paths[(i*n+k, (i+1)*n+u)] += 1
                k = u
            assert k == dst
    assert set(paths) == set(edges)
    assert set(paths.values()) == {n//2}
    return edges


def defect_check():
    """For four inputs, even three deletions leave a strict input majority."""
    n, size = 4, 12
    edges = butterfly(2)
    incidence = [(1 << a) | (1 << b) for a, b in edges]
    stars = [frozenset(i for i, ends in enumerate(edges) if v in ends)
             for v in range(size)]
    # All 65536 bit assignments, grouped by the vector of failed equations.
    flips = defaultdict(list)
    for word in range(1 << len(edges)):
        wrong = 1  # odd charge at input zero
        for i, pair in enumerate(incidence):
            if word & (1 << i):
                wrong ^= pair
        if wrong.bit_count() <= 1:
            flips[wrong].append(word)
    assert not flips[0]
    assert all(len(flips[1 << v]) == 32 for v in range(size))
    rows, comparisons, restrictions, tests = {}, 0, 0, 0
    for r in range(n):
        for subset in combinations(range(len(edges)), r):
            F = frozenset(subset)
            groups = [{i} for i in range(size)]
            for i, (a, b) in enumerate(edges):
                if i not in F:
                    merged = groups[a] | groups[b]
                    for v in merged:
                        groups[v] = merged
            giant, = set(frozenset(g) for g in groups
                          if len(g & set(range(n))) > n//2)
            mask = sum(1 << i for i in F)
            for v in giant:
                row = Counter(w & mask for w in flips[1 << v])
                assert rows.setdefault(F, row) == row
                comparisons += 1
            for v, star in enumerate(stars):
                if star <= F:
                    bits = sum(1 << i for i in star)
                    assert all((w & bits).bit_count() % 2 == int(v == 0)
                               for w in rows[F])
                    tests += 1
            for i in F:
                smaller = Counter()
                for w, count in rows[F].items():
                    smaller[w & ~(1 << i)] += count
                assert smaller == rows[F - {i}]
                restrictions += 1
    return len(rows), comparisons, restrictions, tests


def zero_ranks():
    """A full cycle control for strict rise, wrap and non-unit jumps."""
    orders = good = bad_rises = 0
    for s in range(1, 9):
        for order in permutations(range(s)):
            orders += 1
            delta = [order[(i+1) % s] - order[i] - 1 + s*int(i == s-1)
                     for i in range(s)]
            assert sum(delta) == 0
            if min(delta) >= 0:
                assert order == tuple(range(s))
                good += 1
            if max(delta) > 0:
                assert min(delta) < 0
                bad_rises += 1
    return orders, good, bad_rises


if __name__ == "__main__":
    folds = [folded(m) for m in range(1, 11)]
    print("nested ticks, edges, largest bag", sum(t for t, _, _ in folds),
          sum(e for _, e, _ in folds), max(b for _, _, b in folds))
    print("butterfly edges, paths", sum(len(butterfly(m)) for m in range(2, 9)),
          sum(4**m for m in range(2, 9)))
    print("edge sets, defect laws, restrictions, stars", *defect_check())
    print("rank orders, exact, excessive rise", *zero_ranks())
