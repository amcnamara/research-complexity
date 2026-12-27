"""Controls for the exact-size transfer. Vertices are distinct labels in one graph."""
from itertools import combinations
from math import isqrt
from local import graph, balls, restrict


def numbers(d, q):
    b = sum(d**j for j in range(q+2))
    return b, b+d+2


def feasible(g, k, yes):
    b = sum(yes(g, x) for x in g)
    return min(b, len(g)-b) >= k


def copy_to(dst, part):
    names = {x: i for i, x in enumerate(part, len(dst))}
    for x in part:
        dst[names[x]] = {names[y] for y in part[x]}
    return names


def pad(g, n, d):
    room = n - len(g)
    assert room >= 0
    if room % 2:
        assert room >= 3 and d >= 2
        copy_to(g, graph(3, [(0, 1), (1, 2)]))
    while len(g) < n:
        copy_to(g, graph(2, [(0, 1)]))
    return g


def transfer(g, d, q, k, n2, k2, yes):
    b, cap = numbers(d, q)
    assert d >= 1 and min(k, k2) > 0
    assert len(g) >= 2*b*k+5 and n2 >= 2*b*k2+5
    assert min(k, cap) == min(k2, cap)
    assert d > 1 or k > 2 or (len(g) - n2) % 2 == 0
    assert feasible(g, k, yes)
    assert max(map(len, g.values())) <= d
    active = {x for x in g if g[x]}
    isolated = len(g) - len(active)
    h = {}
    if len(active) < cap:
        copy_to(h, restrict(g, active))
        copy_to(h, graph(n2 - len(h), []))
        branch = "small"
    else:
        roots = {}
        for x in sorted(active):
            roots.setdefault(yes(g, x), x)
        if d == 1:
            assert len(roots) == 1
            i = isolated if isolated < 3 else max(k2, 3)
            if isolated >= 3:
                i += (n2-i) % 2
            copy_to(h, graph(i, []))
            branch = "matching"
        else:
            i = min(3, isolated)
            if len(roots) == 1 and isolated >= 3:
                i = max(3, k2)
            copy_to(h, graph(i, []))
            for v in roots.values():
                pattern = restrict(g, balls(g, {v}, q+1))
                assert len(pattern) <= b and all(pattern.values())
                for _ in range(k2):
                    copy_to(h, pattern)
            branch = "two patterns" if len(roots) == 2 else "one pattern"
        pad(h, n2, d)
        assert sum(bool(v) for v in h.values()) >= cap
        assert min(3, sum(not v for v in h.values())) == min(3, isolated)
    assert len(h) == n2 and set(h) == set(range(n2))
    assert all(len(h[x]) <= d and x not in h[x] and all(x in h[y] for y in h[x]) for x in h)
    assert feasible(h, k2, yes)
    return branch, h


def isolated(g, x):
    return not g[x]


def private_pair(g, x):
    return sum(g[y] == {x} for y in g[x]) >= 2


def cycle(r):
    p = 2*r + 1
    return graph(p, [(x, (x+1) % p) for x in range(p)])


def sqrt_count(n):
    return isqrt(n-1) + 1


def examples():
    # A different first point can re-use the same two variable names.
    for r in (2, 3, 4, 5):
        p = 2*r + 1
        for last, f in [(2**p-1, int.bit_length), (p*p, sqrt_count)]:
            for n in (last, last + 1):
                g = cycle(r)
                copy_to(g, graph(n-p, []))
                active = {x for x in g if g[x]}
                accepts = lambda a, x: bool(a[x]) and active <= balls(a, {x}, r)
                assert feasible(g, f(n), accepts) == (n == last)

    # Every vertex accepted by private_pair consumes itself and two exclusive leaves.
    tested = 0
    for n in range(1, 7):
        pairs = list(combinations(range(n), 2))
        for m in range(1 << len(pairs)):
            g = graph(n, (p for j, p in enumerate(pairs) if m >> j & 1))
            assert 3*sum(private_pair(g, v) for v in g) <= n
            tested += 1
    print("checked", tested, "graphs for the one-third bound and eight last-size pairs")

    # A small positive core is pinned by the universal radius test.
    b, _ = numbers(2, 3)
    g = cycle(2)
    copy_to(g, graph(2*b*4, []))
    def close(a, x):
        return bool(a[x]) and {y for y in a if a[y]} <= balls(a, {x}, 2)
    kind, _ = transfer(g, 2, 3, 4, len(g) + 9, 4, close)
    assert kind == "small"

    # The number of isolates is allowed to change only beyond saturation.
    for k in (1, 2):
        g = pad(graph(k, []), 200+k, 1)
        def rare(a, x):
            return not a[x] and sum(not nbr for nbr in a.values()) == k
        kind, _ = transfer(g, 1, 3, k, 100+k, k, rare)
        assert kind == "matching"
        assert all(not feasible(pad(graph(i, []), 101+k, 1), k, rare)
                   for i in range((101+k) % 2, 102+k, 2))

    # Raise the requested count at the target, and then transfer back down.
    for d, q, test, patterns in [(1, 2, isolated, "matching"),
                                  (2, 2, isolated, "one pattern"),
                                  (2, 3, private_pair, "two patterns")]:
        b, k = numbers(d, q)
        for off in (0, 1, 2):
            n = 2*b*k + 5 + off
            if test == isolated:
                g = graph(k + (n-k) % 2, [])
            else:
                g = graph(off, [])
                for _ in range(k):
                    copy_to(g, graph(3, [(0, 1), (1, 2)]))
            pad(g, n, d)
            n2 = 2*b*(k+3)+5
            branch, h = transfer(g, d, q, k, n2, k+3, test)
            assert branch == patterns
            transfer(h, d, q, k+3, n, k, test)
    print("covered a small positive core, rare isolates, and nine two-way size changes")


def cutoff():
    for d in range(9):
        for q in range(9):
            b, k = numbers(d, q)
            h = 8*(b+1)
            stop = 2*h*b+2*d+6
            assert stop <= h*h//4 and max(sqrt_count(stop), stop.bit_length()) <= h
            t = (8*b + 5)**2
            assert t >= 2*b*k+6
            for n in (t, t+1, 2*t, t*t):
                assert 2*b*max(sqrt_count(n), n.bit_length()) + 5 <= n
    print("81 degree and rank settings for the two integer cutoffs")


if __name__ == "__main__":
    examples()
    cutoff()
