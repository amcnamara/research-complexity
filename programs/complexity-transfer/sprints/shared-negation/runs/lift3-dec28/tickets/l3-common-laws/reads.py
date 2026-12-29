"""Finite projection, incomplete-table and block-alignment checks, no large instances."""
from collections import Counter
from itertools import product


def dot(x, y):
    return (x & y).bit_count() & 1


def hull_sum(left, right):
    # Same sign test as the circuit, on a two-bit key plus one observation.
    vals = [{dot(t, x) ^ dot(t, y) for x in left for y in right} for t in range(8)]
    return {z for z in range(8) if all(dot(t, z) in vals[t] for t in range(8))}


def subsets(values):
    return [set(x for x, take in zip(values, pattern) if take)
            for pattern in product((0, 1), repeat=len(values))]


def check():
    patterns = set()
    counts = Counter()
    # One early bit, a two-bit boundary, and two later bits forming the payload.
    # The two equations are the early bit and one form supported on the boundary.
    for row, aux in product((2, 4, 6), range(8)):
        def equations(x):
            return (x & 1) + 2 * dot(x, row)

        def observation(pair):
            x, a = pair
            return (x >> 1) + (a << 2)

        fibers = [[] for _ in range(4)]
        for x, a in product(range(8), range(2)):
            fibers[equations(x ^ aux*a)].append((x, a))
        for h1, h2 in product(range(8), repeat=2):
            def key(pair):
                w = observation(pair)
                return 2*dot(w, h2) + dot(w, h1)

            if len({key(pair) for pair in fibers[0]}) != 4:
                continue
            counts['good'] += 1
            # All possible single linear observations on the underlying graph.
            for linear in range(8):
                tables = [{key(pair) + 4*dot(pair[0], linear) for pair in fiber}
                          for fiber in fibers]
                for x in range(8):
                    # Q agrees on the early bit and boundary. In this small instance
                    # we can add the early and boundary contributions separately.
                    i, j = equations(x & 1), equations(x & 6)
                    candidate = hull_sum(tables[i], tables[j])
                    assert candidate == tables[i ^ j]
                    requested = key((x, 0))
                    replies = {r >> 2 for r in candidate if r % 4 == requested}
                    assert replies == {dot(x, linear)}
                    counts['full'] += 1
                    counts['wrong_without_label'] += len({r >> 2 for r in candidate}) == 2
                    # A unit key test alone would accept the off-graph mark.
                    off = x + 8*(1-dot(x, linear))
                    assert off not in {y + 8*dot(y, linear) for y in range(8)}
                    assert key((off % 8, 0)) in {r % 4 for r in candidate}
                    counts['key_alone_not_membership'] += 1
                # One representative per distinct truth table, treated below.
                patterns.add(tuple(tuple(sorted(t)) for t in tables))
    for tables in patterns:
        for i, j in product(range(4), repeat=2):
            truth = set(tables[i ^ j])
            for left, right in product(subsets(tables[i]), subsets(tables[j])):
                partial = hull_sum(left, right)
                assert partial <= truth
                counts['partial'] += 1
                counts['enlarged'] += partial != {x ^ y for x in left for y in right}
    # Intersect all ways of arriving at a rank. Successive windows shrink on skips too.
    for s in range(1, 10):
        for rank in range(s):
            answer = {}
            for steps in product((0, 1), repeat=s):
                r = rank
                pos = list(range(r, r + 4 + s))
                for i, inc in enumerate(steps, 1):
                    r += inc
                    pos = pos[1:] if inc else pos[:-1]
                    assert pos == list(range(r, r + 4 + s - i))
                    assert answer.setdefault((i, r), pos) == pos
                    counts['steps'] += 1
    assert counts['enlarged'] and counts['wrong_without_label']
    return dict(counts)


if __name__ == '__main__':
    print(check())
