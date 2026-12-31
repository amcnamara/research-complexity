"""Finite witnesses for the geometric control. No target support evaluation."""
from itertools import product, combinations
from math import gcd


def chart(sample, bound):
    # Check the strict-truncation identity on integer coordinates.
    t = max(map(abs, sample))
    assert 0 < t <= bound
    bits = bound.bit_length()
    k = 2*bound*bound + 1

    def positive(z):
        h = 4*bound*z - t
        assert h < 0 or h > t
        return min(t, max(0, h))

    def choose(v, bit):
        assert abs(v) < k*t and bit in (0, t)
        return min(k*bit, max(-k*bit, v))

    def division(u, v):
        enabled = positive(v)
        flags = []
        for i in reversed(range(bits)):
            step = (2**i)*v
            flag = min(enabled, t - positive(step-u))
            flags.append(flag)
            u -= choose(step, flag)
        return u, flags

    d = t
    for z in sample:
        x, y = d, abs(z)
        for _ in range(2*bits+2):
            enabled = positive(y)
            r, _ = division(x, y)
            x, y = choose(y, enabled) + choose(x, t-enabled), choose(r, enabled)
        assert y == 0 and x == gcd(d, z)
        d = x
    result = []
    for z in sample:
        r, flags = division(abs(z), d)
        assert not r
        u = 0
        for bit in flags:
            u = u + u + bit
        result.append((u - 2*choose(u, positive(-z)))//t)
    assert tuple(v*d for v in result) == sample
    return tuple(result)


def two_by_two():
    # Rank-one centers and arbitrary first-order motions of the two factors.
    tests = 0
    for a, b, c, d in product(range(-3, 4), repeat=4):
        p = (a*c, a*d, b*c, b*d)
        if not any(p):
            continue
        x, y, z, t = chart(p, 9)
        normal = t, -z, -y, x
        assert any(normal)
        for v in [p, (c,d,0,0), (0,0,c,d), (a,0,b,0), (0,a,0,b)]:
            assert sum(h*i for h, i in zip(normal, v, strict=True)) == 0
        tests += 1
    return tests


def dot(x, y):
    return sum(u*v for u, v in zip(x, y, strict=True))


def cross(u, v):
    return tuple(u[i]*v[j]-u[j]*v[i] for i, j in ((1,2), (2,0), (0,1)))


def dependence(rows):
    # Fixed t = 2 only. Select a perpendicular to a family of triples.
    for u, v in combinations(rows, 2):
        ans = cross(u, v)
        if any(ans):
            assert all(dot(ans, w) == 0 for w in rows)
            return ans
    for u in rows:
        for axis in ((1,0,0), (0,1,0)):
            ans = cross(u, axis)
            if any(ans):
                assert all(dot(ans, w) == 0 for w in rows)
                return ans
    return (1,0,0)


def relation(weights, cols):
    return tuple(dot(weights, row) for row in zip(*cols, strict=True))


def blocks():
    # 18 columns. Two groups of three per block. Include rank-deficient
    # arrays and arrays where only one deletion preserves the span.
    alphabet = ((0,0), (1,0), (0,1), (1,-1))
    cases = 0
    least = 3
    for nodes in product(alphabet, repeat=6):
        cols = []
        for j in range(0, 6, 2):
            u, v = nodes[j:j+2]
            cols.extend((u, v, (u[0]+v[0], u[1]+v[1]), v, u, (u[0]-v[0], u[1]-v[1])))
        passed = 0
        for j in (0,6,12):
            outside = cols[:j] + cols[j+6:]
            left, right = cols[j:j+3], cols[j+3:j+6]
            l = dependence([tuple(dot(z, w) for w in left) for z in outside])
            r = dependence([tuple(dot(z, w) for w in right) for z in outside])
            assert any(l) and any(r)
            if any(relation(l, left)) or any(relation(r, right)):
                continue
            passed += 1
            # Every perturbation basis vector on either group vanishes.
            for group, weights in [(left,l), (right,r)]:
                assert all(dot(weights, row) == 0 for row in zip(*group))
        least = min(least, passed)
        assert passed
        cases += 1
    return cases, least


if __name__ == '__main__':
    samples = [q for q in product(range(-6, 7), repeat=3) if any(q)]
    for q in samples:
        chart(q, 6)
    print("integer charts", len(samples))
    print("cofactor tests", two_by_two())
    print("block tests / minimum passing", blocks())
