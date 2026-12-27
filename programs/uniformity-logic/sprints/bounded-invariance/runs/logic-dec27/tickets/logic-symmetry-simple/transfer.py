"""Composition test for the sentence asking for a common last / first element."""
from itertools import permutations
from math import factorial

from layout import generate, link, parse


def enabled_defect(g, p):
    """The caller checks the global guard. Inspect only the designated first point."""
    if not g[p]:
        return False
    shape = parse(g, p, 2)
    if shape is None:
        return True
    A, B, C = shape.sorts
    for Y in (B, C):
        if any(not g[x] & Y for x in A) or any(not g[y] & A for y in Y):
            return True
        if p in Y and any(y != p and g[p] & A == g[y] & A for y in Y):
            return True
        if p in A:
            for x in A - {p}:
                s, t = g[x] & Y, g[p] & Y
                if not (s < t or t < s):
                    return True
    if p not in A:
        return False

    later = {x for x in A if g[p] & B < g[x] & B}
    earlier = {x for x in A if g[x] & C < g[p] & C}
    common = {y for y in B if all(y in g[x] for x in later)}
    union = {y for y in C if any(y in g[x] for x in earlier)}
    next1 = {x for x in later if g[x] & B <= common}
    prev2 = {x for x in earlier if union <= g[x] & C}
    inner, outer = [g[path[0]] & A for path in shape.arms[3:-2]]
    # exists v (J1(u,v) or J2(v,u)), then exists u not inner(u).
    return ((p in inner) != bool(next1 | prev2)
            or (p in outer) != bool(A - inner) or p not in outer)


def starts(g):
    if sum(not row for row in g) != 1:
        return set()
    return {p for p in range(len(g)) if enabled_defect(g, p)}


def direct(m):
    """Independent encodings from a first list, canonical order two, and two lists of columns."""
    words = list(permutations(range(m)))
    result = set()
    for first in words:
        for second in words:
            if first[-1] != second[0]:
                continue
            for left in words:
                for right in words:
                    mask = 0
                    for x in range(m):
                        for y in range(m):
                            if first.index(x) >= left.index(y):
                                mask |= 1 << (y*m+x)
                            if second.index(x) >= right.index(y):
                                mask |= 1 << ((y+m)*m+x)
                        if x != first[-1]:
                            mask |= 1 << (2*m*m+x)
                        mask |= 1 << (2*m*m+m+x)
                    assert mask not in result
                    result.add(mask)
    assert len(result) == factorial(m)**3 * factorial(m-1)
    return result


def fixed_labels(m):
    good = direct(m)
    # Same physical labels for each assignment of the optional blocks.
    cases = 1 << (2*m*m + 2*m)
    for mask in range(cases):
        g, s = generate(m, 2, mask)
        hits = starts(g)
        assert s.isolate not in hits
        assert (not hits) == (mask in good), (m, mask, hits)
        assert len(g) == 3*m + 44
    print("rows", m, "free blocks", cases, "everywhere valid", len(good), flush=True)


def duplicates():
    # Exercise all row and column duplicates on an actual valid layout.
    g, s = generate(2, 2, min(direct(2)))
    assert not starts(g)
    for side in s.sorts:
        for x in side:
            h = list(map(set, g)) + [set()]
            for y in g[x]:
                link(h, y, len(g))
            assert parse(h, x, 2) is not None
            hits = starts(h)
            assert {x, len(g)} <= hits
            print("twin at", x, "detected by", len(hits), "starts")


if __name__ == "__main__":
    duplicates()
    fixed_labels(1)
    fixed_labels(2)
    print("direct encodings at three rows", len(direct(3)))
