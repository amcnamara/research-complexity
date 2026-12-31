"""Independent finite checks of the superface count and the switching lift."""

from itertools import combinations, permutations, product
from math import factorial, gcd


def bits(n):
    return list(product((0, 1), repeat=n))


def orders(r, s, n):
    """Enumerate every score and every word, ignoring no trailing bits."""
    p = 2**r
    blocks = n // p
    size = blocks * p
    penalty = size * (p - 1) + 1
    seen = set()
    free = bits(n)
    for perms in product(permutations(range(p)), repeat=s * blocks):
        face = set()
        for address, selector in product(bits(r), bits(s)):
            t = sum(x << i for i, x in enumerate(address))
            u = sum(selector)
            gaps = [
                t - sum(z * perms[j * blocks + h][i] for j, z in enumerate(selector))
                for h in range(blocks) for i in range(p)
            ]
            base = -(blocks * t * (t + 1) // 2) - size * t * (1 - u) - penalty * u * (u - 1)
            for x in free:
                value = base + sum(a * b for a, b in zip(gaps, x))
                assert value <= 0
                if not (t or u):
                    assert value == 0
                if u > 1:
                    assert value < 0
                if value == 0:
                    face.add((t, selector, x))
        # A column with threshold i can first be set to one at address i.
        for j in range(s):
            one = tuple(int(a == j) for a in range(s))
            for h in range(blocks):
                recovered = tuple(
                    min(t for t, z, x in face if z == one and x[h * p + i])
                    for i in range(p)
                )
                assert recovered == perms[j * blocks + h]
        seen.add(frozenset(face))
    assert len(seen) == factorial(p) ** (s * blocks)
    print(f"{r} address, {s} selector, {n} free bits: {len(seen)} distinct superfaces")


def dot(x, y):
    return sum(a * b for a, b in zip(x, y, strict=True))


def cross(x, y):
    a, b, c = x
    d, e, f = y
    return b*f - c*e, c*d - a*f, a*e - b*d


def facets(points, endpoint):
    """All native facets of R through H plus this segment endpoint.

    Differences inside H span the three retained coordinates. In the
    quotient a facet therefore needs two independent tight differences.
    """
    diff = {(a, b - endpoint, c) for a, b, c in points}
    rows = set()
    for x, y in combinations(diff, 2):
        normal = cross(x, y)
        scale = gcd(*normal)
        if not scale:
            continue
        for sign in (-1, 1):
            row = tuple(sign * v // scale for v in normal)
            if all(dot(row, w) <= 0 for w in diff):
                rows.add(row)
    return rows


def switching():
    # Prices (a,b,c) on y, y*x1, y*x2. Q is the unit b segment.
    target = {(y, y*x1, y*x2) for y, x1, x2 in bits(3)}
    positive = {(a, b + i, c) for a, b, c in target for i in (0, 1)}
    local = [facets(positive, i) for i in (0, 1)]
    assert list(map(len, local)) == [3, 3] and local[0] != local[1]
    rows = local[0] | local[1]
    records = {}
    for q in product(range(-3, 4), repeat=3):
        if max(dot(q, x) for x in target) != 0:
            continue
        face = frozenset(x for x in target if dot(q, x) == 0)
        opt = max(dot(q, w) for w in positive)
        winners = {w for w in positive if dot(q, w) == opt}
        tight = frozenset(row for row in rows
                          if min(dot(row, w) for w in winners)
                          == max(dot(row, w) for w in positive))
        assert tight <= local[int(q[1] > 0)]
        assert records.setdefault(tight, face) == face
    # At ties of Q more than one local family may contain the same row set.
    L = len(set(records.values()))
    T = max(map(len, local))
    J = len(local)
    assert L == 10 and 2**T < L <= J * 2**T
    print(f"Split square cone: L={L}, J={J}, T={T}, {len(records)} distinct tight sets")


if __name__ == "__main__":
    orders(1, 1, 3)
    orders(1, 2, 5)
    orders(2, 2, 4)
    switching()
