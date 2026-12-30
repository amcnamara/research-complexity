"""Small incidence and span checks. Only prescribed matching words and
additive order slacks are tested. There is no optimization oracle.
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations, permutations, product

I = range(4)
BOTH = range(2)
ALL = frozenset(I)


def matchings():
    for k in range(5):
        for rows in combinations(I, k):
            for cols in permutations(I, k):
                yield dict(zip(rows, cols))


def coords(side, j):
    return 4+4*side+j


@lru_cache(None)
def word(i, left, right):
    bits = [i]+[coords(0, a) for a in left]+[coords(1, a) for a in right]
    return frozenset(combinations(sorted(bits), 2)) | frozenset((a,) for a in bits)


def vertex(i, s, chosen, match):
    left, right = (chosen, ALL) if s == 0 else (match, chosen)
    assert left == match or (not right and left <= match) or (right == ALL and match <= left)
    return word(i, left, right)


def fill(i, s, part, targets, assignment, match):
    head = list(part)
    if s == 0 and match & part:
        a, = match
        head.remove(a)
        head.insert(0, a)
    lengths = {j: assignment.get((i, s, j), int(i == 0 and s == 0 and bool(match)))
               for j in targets}
    return head, lengths


def zero(head, lengths, chosen):
    return all((v in chosen) <= (u in chosen)
               for j, length in lengths.items()
               for a, k in enumerate(head)
               for u, v in ([(k, j)] if a < length else [(j, k)]))


def exercise(a, full):
    # Two prefix labels and two targets per side. Label zero is the dummy selector.
    lp = {a.get(0, 0)}
    lp.add(next(j for j in I if j not in lp))
    part = (frozenset(lp), frozenset((0, 1)))
    targets = tuple(ALL-p for p in part)
    cells = [(i, s, j) for i in I if i != 0 for s in BOTH for j in sorted(targets[s])
             if s == 1 or j != a.get(i)]
    cases = product((1, 2), repeat=len(cells)) if full else [(1,)*len(cells), (2,)*len(cells)]
    fingerprints = set()
    tests = pairs = 0
    for choices in cases:
        assignment = dict(zip(cells, choices, strict=True))
        rows = {}
        for i in I:
            match = frozenset((a[i],)) if i in a else frozenset()
            # Conditions on the opposite side when one family is varied.
            for s in BOTH:
                head, lengths = fill(i, s, part[s], targets[s], assignment, match)
                assert zero(head, lengths, match if s == 0 else ALL)
                for j in sorted(targets[s]):
                    if i == 0:
                        continue
                    if (i, s, j) not in assignment:
                        assert lengths[j] == 0 and j in match and s == 0
                        continue
                    prefix = frozenset(head[:lengths[j]])
                    rows[i, s, j] = prefix
                    prev = frozenset(k for k in targets[s] if (lengths[k], k) < (lengths[j], j))
                    before = prefix | prev
                    assert zero(head, lengths, before)
                    assert zero(head, lengths, before | {j})
                    base, after = (vertex(i, s, u, match) for u in (before, before | {j}))
                    target = coords(s, j)
                    opposite = ALL if s == 0 else match
                    incident = [i]+[coords(s, k) for k in before]+[coords(1-s, k) for k in opposite]
                    expected = {(target,)} | {tuple(sorted((target, k))) for k in incident}
                    assert base <= after and after-base == expected
                    pairs += 1

                if i == 0:
                    base = match if s == 0 else frozenset()
                    j, k = sorted(targets[s])
                    points = []
                    for t in (set(), {j}, {k}, {j, k}):
                        assert zero(head, lengths, base | t)
                        points.append(vertex(i, s, base | t, match))
                    v = Counter(points[0])
                    v.update(points[3])
                    v.subtract(points[1])
                    v.subtract(points[2])
                    assert +v == Counter({(coords(s, j), coords(s, k)): 1}) and not -v
        signature = tuple(rows[c] for c in cells)
        assert signature not in fingerprints
        fingerprints.add(signature)
        tests += 1
    if full:
        for r in range(len(cells)+1):
            # A coordinate vertical space permits changes in the first r cells.
            sizes = Counter(sig[r:] for sig in fingerprints)
            assert max(sizes.values()) == 2**r
    return tests, pairs


def separated():
    # Twice the coordinates in the mixture of two different origins.
    z1, z2 = (1, 0), (0, 1)
    u, v, pair = sum(z1), sum(z2), 1
    assert max(0, u+v-2) <= pair <= min(u, v)
    assert pair > sum(map(min, z1, z2))


if __name__ == "__main__":
    separated()
    total = count = runs = 0
    for a in matchings():
        n, p = exercise(a, a in ({}, {0: 2, 3: 1}, dict(zip(I, I))))
        total += n
        count += p
        runs += 1
    print("matchings, arrays, actual increments", runs, total, count)
