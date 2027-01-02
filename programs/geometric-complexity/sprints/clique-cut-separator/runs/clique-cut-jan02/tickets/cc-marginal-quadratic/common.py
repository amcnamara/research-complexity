"""Eliminate the forced readings on small arrays, then compare with every pair of masks."""
from itertools import combinations
from math import comb


def pair_list(s):
    return list(combinations(range(s), 2))


def measures(r, s, mass):
    edges = pair_list(s)
    masks = list(map(frozenset, combinations(range(s), r)))
    ans = set()
    for a in masks:
        if len(a) == s:
            ans.add(tuple([mass]*len(edges)))
        for b in masks:
            if len(a | b) != s:
                continue
            for t in range(1, mass):
                ans.add(tuple(t*int(i in a and j in a)+(mass-t)*int(i in b and j in b)
                              for i, j in edges))
    return ans


def check(r, s, M, grid, groups=True, triangles=True):
    # All listed labels active. Others have zero rows.
    edges = pair_list(s)
    if sum(grid) != comb(r, 2)*M or min(grid) < 0 or max(grid) > M:
        return False
    y = [[0]*s for _ in range(s)]
    for (i, j), x in zip(edges, grid):
        y[i][j] = y[j][i] = x
    # Singleton and common readings scaled by r-1 to avoid any rounding.
    u = r-1
    h = [sum(row) for row in y]
    if not all(0 < z <= M*u for z in h):
        return False
    pos = {x*(M-x) for x in grid if 0 < x < M}
    if len(pos) > 1:
        return False
    t = next(iter(pos), 0)
    c = [t*u-max(y[i])*(M*u-h[i]) for i in range(s)]
    if min(c) < 0 or max(c) > t*u or sum(c) != u*t*(2*r-s):
        return False
    for i, j in edges:
        x = y[i][j]
        if not h[i]+h[j]-M*u <= x*u <= min(h[i], h[j]):
            return False
        if x:
            if any(t*u-c[k] != x*(M*u-h[k]) for k in (i, j)):
                return False
        elif c[i] or c[j]:
            return False
        if x < M and c[i]+c[j] > t*u:
            return False
        if triangles and any(u*(y[i][k]+y[j][k]-x) > h[k] for k in range(s)):
            return False
    if groups:
        for base in range(0, s, 12):
            G = range(base, min(base+12, s))
            count = sum(y[i][j] == M for i, j in combinations(G, 2))
            if sum(c[i] for i in G) > t*u*(1+count):
                return False
    return True


def arrays(s, M):
    # All nonnegative entries of total mass 3M for r=3.
    edges = pair_list(s)
    h = [0]*s
    values = []

    def visit(i, left):
        if i == len(edges):
            if not left and min(h) > 0:
                yield tuple(values)
            return
        a, b = edges[i]
        lo = max(0, left-M*(len(edges)-i-1))
        for v in range(lo, min(M, left, 2*M-h[a], 2*M-h[b])+1):
            h[a] += v
            h[b] += v
            values.append(v)
            yield from visit(i+1, left-v)
            values.pop()
            h[a] -= v
            h[b] -= v
    yield from visit(0, 3*M)


def run():
    num = accepted = 0
    for M in (2, 3):
        for s in range(3, 7):
            target = measures(3, s, M)
            for y in arrays(s, M):
                ok = check(3, s, M, y)
                assert ok == (y in target)
                num += 1
                accepted += int(ok)
    four = (1,)*6
    assert check(3, 4, 2, four, groups=False)
    assert not check(3, 4, 2, four)
    cycle = tuple(int(j-i in (1, 5)) for i, j in pair_list(6))
    assert check(3, 6, 2, cycle, triangles=False)
    assert not check(3, 6, 2, cycle)
    assert 2-3+sum(x for (i, j), x in zip(pair_list(6), cycle)
                   if i % 2 == j % 2 == 0) == -1
    wide = 0
    for r in (3, 4, 5, 8, 17, 24):
        for common in range(r):
            s = 2*r-common
            for a, b in ((1, 1), (1, 2**256-1), (13, 57)):
                y = tuple(a*int(j < r)+b*int(i >= r-common) for i, j in pair_list(s))
                assert check(r, s, a+b, y)
                wide += 1
    print("bounded active arrays, accepted, larger tests", num, accepted, wide)
    print("dropped group test and dropped triangle test both change answers")


if __name__ == "__main__":
    run()
