"""Exhaustive small instances for counts.md and landmarks.md."""
from itertools import combinations, product


def subsets(s):
    s = tuple(s)
    for k in range(len(s) + 1):
        for t in combinations(s, k):
            yield frozenset(t)


def parts(n):
    if n == 0:
        yield ()
        return
    for p in parts(n - 1):
        yield p + (frozenset({n - 1}),)
        for j, c in enumerate(p):
            yield p[:j] + (c | {n - 1},) + p[j + 1:]


def lookup(part):
    return {i: c for c in part for i in c}


def counted(n, part, d, a):
    c = lookup(part)
    u = {i for i in a - d if not (c[i] & d)}
    bits = {('min', min(s & d)) for s in part if s & d}
    bits.update(('amb', i) for i in a - d)
    for i in u:
        for h in range(n.bit_length()):
            if len(c[i]) < 2 ** (h + 1):
                bits.add((h, i))
    return bits


def test_counts():
    n = 5
    full = frozenset(range(n))
    cases = refinements = 0
    for part in parts(n):
        c = lookup(part)
        refine = [p for p in parts(n) if len(p) == len(part) + 1
                  and all(s <= c[min(s)] for s in p)]
        for d, a in product(subsets(full), repeat=2):
            bits = counted(n, part, d, a)
            mins = {i for i in full if ('min', i) in bits}
            y = d | {i for i in full if ('amb', i) in bits}
            assert y == d | a
            for i in y:
                for j in y:
                    marked = [v for v in (i, j) if (n.bit_length() - 1, v) in bits]
                    if not marked:
                        def representative(v):
                            candidates = [t for t in mins if all(
                                v not in c[m] for m in mins - {t})]
                            assert len(candidates) == 1
                            return candidates[0]
                        together = representative(i) == representative(j)
                    elif len(marked) == 1:
                        together = False
                    else:
                        def grade(v):
                            return min(h for h in range(n.bit_length()) if (h, v) in bits)
                        together = (grade(i) == grade(j) and
                                    len(full - c[i] - c[j]) > n - 2 ** (grade(i) + 1))
                    assert together == (j in c[i])
            for p in refine:
                assert bits <= counted(n, p, d, a)
                refinements += 1
            for i in full - a:
                assert bits <= counted(n, part, d, a | {i})
            cases += 1
    print("partitions with two masks, single refinements", cases, refinements)


def reach(vertices, edges):
    c = {i: frozenset({i}) for i in vertices}
    for i, j in edges:
        if i in c and j in c:
            block = c[i] | c[j]
            for v in block:
                c[v] = block
    return c


def test_boundary():
    # Arbitrary representatives, including representatives that are not
    # the first vertex of their entire component.
    v = frozenset(range(4))
    cases = leaked = 0
    for edges in subsets(combinations(v, 2)):
        global_part = reach(v, edges)
        for reps in subsets(v):
            if any(len(c & reps) > 1 for c in global_part.values()):
                continue
            for t in reps:
                for s in subsets(v):
                    if t not in s:
                        continue
                    local = reach(s, edges)
                    cut = {a for i, j in edges for a, b in ((i, j), (j, i))
                           if a in s and b not in s}
                    inside = {i for i in s if not (local[i] & (cut | (reps - {t})))}
                    outside = {i for i in s if t not in local[i]}
                    assert (s == inside | outside) == (global_part[t] <= s)
                    if s == inside | outside:
                        for i in s:
                            if t in global_part[i]:
                                assert i in inside and i not in outside
                            elif global_part[i] & reps:
                                assert i not in inside and i in outside
                                leaked += int(not (local[i] & (reps - {t})))
                            else:
                                assert i in outside
                    cases += 1
    assert leaked > 0
    # An explicit error from omitting the boundary restriction. A contribution
    # at 1 belongs with representative 2 outside the piece {0,1}.
    assert reach({0, 1}, {(1, 2)})[1].isdisjoint({2})
    print("boundary tests, foreign terms blocked only at boundary", cases, leaked)


def ranks():
    count = 0
    for prices in product(range(5), repeat=3):
        r = min(prices)
        for truth in (0, 1):
            for guesses in product(range(2), repeat=len(prices)):
                outputs = [truth if p == r else g for p, g in zip(prices, guesses)]
                assert all(p >= r + 1 or out for p, out in zip(prices, outputs)) == truth
                for f in range(7):
                    result = [(x, y) for x in range(7) for y in range(5)
                              if x <= f and y <= r and x + y == r + f]
                    assert result == [(f, r)]
                    count += 1
    print("masked decision and split rank tests", count)


if __name__ == "__main__":
    test_counts()
    test_boundary()
    ranks()
