"""Exact six-spin tests for the two-star barrier. No minimization oracle."""

from collections import Counter
from itertools import combinations, product
from random import Random


V = range(6)
SIGNS = (-1, 1)
E = tuple(combinations(V, 2))
T = tuple(combinations(range(3), 2))
W = tuple(product(SIGNS, repeat=6))
FRUSTRATED = [s for s in product(SIGNS, repeat=3) if s[0]*s[1]*s[2] == -1]


def edge(i, j):
    return (i, j) if i < j else (j, i)


def score(j, w):
    return sum(j[i, k]*w[i]*w[k] for i, k in E)


def clip(a, x):
    return max(-a, min(x, a))


def masks(j, k):
    rho = [sum(abs(j[e]) for e in E if i in e) for i in V]
    ordered = sorted(rho, reverse=True)
    gap = ordered[k-1] - ordered[k]
    b = [min(gap, max(0, x - ordered[k])) for x in rho]
    assert sum(b) == k * gap and set(b) <= {0, gap}
    v = [[max(0, min(b[i], sum(b[:i+1]) - r*gap,
                     (r+1)*gap - sum(b[:i]))) for i in V] for r in range(k)]
    assert all(sum(row) == gap for row in v)
    assert all(sum(row[i] for row in v) == b[i] for i in V)
    return gap, v


def triangle(j):
    q, v = masks(j, 3)
    total = sum(map(abs, j.values()))
    gathered = [sum(clip(8*min(v[a][i], v[b][k]), j[i, k]) for i, k in E)
                for a, b in T]
    rest = total - sum(map(abs, gathered))
    out = j.copy()
    paid = 0
    for signs in FRUSTRATED:
        least = min(a*x for a, x in zip(signs, gathered))
        r = max(0, min(8*q - total, least - rest))
        if r:
            assert not paid and rest >= 0
            paid = r
        z = [[min(r, 8*x) for x in row] for row in v]
        for e in E:
            i, k = e
            out[e] -= sum(s * min(z[a][i], z[b][k])
                          for s, (a, b) in zip(signs, T))
    return out, paid


def field_test(j, h, guard):
    # The fixed six-spin version of (10)-(11), with no probe and unit scale.
    total = sum(map(abs, j.values()))
    rho = [sum(abs(j[e]) for e in E if i in e) for i in V]
    b = [sum(j[e] for e in E if i in e) for i in V]
    d = guard + 2*min(max(rho[k]-t*h[k], total-rho[k],
                          sum(abs(h[i]+t*b[i]) for i in V if i != k))
                      for k in V for t in SIGNS)
    out = {e: clip(d, x) for e, x in j.items()}
    diff = {e: abs(j[e] - out[e]) for e in E}
    offset = sum(diff.values())
    field = []
    for i in V:
        u = sum(diff[e] for e in E if i in e)
        assert u <= abs(h[i])
        a = h[i] + u - 2*min(u, max(0, h[i]))
        z = clip(rho[i] - u + d, a)
        offset += abs(a - z)
        field.append(z)
    return out, field, offset


def check(j, counts, cone=False):
    reduced, r = triangle(j)
    total = sum(map(abs, reduced.values()))
    g, v = masks(reduced, 2)
    bound = 20*g
    a = [20*x for x in v[0]]
    h = [sum(clip(a[i], reduced[edge(i, k)]) for i in V if i != k) for k in V]
    base = {(i, k): z - clip(a[i], z) - clip(a[k], z)
            for (i, k), z in reduced.items()}
    out, f, increment = field_test(base, h, max(0, 2*total-bound))
    returned = {(i, k): out[i, k] + clip(a[i], f[k]) + clip(a[k], f[i])
                for i, k in E}
    if bound <= total:
        assert returned == reduced and not increment
    if cone:
        assert bound >= 2*total
        assert not any(returned.values()) and not any(f)
        counts["cone cases"] += 1
    if r:
        counts["triangle cuts"] += 1
    if 0 < bound < total:
        counts["partial masks"] += 1
    # Compare the complete finite score tables, with both corrections.
    before = [score(j, s) for s in W]
    middle = [score(reduced, s) + r for s in W]
    after = [score(returned, s) + r + increment for s in W]
    assert all(x <= y <= z for x, y, z in zip(before, middle, after))
    assert max(before) == max(middle) == max(after)
    counts["score tables"] += 1


def main():
    counts = Counter()
    for (i, k), t, tails, slack in product(E, SIGNS, product(
            (-3, 0, 2), repeat=4), (0, 1, 19)):
        j = dict.fromkeys(E, 0)
        j[i, k] = t*(sum(map(abs, tails)) + slack)
        for l, x in zip((l for l in V if l not in (i, k)), tails):
            j[edge(i, l)] = x
            j[edge(k, l)] = -t*x
        check(j, counts, cone=True)
    rng = Random(8619)
    for _ in range(800):
        j = {e: rng.randrange(-5, 6) for e in E}
        if rng.randrange(2):
            j[0, 1], j[0, 2], j[1, 2] = (110, 117, -109)
        check(j, counts)
    assert counts["triangle cuts"] and counts["partial masks"]
    print(dict(sorted(counts.items())))


if __name__ == "__main__":
    main()
