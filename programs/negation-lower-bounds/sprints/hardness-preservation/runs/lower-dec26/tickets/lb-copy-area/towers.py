"""Exact checks of (11)-(13). All comparisons use integers, with phi^2=1+phi."""
from collections import Counter, defaultdict
from functools import cache
from math import isqrt
from random import Random


def mul(x, y):
    a, b = x
    c, d = y
    return a*c+b*d, a*d+b*c+b*d


def sign(a, b):
    # Sign of 2*(a+b*phi) = 2a+b + sqrt(5)*b.
    t = 2*a+b
    if b == 0 or t*t > 5*b*b:
        return (t > 0)-(t < 0)
    return (b > 0)-(b < 0)


@cache
def power(i):
    if i == 0:
        return 1, 0
    return mul(power(i-1), (1, 1))  # lambda = 1+phi


def rotate(a, b):
    # 20*(a*cos(theta)+b*sin(theta)), tan(theta)=phi-1.
    # 5*cos^2=2+phi, 5*sin^2=3-phi, 5*cos*sin=2*phi-1.
    orientation = sign(a-b, b)
    x = 80*(2*a*a-2*a*b+3*b*b)
    y = 80*(a*a+4*a*b-b*b)
    # Find floor of twice the magnitude from its square.
    t = 4*x+2*y+isqrt(20*y*y) if y >= 0 else 4*x+2*y-isqrt(20*y*y)-1
    d = isqrt(t)
    assert sign(4*x-d*d, 4*y) >= 0 and sign(4*x-(d+1)**2, 4*y) < 0
    return orientation*((d+1)//2)


@cache
def digits(k, sigma, delta):
    beta2 = (2, 1) if sigma == 1 else (3, -1)

    def fits(p):
        a, b = mul(beta2, mul(p, p))
        return sign(5*(20*delta)**2 - a, -b) >= 0

    cur = (0, 0)
    assert not fits(power(k))
    out = []
    for j in reversed(range(k)):
        x, y = power(j)
        for c in (3, 2, 1, 0):
            step = (cur[0]+c*x, cur[1]+c*y)
            if fits(step):
                assert c <= 2
                out.append(c if delta >= 0 else -c)
                cur = step
                break
    assert not fits((cur[0]+1, cur[1]))
    return tuple(reversed(out))


def matrix(z, direction, s):
    x, y = z
    a, b = ((2*x+y, x+y) if direction == 1 else (x-y, 2*y-x))
    return a % s, b % s


def disjoint_centers(r, k, s, copies):
    # Boxes of side D. Test every potential overlap by the center bound
    # for nonzero relative powers. The examples need no marker sampling.
    D = 256*r
    W = D*3**(2*k)
    rng = Random(s+r)
    centers = [(rng.randrange(D, s-D), rng.randrange(D, s-D)) for _ in range(copies)]
    for start in centers:
        for direction in (-1, 1):
            z = start
            for level in range(2*k+1):
                targets = centers if level else [c for c in centers if c != start]
                for p in targets:
                    assert max(min((x-y) % s, (y-x) % s) for x, y in zip(z, p)) > W+D
                z = matrix(z, direction, s)
    assert len(set(centers)) == copies
    return centers


def test(r, s, copies):
    k = (100*r-1).bit_length()
    starts = Counter()
    visits = Counter()
    recovered = defaultdict(list)
    edges = wraps = corrections = 0
    for ox, oy in disjoint_centers(r, k, s, copies):
        pts = {(u, v): (ox + rotate(u, v), oy + rotate(-v, u))
               for u in range(r) for v in range(r)}
        assert len(set(pts.values())) == r*r

        def letter(axis, direction, shift):
            nonlocal z
            p = list(z)
            p[axis] = (p[axis] + direction*(p[1-axis]+shift)) % s
            z = tuple(p)
            visits[z] += 1

        def walk(direction):
            axes = (1, 0) if direction == 1 else (0, 1)
            for i in axes:
                letter(i, direction, 0)

        def translate(axis, n):
            for _ in range(abs(n)):
                if n >= 0:
                    letter(axis, -1, 0)
                    letter(axis, 1, 1)
                else:
                    letter(axis, -1, 1)
                    letter(axis, 1, 0)

        for (u, v), source in pts.items():
            for sigma in (1, -1):
                a, row = (u, v) if sigma == 1 else (v, u)
                for direction in (-1, 1):
                    for shift in (0, 1):
                        raw = a + direction*(row+shift)
                        delta = raw % r-a
                        target = pts[raw % r, row] if sigma == 1 else pts[row, raw % r]
                        z = source
                        edges += 1
                        wraps += int(raw != raw % r)
                        visits[z] += 1

                        def start(kind, level):
                            starts[z] += 1
                            recovered[z, sigma, direction, shift, kind].append((level, row, delta))

                        for j, digit in enumerate(digits(k, sigma, delta)):
                            start("digit", -sigma*j)
                            translate(0, digit)
                            start("out", -sigma*j)
                            walk(-sigma)
                        for j in reversed(range(1, k+1)):
                            start("back", -sigma*j)
                            walk(sigma)
                        start("end", 0)
                        correction = tuple(a-b for a, b in zip(target, z))
                        assert sum(c*c for c in correction) < 64
                        corrections = max(corrections, max(map(abs, correction)))
                        for i, c in enumerate(correction):
                            translate(i, c)
                        assert z == target
    for group in recovered.values():
        assert len({(j, row) for j, row, _ in group}) == 1
        assert len(group) == len(set(group)) <= 2
    assert max(starts.values()) <= 8*4*2
    return edges, wraps, corrections, max(starts.values()), max(visits.values())


if __name__ == "__main__":
    print("r, moves, wraps, max correction coordinate, max starts, max visits")
    for r, s in ((3, 2**61-1), (6, 2**70), (11, 2**61-1), (17, 3**52), (31, 2**76)):
        print(r, *test(r, s, 2))
