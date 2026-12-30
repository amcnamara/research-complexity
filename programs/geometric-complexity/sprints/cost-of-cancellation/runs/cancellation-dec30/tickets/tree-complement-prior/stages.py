"""Exact test of the two-clique trade on edge levels of the star face."""
from itertools import combinations
from math import comb


def pairs(s):
    return set(combinations(sorted(s), 2))


def sides(stage):
    four = set(range(4))
    retired = set(range(4, 4 * stage))
    next_four = set(range(4 * stage, 4 * stage + 4))
    return four, retired, next_four


def row(edges, retired, left, right):
    assert not (retired & (left | right) or left & right)
    return {e for e in edges if set(e) & retired} | pairs(left) | pairs(right)


def trade(n, target):
    edges = pairs(range(n))
    marked = ((0, 2), (1, 3), (0, 3), (1, 2))
    m = len(edges)
    order = []
    prefixes = []
    for j in range(1, target + 1):
        four, retired, extra = sides(j)
        if j < target:
            first = set(sorted(extra)[:2])
            left = {0, 1} | first
            right = {2, 3} | (extra - first)
        else:
            left, right = four, extra
        s = row(edges, retired, left, right)
        assert set(order) < s and len(s) == m - comb(n - len(retired), 2) + 12
        if j == target:
            assert set(marked) <= s - set(order)
            order.extend(marked)
        else:
            assert all((u in left) != (v in left) for u, v in marked)
        order.extend(sorted(s - set(order)))
        prefixes.append(s)
    order.extend(sorted(edges - set(order)))
    level = {e: m - i for i, e in enumerate(order)}

    def slack(s):
        k = len(s)
        return k * (2 * m + 1 - k) // 2 - sum(level[e] for e in s)

    assert all(slack(s) == 0 for s in prefixes)
    fixed = set(sorted(extra)[:2])
    active = four | extra
    tests = []
    for a, b in ((0, 2), (1, 2), (0, 3), (1, 3)):
        side = {a, b} | fixed
        tests.append(row(edges, retired, side, active - side))

    def contrast(f):
        u, v, w, x = map(f, tests)
        return u - v - w + x

    assert contrast(slack) == -8
    assert len({len(s) for s in tests + [prefixes[-1]]}) == 1
    coefficients = {e: contrast(lambda s: int(e in s)) for e in edges}
    assert {e: c for e, c in coefficients.items() if c} == dict(zip(marked, (2, 2, -2, -2)))
    # Separate each marked unordered pair by its values across all
    # active partitions. Only the same pair has that exact pattern.
    patterns = {}
    for pair in pairs(active):
        signature = tuple((pair[0] in t) == (pair[1] in t)
                          for t in combinations(sorted(active), 4) if 0 in t)
        assert len(signature) == 35 and len(set(signature)) == 2
        assert signature not in patterns
        patterns[signature] = pair
    return len(prefixes)


if __name__ == "__main__":
    for n in (16, 17, 24, 32, 48):
        length = (n - 4) // 4
        assert length * comb(n, 2) < comb(n, 3)
        count = sum(trade(n, i) for i in range(1, length + 1))
        print(f"{n} labels, {length} trades, {count} prefixes, lower bound {length*comb(n, 2)}")
