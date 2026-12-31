"""Exact local fan and fixed witness checks. No input instances or solvers."""
from functools import cmp_to_key
from itertools import combinations, combinations_with_replacement, product
from math import gcd


def add(x, y):
    return tuple(a + b for a, b in zip(x, y, strict=True))


def scale(k, x):
    return tuple(k * a for a in x)


def dot(x, y):
    return sum(a*b for a, b in zip(x, y, strict=True))


def ray(u, v):
    d = gcd(u, v)
    return u // d, v // d


def order(a, b):
    # From the positive horizontal axis, counterclockwise.
    lo = lambda v: int(v[1] < 0 or (v[1] == 0 and v[0] < 0))
    return lo(a) - lo(b) or a[1]*b[0] - b[1]*a[0]


def loop(gens):
    zero = (0, 0)
    A, B, C = zero, (1, 0), (0, 1)
    walls = {(0, -1): (A, B), (1, 1): (B, C), (-1, 0): (C, A)}
    rays = set(walls)
    for u, v in gens:
        rays.update([ray(v, -u), ray(-v, u)])
    cycle = sorted(rays, key=cmp_to_key(order))

    def endpoint(w):
        x, y = w
        # Strict sectors of the reference triangle.
        aa, bb, cc = (x < 0 and y < 0), (x > 0 and x > y), (y > 0 and y > x)
        assert aa + bb + cc == 1
        p = A if aa else B if bb else C
        q = zero
        for g in gens:
            assert dot(g, w)
            if dot(g, w) > 0:
                q = add(q, g)
        return p, add(p, scale(2, q))

    odd, inside = zero, {v: zero for v in (A, B, C)}
    lengths = {}
    for i, t in enumerate(cycle):
        x, u = endpoint(add(cycle[i-1], t))
        y, v = endpoint(add(t, cycle[(i+1) % len(cycle)]))
        jump = add(v, scale(-1, u))
        assert dot(jump, t) == 0 and dot(jump, (-t[1], t[0])) > 0
        if t in walls:
            assert walls[t] == (x, y)
            length = 1 + 2*sum(gcd(*g) for g in gens if dot(t, g) == 0)
            assert jump == scale(length, add(y, scale(-1, x)))
            lengths[x] = length
            odd = add(odd, jump)
        else:
            assert x == y and all(c % 2 == 0 for c in jump)
            inside[x] = add(inside[x], jump)
    total = odd
    for s in inside.values():
        total = add(total, s)
    assert total == zero
    assert (odd == zero) == (len(set(lengths.values())) == 1)
    return tuple(lengths[v] for v in (A, B, C)), odd, tuple(inside[v] for v in (A, B, C))


def check_loops():
    z = (0, 0)
    generators = [g for g in product(range(-2, 3), repeat=2) if g != z]
    tests = 0
    for k in range(4):
        for gs in combinations_with_replacement(generators, k):
            loop(gs)
            tests += 1
    assert loop([(1, 0)]) == ((3, 1, 1), (2, 0), (z, z, (-2, 0)))
    assert loop([(1, 1)]) == ((1, 1, 1), z, (z, (2, 2), (-2, -2)))
    for gs, length in [([(1, 0), (0, 1), (-1, 1)], 3),
                       ([(1, -2), (-2, 1)], 1)]:
        lengths, odd, inside = loop(gs)
        assert lengths == (length,)*3 and odd == z and all(v != z for v in inside)
    return tests


def configurations(n):
    pairs = tuple(combinations(range(n), 2))
    return [(x, tuple(x[i]*x[j] for i, j in pairs)) for x in product(range(2), repeat=n)]


def box_witnesses(n):
    # Check two all-pair sign choices and every perturbation off a tree.
    words = configurations(n)
    pairs = set(combinations(range(n), 2))
    count = 0
    for (x, px), (y, py) in combinations(words, 2):
        diff = [i for i in range(n) if x[i] != y[i]]
        i0 = diff[0]
        fixed = [i for i in range(n) if x[i] == y[i]]
        d = tuple(b-a for a, b in zip(x, y))
        # Same direction uses a star. Mixed directions use a double star.
        mixed = any(d[i] != d[i0] for i in diff)
        j0 = next((i for i in diff if d[i] != d[i0]), i0)
        tree = {tuple(sorted((i, i0 if d[i] != d[i0] else j0))) for i in diff[1:]}
        assert len(tree) == len(diff)-1
        assert all(d[i]*d[j] == (-1 if mixed else 1) for i, j in tree)
        gaps = [(sum(z[i] != x[i] for i in fixed)
                 + sum((z[i] != x[i]) != (z[j] != x[j]) for i, j in tree))
                for z, _ in words]
        assert all((g == 0) == (z == x or z == y) for g, (z, _) in zip(gaps, words))
        free = sorted(pairs - tree)
        for sig in product((-1, 1), repeat=len(free)):
            by_pair = dict(zip(free, sig, strict=True))
            co = tuple(by_pair.get(e, 0) for e in sorted(pairs))
            t = d[i0] * (dot(co, px) - dot(co, py))
            assert t * d[i0] == dot(co, px) - dot(co, py)
            for g, (z, pz) in zip(gaps, words):
                gap = (2*len(free)+1)*g + dot(co, px)-dot(co, pz) + t*(x[i0]-z[i0])
                assert (gap == 0 if g == 0 else gap > 0)
            count += 1
    return count


def charges(n):
    # Verify projective separation of all side and mixed lines by their support.
    points = [x+p for x, p in configurations(n)]
    lines = {}

    def charge(u, support):
        k = gcd(*u)
        if next(a for a in u if a) < 0:
            k = -k
        line = tuple(a//k for a in u)
        assert lines.setdefault(line, support) == support

    sums = {add(a, b) for a, b in combinations(points, 2)}
    assert len(sums) == len(points)*(len(points)-1)//2
    for a, b in combinations(points, 2):
        charge(add(a, scale(-1, b)), (a, b))
    for a, b, c in combinations(points, 3):
        for v, w, t in [(a, b, c), (a, c, b), (b, c, a)]:
            charge(add(add(v, w), scale(-2, t)), (a, b, c))
    return len(lines)


def controls():
    # Ties with strict child choices on the last comparison of the varying-direction control.
    for m in range(1, 9):
        slopes = set()
        for u in product((-1, 1), repeat=m):
            v = (sum(t > 0 for t in u),) + u
            d = (1,) + tuple(-int(t > 0) for t in u)
            assert dot(v, d) == 0
            slopes.add(tuple(t % 2 for t in d))
        assert len(slopes) == 2**m
    # Three perfect matchings of K4 in edge order 12,13,14,23,24,34.
    tri = ((1, 0, 0, 0, 0, 1), (0, 1, 0, 0, 1, 0), (0, 0, 1, 1, 0, 0))
    for x, y, z in ((tri[i], tri[(i+1) % 3], tri[(i+2) % 3]) for i in range(3)):
        w, v = add(x, y), add(x, z)
        assert dot(w, x) == dot(w, y) > dot(w, z)
        assert dot(v, x) == dot(v, z) > dot(v, y)
    for u in range(-20, 21):
        assert max(0, u, 2*u) == 2*max(0, u)


if __name__ == "__main__":
    print("triangle fans", check_loops())
    print("box witnesses n=2..4", [box_witnesses(n) for n in range(2, 5)])
    print("side and mixed lines n=2..5", [charges(n) for n in range(2, 6)])
    controls()
    print("three controls passed")
