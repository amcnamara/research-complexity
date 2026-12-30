"""Exact controls for common reversal IDs. Run with Python 3, no packages."""
from itertools import combinations, permutations, product
from math import factorial

M = 4
W = (4, 3, 2, 1)
NET = ((0, 1), (2, 3), (0, 2), (1, 3), (1, 2))
LEFT, RIGHT = (1, 3, 2, 4), (4, 3, 2, 1)
WORDS = tuple(product((0, 1), repeat=M))
PERMS = tuple(permutations(W))
GRID = tuple(product((-1, 0, 1), repeat=M))


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def network(p, forced=None):
    """Descending comparator network, low = sum - high."""
    x, record = list(p), []
    for j, (h, l) in enumerate(NET):
        a, b = x[h], x[l]
        record.append((a > b) - (a < b))
        y = (a, b)[forced[1]] if forced and forced[0] == j else max(a, b)
        x[h], x[l] = y, a+b-y
    return x, tuple(record)


def sensitivity(sign):
    # Freeze every later choice. Independently inject a unit at each high node.
    result = []
    for changed in range(len(NET)):
        x = [0] * M
        for j, (h, l) in enumerate(NET):
            a, b = x[h], x[l]
            assert sign[j]
            y = (a if sign[j] == 1 else b) + (j == changed)
            x[h], x[l] = y, a+b-y
        assert sorted(x) == [-1, 0, 0, 1]
        result.append(dot(x, W))
    return tuple(result)


def sort_checks():
    records = set()
    for p in PERMS:
        out, signs = network(p)
        assert tuple(out) == W
        assert all(sensitivity(signs))
        records.add(signs)
    assert len(records) == factorial(M)
    for j, b in product(range(len(NET)), range(2)):
        assert any(dot(network(p, (j, b))[0], W) < dot(W, W) for p in PERMS)
    print("orders, strict coefficients, destructive substitutions per copy",
          len(records), len(records)*len(NET), 2*len(NET))


def matching_checks():
    # Supply every projected perfect matching including both options per column.
    marked = [(w, tuple(a*k for a, k in zip(w, x))) for w in PERMS for x in WORDS]
    count = 0
    for p in GRID:
        v = {w: dot(p, w) for w in PERMS}
        b = dot(network(p)[0], W)
        assert b == max(v.values())
        for c in GRID:
            C = max(c)
            pp = tuple(a + max(0, k) for a, k in zip(p, c))
            bp = dot(network(pp)[0], W)
            assert bp == max(v[w] + dot(c, z) for w, z in marked)
            assert bp >= b and (C > 0 or bp == b)
            for R in (-2, -1, 0, 1, 2):
                assert max(0, R+b-bp, R+C) == max(0, R, R+C)
                count += 1
    print("guard checks including ties", count)


def height(k):
    return tuple(((k*k) >> i) & 1 for i in range((M*M).bit_length()))


def cardinality():
    tests = 0
    for p in GRID:
        a, _ = network(p)
        for h in ((0,)*5, (-1, -2, -4, -8, -16), (3, -2, 1, -1, 1)):
            val = {x: dot(x, p) + dot(height(sum(x)), h) for x in WORDS}
            scores = [sum(a[:k]) + dot(height(k), h) for k in range(M+1)]
            best = max(scores)
            # Every best subset, including all ties in the sorted positions.
            recovered = {x for x in WORDS if scores[sum(x)] == best
                         and dot(x, p) == sum(a[:sum(x)])}
            assert best == max(val.values())
            assert recovered == {x for x in WORDS if val[x] == best}
            tests += 1
    faces = set()
    for order in permutations(range(M)):
        p = [0]*M
        for k, i in enumerate(order):
            p[i] = 2*k+1
        val = {x: sum(x)**2 - dot(p, x) for x in WORDS}
        assert max(val.values()) == 0
        faces.add(frozenset(x for x in WORDS if val[x] == 0))
    assert len(faces) == factorial(M)
    print("cardinality tests, distinct prefix faces", tests, len(faces))


def star():
    # All prices below are unscaled directions. The extra apex stays at -1.
    # Each profile represents the three choices of the triangular factor.
    tested = 0
    edges = list(product(range(3), WORDS))
    for a, b in combinations(edges, 2):
        if not (a[1] == b[1] or
                (a[0] == b[0] and sum(x != y for x, y in zip(a[1], b[1])) == 1)):
            continue
        for seam in ({a}, {a, b}, {b}):
            labels, words = map(set, zip(*seam))
            tri = [0 if k in labels else -1 for k in range(3)]
            v = tuple(2*u-1 if u == w else 0 for u, w in zip(min(words), max(words)))
            off = tri[0] - sum(max(0, k) for k in v)
            prices = {e: off + tri[e[0]] - tri[0] + dot(e[1], v) for e in edges}
            R = max(prices.values())
            assert R == 0 and {e for e in edges if prices[e] == R} == seam
            # Interpolate prices in the two parallel walls, scaled by four.
            for j in range(5):
                p = tuple((4-j)*x + j*y for x, y in zip(LEFT, RIGHT))
                c = (-4,)*M
                h, sig = network(p)
                hp, sigp = network(tuple(x+max(0, k) for x, k in zip(p, c)))
                assert sig == sigp
                if j in (0, 4):
                    assert sig == ((-1 if j == 0 else 1),)*len(NET)
                    assert all(sensitivity(sig))
                # The apex and exactly the endpoint set survive in both controls.
                base = -240 + dot(W, h)
                marked = -300 + dot(W, hp)
                cardinal = -240 + max(sum(h[:k]) for k in range(M+1))
                assert max(base, marked, cardinal, R+max(c)) < 0
                assert R + dot(W, h) - dot(W, hp) == 0
                tested += 1
    print("spokes, route samples including seams", len(edges), tested)
    for p in (LEFT, RIGHT):
        _, sig = network(p)
        z = sensitivity(sig)
        print(p, "signs", sig, "gap coefficients", z, tuple(-x for x in z))


if __name__ == "__main__":
    sort_checks()
    matching_checks()
    cardinality()
    star()
