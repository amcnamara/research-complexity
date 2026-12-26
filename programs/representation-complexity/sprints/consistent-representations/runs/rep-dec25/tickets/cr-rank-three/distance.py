"""Finite controls for the additive integer distance. Run with Python 3.12 or later."""
from fractions import Fraction as F
from itertools import combinations, product
from math import isqrt
from random import Random


def fold(x, bits):
    return min(x, (1 << bits)-1-x)  # distance to nearest endpoint


def center_fold(x, bits):
    return (1 << (bits-1))-1-fold(x, bits)


def truncate(x, bits, s):
    for i in range(s):
        x = center_fold(x, bits-i)
    return x


def piece(x, bits, s):
    if s == 0:
        return x
    t = bits-s
    z = x % (1 << t)
    return z if x >> t & 1 else (1 << t)-1-z


def sign(x, bits, s):
    current = x >> (bits-1-s) & 1
    previous = x >> (bits-s) & 1 if s else 1
    return current == previous


def parts(x, bits, s):
    t = piece(x, bits, s+1)
    return [1]+[2**(i+1)*(t >> i & 1) for i in range(bits-s-1)]


def rectangle_list(a, b, bits):
    return sum(u*v for s in range(bits)
               if sign(a, bits, s) != sign(b, bits, s)
               for u in parts(a, bits, s) for v in parts(b, bits, s))


def grouped(x, y, bits, count):
    length = 1 << (bits-count)
    a = y//length * length
    b = a+length-1
    diff = lambda z: (x-z)**2-(piece(x, bits, count)-piece(z, bits, count))**2
    assert diff(a) >= 0 and diff(b) >= 0
    if a == b:
        return diff(a)
    return ((b-y)*diff(a)+(y-a)*diff(b))/F(b-a)


def folds():
    bits = 7
    for s in range(bits+1):
        for x in range(1 << bits):
            assert piece(x, bits, s) == truncate(x, bits, s)
    for x, y in product(range(1 << bits), repeat=2):
        assert rectangle_list(x, y, bits) == (x-y)**2
        for p in range(1, bits+1):
            a, b, d = x, y, bits
            total = 0
            while d:
                c = min(d, p)
                total += grouped(a, b, d, c)
                a, b, d = piece(a, d, c), piece(b, d, c), d-c
            assert total == (x-y)**2
    print("integer pairs", 4**bits, "grouped fold tests", bits*4**bits)


def strict_parameters():
    # A local exact expansion of 1/count + c times one assignment indicator.
    c, count = 37, 13
    delta = F(1, 2**14 * count * (c+1))
    for k in range(13):
        coef = [1/(count*(1+delta)**k)+c*(-delta)**j/(1-delta**2)**k
                for j in range(k+1)]
        assert min(coef) > 0
        for d in range(k+1):
            # By symmetry it suffices to evaluate one word of each distance d.
            v = (1 << d)-1
            result = sum(coef[u.bit_count()]*delta**((u ^ v).bit_count())
                         for u in range(1 << k))
            assert result == F(1, count)+c*(v == 0)
    print("positive coefficient inversion, distance classes", sum(range(1, 14)))


def graph():
    # Sixty-four permutations on each side, h=6. All balanced core cuts.
    h = 6
    rng = Random(245)
    perms = [rng.sample(range(h), h) for _ in range(64)]
    adj = [{p[i] for p in perms} for i in range(h)]
    assert all(len(z) == h for z in adj)
    count = 0
    for cut in range(1 << (2*h)):
        if not 2*h//3 <= cut.bit_count() <= 4*h//3:
            continue
        left = {i for i in range(h) if cut >> i & 1}
        right = {j for j in range(h) if not (cut >> (j+h) & 1)}
        if len(left)+len(right) < h:
            left = set(range(h))-left
            right = set(range(h))-right
        matching = []
        for v in left:
            choices = adj[v] & right
            if choices:
                u = min(choices)
                matching.append((v, u))
                right.remove(u)
        assert len(matching) >= h//6
        count += 1
    for h in (12, 18):
        perms = [rng.sample(range(h), h) for _ in range(64)]
        for a in combinations(range(h), h//6):
            neighbors = {p[i] for p in perms for i in a}
            assert len(neighbors) > h-h//6
    print("balanced core cuts", count, "neighborhood tests at h=12,18")


def rank(rows):
    basis = {}
    for row in rows:
        z = list(map(F, row))
        for j, v in basis.items():
            if z[j]:
                t = z[j]
                z = [a-t*b for a, b in zip(z, v)]
        j = next((i for i, x in enumerate(z) if x), None)
        if j is not None:
            basis[j] = [a/z[j] for a in z]
    return len(basis)


def private(bits):
    m = 4**bits
    primes = [z for z in range(2, m+1) if all(z%j for j in range(2, isqrt(z)+1))]

    def ok(x):
        for p in primes:
            while not x%p:
                x //= p
        return isqrt(x)**2 != x

    return next(t for t in range(10**6, 10**6+10000)
                if all(ok(1+t*d*d) for d in range(1, 2**bits)))

def small_instance():
    # K_{2,2}: four cores, four private digits on each side.
    edges = list(product(range(2), repeat=2))
    t = private(4)  # independent small number-theory control, distances 1..15
    coeffs = [sum(8**j for j, (u, _) in enumerate(edges) if v == u)
              for v in range(2)]
    coeffs += [-sum(8**j for j, (_, u) in enumerate(edges) if v == u)
               for v in range(2)]
    coeffs += [8**j for j in range(4)]+[-8**j for j in range(4)]

    def linear(word):
        return sum(c for i, c in enumerate(coeffs) if word >> i & 1)

    table = []
    for assignment in range(4096):
        bit = lambda i: (assignment >> i) & 1
        a = sum((bit(u)+bit(4+i))*8**i for i, (u, v) in enumerate(edges))
        b = sum((bit(v+2)+bit(8+i))*8**i for i, (u, v) in enumerate(edges))
        target = 1+t*(a-b)**2
        assert a-b == linear(assignment)
        assert target == 1+t*rectangle_list(a, b, 3*len(edges))
        table.append(target)

    def masks(side):
        return [j for j in range(4096) if j & side == j]

    # Check the ranks over Q by direct elimination for one source tree.
    scopes = [1 << j for j in range(12)]
    for shift, controls in [(0, ((4, 5), (6, 7))), (2, ((8, 10), (9, 11)))]:
        gs = []
        for j, (u, v) in enumerate(controls):
            block = (1 << u) | (1 << v)
            gs.append(block | (1 << (shift+j)))
            scopes.extend((block, gs[-1]))
        scopes.append(sum(gs))
    assert len(scopes) == 22
    ranks = []
    for side in scopes:
        rows, cols = masks(side), masks(4095 ^ side)
        if len(rows) > len(cols):
            rows, cols = cols, rows
        ranks.append(rank([[table[i | j] for j in cols] for i in rows]))
    assert max(ranks) == 3
    print("4096 assignments, 22 source edges, max rank", max(ranks),
          "separate private-prime tests", 15, "T", t)

    # Pair the two cores on the left across to the right in either order.
    tests = 0
    for pair in ((0, 1), (1, 0)):
        diag = []
        for word in range(4):
            a = word
            for i in range(2):
                a |= (word >> i & 1) << (2+pair[i])
            for j, (u, v) in enumerate(edges):
                if v != pair[u]:
                    a |= (a >> (2+v) & 1) << (4+j)
                    a |= (a >> u & 1) << (8+j)
            assert linear(a) == 0
            diag.append(a)
        # Vary all private-bit placements on the cut, including splitting pairs.
        for private_set in range(256):
            side = 3 | (private_set << 4)
            rows = [w & side for w in diag]
            cols = [w & (4095 ^ side) for w in diag]
            pts = list(map(linear, rows))
            assert len(set(pts)) == 4
            assert all(linear(c) == -z for c, z in zip(cols, pts))
            assert [[table[r | c] for c in cols] for r in rows] == [
                [1+t*(x-y)**2 for y in pts] for x in pts]
            for i, j, k, l in product(range(4), repeat=4):
                if pts[i]-pts[j] == pts[k]-pts[l]:
                    assert all((i >> w & 1)-(j >> w & 1) ==
                               (k >> w & 1)-(l >> w & 1) for w in range(2))
            tests += 1
    print("matching restrictions and signed-digit uniqueness", tests)

def curved():
    # One ray can serve two consecutive points, never a pair with a skipped point.
    hits = 0
    for b in range(-20, 21):
        for c in range(-20, 121):
            vals = [x*x+b*x+c for x in range(11)]
            if min(vals) < 0:
                continue
            close = [i for i, v in enumerate(vals) if v < 1]
            assert len(close) <= 2
            if len(close) == 2:
                assert close[1] == close[0]+1
                hits += 1
    assert hits
    print("monic generator tests, adjacent pairs attained", hits)


if __name__ == "__main__":
    folds()
    strict_parameters()
    graph()
    small_instance()
    curved()
