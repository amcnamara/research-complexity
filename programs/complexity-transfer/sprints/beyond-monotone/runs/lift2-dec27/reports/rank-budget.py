"""Finite tests for grouping ports and replacing negative hyperplane tests."""
from itertools import product


def check_blocks():
    # Triangle, charge 100, edges 01,12,20. Contract 0 and 1.
    rows = lambda x, y: 1 << (2 * x + y)
    pos = neg = 0
    for a, b, c in product(range(16), repeat=3):
        left = sum(rows(j, k) for j, k in product(range(2), repeat=2)
                   if any(a & rows(i, k) and b & rows(i, j) for i in range(2)))
        raw = any(a & rows(i, k) and b & rows(i, j) and c & rows(j, k)
                  for i, j, k in product(range(2), repeat=3))
        assert bool(left & c) == raw
        pos += raw
        for u, v, w in product(range(4), repeat=3):
            def covered(s, x, y, t):
                return all(not (s & rows(i, j)) or ((x >> i ^ y >> j) & 1) == t
                           for i, j in product(range(2), repeat=2))
            if covered(a, u, w, 1) and covered(b, u, v, 0) and covered(c, v, w, 0):
                assert covered(left, v, w, 1) and not raw
                neg += 1
    return pos, neg


def check_restriction(d):
    points = range(1 << d)
    full = (1 << len(points)) - 1
    planes = [sum(1 << x for x in points if (m & x).bit_count() % 2 == t)
              for m in points if m for t in range(2)]
    hull, rank = [], []
    for z in range(full + 1):
        a = full
        for h in planes:
            if not z & ~h:
                a &= h
        hull.append(a)
        rank.append(max(0, a.bit_count().bit_length() - 1))
    tests = jumps = 0
    for x, y in product(range(full + 1), repeat=2):
        yes = bool(hull[x] & hull[y])
        score = rank[x] + rank[y]
        assert not x & y or yes
        if not x or not y:
            assert not yes
            continue
        # Orientation both ways by symmetry. Each window containing this score.
        for h in planes:
            child = x & h
            child_score = rank[child] + rank[y]
            q = bool(x & ~h)
            if q and child:
                assert child_score < score
                jumps += child_score < score - 1
            assert not (hull[child] & hull[y]) or yes
            for lo in range(score + 1):
                # At the last layer the substitute is only the nonempty rank test.
                bottom = bool(child) and child_score >= lo
                deeper = bottom and bool(hull[child] & hull[y])
                if yes and not q:
                    assert deeper and bottom
                if not yes and q:
                    assert not deeper and (lo < score or not bottom)
                tests += 1
    return tests, jumps


def check_selection():
    cases = 0
    for v in range(5, 4097):
        slots = (v - 1).bit_length() - 1
        count = (2 * v + 2 * (v // 5) + 5) // 5
        assert count <= 1 << slots
        for j in {0, count - 1, count // 2}:
            path = 0
            for k in reversed(range(slots)):
                midpoint = path + (1 << k)
                if midpoint <= j:
                    path = midpoint
            assert path == j
            cases += 1
    return cases


if __name__ == "__main__":
    print("Triangle positives and negative pairs", check_blocks())
    print("Literal tests and strict multi-step drops", check_restriction(3))
    print("Selector tests", check_selection())
