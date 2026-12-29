"""Canonical path formula on labelled grids, including cancellation."""
from itertools import product
from random import Random

from rings import inc


def tris(x, y):
    return (((x, y), (x+1, y), (x, y+1)),
            ((x+1, y+1), (x, y+1), (x+1, y)))


def faces(H, c):
    out = {}
    for x, y in product(range(H), repeat=2):
        for k, triangle in enumerate(tris(x, y)):
            a, b, d = (c[v] for v in triangle)
            if a != b and b != d and d != a:
                out[x, y, k] = inc(a, b)
    return out


def cross(u, v, f):
    x, y = u
    z, w = v
    if y > w:
        return -cross(v, u, f)
    return sum(sign for (a, b, k), sign in f.items()
               if y <= b < w and ((z >= a+1 or x+y >= a+b+1+k)
                                  if z < x else x >= a+1))


def cost(u, v, f):
    x, y = u
    z, w = v
    return max(abs(x-z), abs(y-w), abs(x+y-z-w))-3*cross(u, v, f)


def check_ray(H=5):
    count = 0
    for a, b, k in product(range(H), range(H), (0, 1)):
        f = {(a, b, k): 1}
        for x, y, z, w in product(range(H+1), repeat=4):
            if y >= w:
                continue
            # Walk one edge at a time, counting actual ray intersections.
            ca = 0
            j = x
            for r in range(y, w):
                nxt = j-int(j > z)
                if r == b:
                    top = 1+k
                    ca += (3-top)*j+top*nxt > 3*a+top
                j = nxt
            assert ca == cross((x, y), (z, w), f)
            count += 1
    return count


def lift(H, c, f):
    h = {(0, 0): c[0, 0]}
    for x, y in product(range(H+1), repeat=2):
        if x+y == 0:
            continue
        u = (x-1, y) if x else (0, y-1)
        v = (x, y)
        h[v] = h[u]+inc(c[u], c[v])-3*cross(u, v, f)
    return h


def anchors(H, f, marked):
    return set(marked) | {u for x, y, k in f for u in tris(x, y)[k]}


def rim(H):
    return {p for x in range(H+1) for p in ((x, 0), (x, H), (0, x), (H, x))}


def samples(H, f, v):
    # The varying coordinate can be x, y or contribute to x+y.
    x, y = v
    breaks = {0, 3, H, x, y, x+y, x+y-H}
    for a, b, k in f:
        breaks.update((a, b, a+b+1+k, a+b+1+k-H))
    pts = set()
    for t in breaks:
        for s in (t-1, t, t+1):
            if 0 <= s <= H:
                pts.update(((0, s), (H, s), (s, 0), (s, H)))
    return pts


def exercise(H, c, known, compact):
    f = faces(H, c)
    h = lift(H, c, f)
    A = anchors(H, f, known)
    ext = rim(H)
    full = A | ext
    assert all(h[v] % 3 == c[v] for v in c)
    out = {}
    for v in c:
        best = min(h[u]+cost(u, v, f) for u in full)
        out[v] = best % 3
        if v in full:
            assert best == h[v]
        if compact:
            S = A | samples(H, f, v)
            assert best == min(h[u]+cost(u, v, f) for u in S)
    assert faces(H, out) == f
    return len(f), int(c != out)


def tiny():
    cases = many = changed = 0
    for digits in product(range(3), repeat=9):
        c = dict(zip(product(range(3), repeat=2), digits))
        n, x = exercise(2, c, [], False)
        cases += 1
        many += n > 1
        changed += x
    return cases, many, changed


def fixed():
    rng = Random(415)
    cases = many = changed = 0
    for H, count in ((4, 160), (9, 40), (16, 12), (32, 4)):
        for t in range(count):
            c = {p: int(p[1] <= 3) if p[0] == 0 else 2
                 for p in product(range(H+1), repeat=2)}
            for _ in range(t % 20):
                c[rng.randrange(1, H), rng.randrange(1, H)] = rng.randrange(3)
            if t % 4 == 0:
                # Vary a transition in the first strip.
                k = rng.randrange(1, H)
                for y in range(1, H):
                    c[1, y] = int(y <= k)
            marked = rng.sample(list(c), min(t % 9, H))
            n, x = exercise(H, c, marked, True)
            assert n % 2 == 1
            cases += 1
            many += n > 1
            changed += x
    return cases, many, changed


def long():
    # For the exterior arithmetic alone it suffices to use cut lists
    # of signed total one, independently of their realizability.
    rng = Random(811)
    count = 0
    largest = 0
    for H in (1152, 2304):
        ext = rim(H)
        for k in (1, 3, 7):
            f = {(0, 3, 0): 1}
            while len(f) < k:
                u = rng.randrange(H), rng.randrange(H), rng.randrange(2)
                if u not in f:
                    f[u] = -1 if len(f) % 2 else 1
            def height(v):
                x, y = v
                if x == 0:
                    return int(y <= 3)
                if y == 0:
                    return 2
                if y == H:
                    return -1
                assert x == H
                return 2-3*sum(s for (_, b, _), s in f.items() if b < y)
            for _ in range(24):
                v = rng.randrange(H+1), rng.randrange(H+1)
                S = samples(H, f, v)
                largest = max(largest, len(S))
                assert len(S) <= 12*(7+4*k)
                for order in (0, 1):
                    def value(u):
                        if order:
                            return cost(v, u, f)-height(u)
                        return height(u)+cost(u, v, f)
                    assert min(map(value, S)) == min(map(value, ext))
                    count += 1
    return count, largest


if __name__ == "__main__":
    print("canonical ray counts", check_ray())
    print("arbitrary small tables, multiple faces, changed", tiny())
    print("fixed boundary tables, multiple faces, changed", fixed())
    print("boundary minima on large squares", long())
