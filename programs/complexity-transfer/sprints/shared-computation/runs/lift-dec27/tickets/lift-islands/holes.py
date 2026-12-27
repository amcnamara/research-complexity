"""Forced root, arbitrary holes, bottom rank and the two contour events."""
from itertools import product
from fractions import Fraction


def subsets(s):
    t = s
    while True:
        yield t
        if not t:
            return
        t = (t-1) & s


def ends(n, s):
    reached = s & 1
    for t in range(1, n):
        reached = (reached | 2*reached) & (s >> (t*(t+1)//2))
    return reached


def rank(cols, p):
    basis = {}
    for col in cols:
        v = [z % p for z in col]
        while any(v):
            i = next(k for k, z in enumerate(v) if z)
            if i not in basis:
                basis[i] = [x*pow(v[i], -1, p) % p for x in v]
                break
            v = [(x-v[i]*y) % p for x, y in zip(v, basis[i])]
    return len(basis)


def words(n):
    N = n*(n+1)//2
    count = matrices = 0
    for free in subsets((1 << N)-2):
        if not ends(n, free+1):
            continue
        count += 1
        values = {}
        for a in subsets(free):
            values[a] = sum((-1)**((free-s).bit_count()) for s in subsets(a) if ends(n, s+1))
            for t in range(n-1):
                for i in range(t*(t+1)//2, (t+1)*(t+2)//2):
                    if (a+1) >> i & 1 and not ((a+1) >> (i+t+1) & 3):
                        assert values[a] == 0
        ids = [i for i in range(N) if free >> i & 1]
        bits = list(product(range(2), repeat=len(ids)))
        tables = [[sum((ai != bi) << i for i, ai, bi in zip(ids, x, y)) for x in bits]
                  for y in product(range(3), repeat=len(ids))]
        for p in (2, 3, 5):
            assert rank(([values[a] for a in col] for col in tables), p) == len(bits)
            matrices += 1
            for j in range(n):
                leaf = 1 << (N-n+j)
                if not leaf & free:
                    continue
                candidates = set()
                for s in subsets(free):
                    if ends(n, s+1) == 1 << j:
                        candidates.update(subsets(s ^ leaf))
                # For alphabet two each support indexes one basis vector.
                assert rank(([values[a | leaf] for a in col] for col in tables), p) == len(candidates)
                matrices += 1
    print("side, viable hole patterns, rank tests", n, count, matrices)


def contour(s, n):
    # Trace one simple clockwise cycle through the apex top edge.
    edges = set()
    def add(cell):
        x, y = cell
        corners = [(x, y), (x+1, y), (x+1, y+1), (x, y+1), (x, y)]
        for a, b in zip(corners, corners[1:]):
            if (b, a) in edges:
                edges.remove((b, a))
            else:
                edges.add((a, b))
    reached = set()
    for t in range(n):
        for i in range(t+1):
            if s >> (t*(t+1)//2+i) & 1 and (not t or (i-1, t-i) in reached or (i, t-i-1) in reached):
                reached.add((i, t-i))
                add((i, t-i))
    vertices = [(0, 0), (1, 0)]
    edges.remove(tuple(vertices))
    while vertices[-1] != vertices[0]:
        a = vertices[-1]
        b = min(v for u, v in edges if u == a)
        edges.remove((a, b))
        if b in vertices[1:]:
            del vertices[vertices.index(b)+1:]
        else:
            vertices.append(b)
    length = len(vertices)-1
    out = []
    for (x, y), (u, v) in zip(vertices, vertices[1:]):
        if v > y:  # east face
            out.append((x, y))
        if u < x:  # south face
            out.append((u, y))
    missing = {(i, j) for i, j in out if i+j < n}
    assert all(not s >> ((i+j)*(i+j+1)//2+i) & 1 for i, j in missing)
    assert 2*len(out) == length
    return length, len(missing)


def boundaries(n):
    N = n*(n+1)//2
    b = n//2
    top = (1 << (b*(b+1)//2))-1
    a = c = 0
    for s in range(1, 1 << N, 2):
        end = ends(n, s)
        if not end and s & top == top:
            length, m = contour(s, n)
            assert length >= 4*b and 4*m >= length
            a += 1
        if end.bit_count() == 1:
            length, m = contour(s, n)
            assert length >= 2*(n+1) and 4*(m+1) >= length
            c += 1
    print("side, no crossing, unique endpoint", n, a, c)


def thinning():
    # Deliberately correlated erasures, each pair of sites missing together.
    q = Fraction(1, 256)
    mass = {0: 1-q*q}
    for i in range(4):
        mass[3 << (2*i)] = q*q/4
    for a in range(256):
        bound = sum(w for u, w in mass.items() if u & a == a)
        assert bound <= q**a.bit_count()
        value = sum(w*q**((a & ~u).bit_count()) for u, w in mass.items())
        assert value <= (2*q)**a.bit_count()
    assert 3**4 < 128
    print("correlated thinning tests", 256)


if __name__ == "__main__":
    words(2)
    words(3)
    for n in range(2, 6):
        boundaries(n)
    thinning()
