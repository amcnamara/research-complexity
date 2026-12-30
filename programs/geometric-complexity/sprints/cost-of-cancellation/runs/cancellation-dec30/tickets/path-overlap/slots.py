"""Check dimensions and actual winning labels in the overlapping star control."""

from itertools import combinations, product
from math import comb, gcd

word = frozenset


def rank(rows):
    """Fraction-free elimination, preserving the row span over Q."""
    pivots = {}
    for r in rows:
        while any(r):
            j = next(i for i, x in enumerate(r) if x)
            if j not in pivots:
                pivots[j] = r
                break
            a = pivots[j]
            r = [a[j]*x - r[j]*y for x, y in zip(r, a, strict=True)]
            g = gcd(*r)
            if g > 1:
                r = [x//g for x in r]
    return len(pivots)


def order(i, m, mask):
    tail = [j for j in range(m) if j != i]
    for k in range(len(tail)//2):
        if mask >> k & 1:
            tail[2*k], tail[2*k+1] = tail[2*k+1], tail[2*k]
    return [i, *tail]


def label(m, side, i, s, mask):
    return word([side*m+i, *((1-side)*m+j for j in order(i, m, mask)[:s])])


def build(m):
    # One slot for each shared diagonal. The first supplies the carry.
    slots = [{word((i, m+i))} for i in range(m)]
    pairs = iter(word((i, m+j)) for i, j in product(range(m), repeat=2) if i != j)
    zeros = []
    for i in range(m):
        for s in [0, *range(2, m+1)]:
            t = {0: 2, 2: 0}.get(s, s)
            # All disjoint transpositions toggled at once suffice to generate
            # the two possible prefixes at any one position.
            row = {label(m, side, i, length, mask)
                   for side, length in enumerate((s, t)) for mask in (0, -1)}
            if s >= 3:
                row.add(next(pairs))
                slots.append(row)
            else:
                zeros.append(row)
    slots.extend(zeros)
    slots.extend({edge} for edge in pairs)
    slots.append({word()})
    flat = [w for row in slots for w in row]
    assert len(set(flat)) == len(flat)
    assert len(slots) == (m+1)**2
    assert len(flat) == 2*m*m + m + m*(m-1) + 1 + 2*m*((m-1)//2)
    return slots


def displayed(m, w):
    return [int(i in w) for i in range(2*m)] + [
        int(i in w and j in w) for i, j in combinations(range(2*m), 2)]


def diff(a, b):
    return [x-y for x, y in zip(a, b, strict=True)]


def check_case(m):
    slots = build(m)
    n = m*(m+1)
    r = n-1
    dim = m*(2*m+1)
    directions = []
    raw = []
    cases = 0
    for side in (0, 1):
        masks = product(range(2**((m-1)//2)), repeat=m) if m <= 4 else [(0,)*m]
        for switches in masks:
            # Side one, second row, interchanges its first two tail labels.
            mask = tuple(v ^ int(side == 1 and i == 1)
                         for i, v in enumerate(switches))
            selector = {side*m+i for i in range(m)}
            pos = [{(1-side)*m+j: a for a, j in enumerate(order(i, m, v), 1)}
                   for i, v in enumerate(mask)]
            penalty = m*m+1

            def score(w):
                u = w & selector
                x = w - selector
                return (penalty*(1-(len(u)-1)**2) + len(x)**2 -
                        sum(2*pos[i % m][j]-1 for i in u for j in x))

            hits = [[w for w in row if score(w) == penalty] for row in slots]
            assert all(score(w) <= penalty for row in slots for w in row)
            assert list(map(len, hits)) == [1]*n+[0]*(m+1)
            actual = [row[0] for row in hits[:n]]
            assert set(actual) == {label(m, side, i, s, mask[i])
                                   for i in range(m) for s in range(m+1)}
            cases += 1
            if not any(switches):
                raw.append(actual)
                vec = [displayed(m, w) for w in actual]
                directions.append([diff(a, vec[0]) for a in vec[1:]])
    # Keep all singles and the origin at the conflict, even after projection
    # identifies all of them. Verify the original chain IDs that survive.
    group = set(range(m))
    hits = [[w for w in row if len(w & group) <= 1 and len(w - group) <= 1]
            for row in slots]
    assert all(len(row) == 1 for row in hits)
    active = [row[0] for row in hits]
    assert set(active) == ({word(), *(word((i,)) for i in range(2*m))} |
                           {word((i, m+j)) for i, j in product(range(m), repeat=2)})
    ids = [i for i, w in enumerate(active) if len(w) == 2]
    assert ids == [*range(m*m-m), *range(n, n+m)]
    vec = [displayed(m, w) for w in active]
    conflict = [diff(a, vec[0]) for a in vec[1:]]
    f, g = directions
    assert rank(f) == rank(g) == r
    assert rank(conflict) == (m+1)**2-1
    assert rank(f+g) == dim-1
    assert rank(f+conflict) == rank(g+conflict) == dim-comb(m, 2)
    assert rank([diff(a, b) for a, b in zip(f, g, strict=True)]) == m*m
    assert sum(x != y for x, y in zip(*raw, strict=True)) == m*m
    return cases


if __name__ == "__main__":
    print("m=3..8, exact ranks for the two orientations and conflict")
    print("prefix centers by size", [check_case(m) for m in range(3, 9)])
