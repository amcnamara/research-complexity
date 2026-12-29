"""Tiny checks of common rows, tree rank, and the translated scalar relation."""
from collections import Counter
from functools import cache
from itertools import combinations, permutations, product

from cuts import indices, sets, span, systematic


def rank_trees():
    # Every nontrivial affine coset in four coordinates and all nonempty
    # subsets of its witnesses, with arbitrary adaptive negative choices.
    n = 4
    count = tight = 0
    for K in {s for s, _ in systematic(n)}:
        for a in sets(n):
            points = sorted(a ^ x for x in K)
            if a != points[0] or a == 0:
                continue
            neg = [(Y, sum(x & ~Y == 0 for x in K).bit_length()-1)
                   for Y in sets(n) if all(x & ~Y for x in points)]

            @cache
            def support(rows):
                mask = 0
                for i in indices(rows):
                    mask |= points[i]
                return mask

            @cache
            def maximum(rows, d):
                best = 1
                left = (rows-1) & rows
                while left:
                    right = rows ^ left
                    shared = support(left) & support(right)
                    if left < right and any(v <= d and not (shared & ~Y) for Y, v in neg):
                        best = max(best, maximum(left, d) + maximum(right, d))
                    left = (left-1) & rows
                return best

            for rows in range(1, 1 << len(points)):
                rank = len(span([(1 << n) | points[i] for i in indices(rows)])).bit_length()-1
                for d in range(n):
                    best = maximum(rows, d)
                    bound = (1 << d) * max(1, rank-d)
                    assert best <= bound
                    tight += int(best == bound and d > 0 and rank > d+1)
                    count += 1
    print("tree optima", count, "nonzero-d tight in linear range", tight)


def balanced():
    # Uniformity of the one-edge table for each demanded pattern.
    for q in (4, 6):
        words = [x for x in sets(q) if x.bit_count() == q//2]
        for a, b in product(sets(1), repeat=2):
            counts = Counter()
            for i, j in permutations(range(q), 2):
                counts.update(x for x in words if (x >> i & 1, x >> j & 1) == (a, b))
            assert set(counts) == set(words) and len(set(counts.values())) == 1
    # Edge 0 joins vertices 0 and 1 in the cycle, etc. Test both
    # one-edge paths and repeated row bits on longer paths.
    count = 0
    for n, paths in ((3, ((0,), (1,), (2,))),
                     (4, ((0, 1), (2, 3))),
                     (5, ((0, 1), (2,), (3,)))):
        def boundary(x):
            return x ^ (((x << 1) & ((1 << n)-1)) | (x >> (n-1)))

        for charge in sets(n):
            if not charge.bit_count() % 2:
                continue
            for j, path in enumerate(paths):
                start, end = path[0], (path[-1]+1) % n
                base = next(x for x in sets(n) if boundary(x) ^ charge == 1 << start)
                slope = sum(1 << e for e in path)
                for word in sets(len(paths)):
                    row = sum(1 << e for i in indices(word) for e in paths[i])
                    bad = charge ^ boundary(base ^ (slope & row))
                    assert bad == 1 << (end if word >> j & 1 else start)
                    count += 1
    print("balanced marginal patterns", 8, "cycle defects", count)


def translated():
    # Two even triples have two independent receiver units modulo U.
    U = span([3, 5, 24, 40])
    embed = [0, 1, 8, 9]
    assert all(i == 0 or embed[i] not in U for i in sets(2))
    projections = [sum(1 << i for i in c) for j in range(3)
                   for c in combinations(range(6), j)]
    count = tests = 0
    for V in (span([]), span([1]), span([2]), span([3]), span([1, 2])):
        space = {a ^ embed[v] for a in U for v in V}
        info = next(S for S in sets(6) if 2**S.bit_count() == len(space)
                    and len({a & S for a in space}) == len(space))
        for tau, mask in product(sets(6), sets(2)):
            xs = [x for x in sets(2) if x & ~mask == 0]
            expected = {x for x in xs if tau ^ embed[x] in space}
            full = {(x, h) for x in xs for h in space if h ^ embed[x] == tau}
            assert {x for x, _ in full} == expected
            if tau == 0:
                assert expected == set(xs) & V
            count += 1
            # Local test misses one control per type. Expose all translated
            # scalar positions in S, and every open x, o, p and carrier.
            for S in projections:
                present = 0
                for x, u, w, a in product(xs, sets(1), sets(1), space):
                    h = embed[x] ^ a ^ (tau if w else 0)
                    if (h ^ tau) & S:
                        continue
                    o = x ^ (3*u)
                    p = w ^ u ^ ((h & info).bit_count() & 1)
                    present |= x | (o << 2) | (p << 4) | (u << 5)
                assert present == mask | 60
                tests += 1
    print("translated scalar cases", count, "projected list tests", tests)


if __name__ == "__main__":
    rank_trees()
    balanced()
    translated()
