"""Finite checks of the join and its triangle seams. No optimization oracle."""
from itertools import combinations, product


def bits(n):
    return tuple(product((0, 1), repeat=n))


def partitions(n):
    # Restricted growth strings, one representative for each set partition.
    def extend(t):
        if len(t) == n:
            yield t
        else:
            for k in range(max(t) + 2):
                yield from extend(t + (k,))
    yield from extend((0,))


def pairs(x):
    return tuple(a * b for a, b in combinations(x, 2))


def join_checks():
    tests = points = 0
    for n in range(3, 8):
        cube = bits(n)
        for part in partitions(n):
            q = max(part) + 1
            if q > n - 2:
                continue
            anchors = [part.index(i) for i in range(q)]
            extra = [i for i in range(n) if i not in anchors]
            for sw in extra:
                rest = [i for i in extra if i != sw]
                got = set()
                tests += 1
                for x in cube:
                    points += 1
                    a = tuple(x[i] for i in anchors)
                    z = x[sw] - a[part[sw]]
                    b = tuple(x[i] - a[part[i]] for i in rest)
                    cost = ((q + 1) * z * (z - 1) // 2 + z * sum(a)
                            + sum(d * (d - z) for d in b))
                    assert cost >= 0
                    if cost:
                        continue
                    assert z in (0, 1)
                    assert (z, a, b) not in got
                    got.add((z, a, b))
                    # Reconstruct all coordinates, checking cross products vanish.
                    left = tuple(a[k] for k in part)
                    right = tuple(z if i == sw else b[rest.index(i)] if i in rest else 0
                                  for i in range(n))
                    assert x == tuple(u + v for u, v in zip(left, right))
                    assert pairs(x) == tuple(u + v for u, v in zip(pairs(left), pairs(right)))
                assert got == ({(0, a, (0,) * len(rest)) for a in bits(q)}
                               | {(1, (0,) * q, b) for b in bits(len(rest))})
    return tests, points


def penalty(vertices, cube):
    """Each unobserved pair of bits costs one, as does a wrong constant bit."""
    q = len(cube[0])
    literals = tuple((i, k) for i in range(q) for k in (0, 1)
                     if all(w[i] != k for w in vertices))
    forbidden = tuple((i, j, k, l) for i, j in combinations(range(q), 2)
                      for k, l in product((0, 1), repeat=2)
                      if all((w[i], w[j]) != (k, l) for w in vertices))
    return {x: (sum(x[i] == k for i, k in literals)
                + sum((x[i], x[j]) == (k, l) for i, j, k, l in forbidden))
            for x in cube}


def seams():
    # The pair-pattern test alone can leave a fourth winner for three words.
    # On coordinates distinguishing them interpolate each remaining bit.
    totals = [0, 0, 0]
    for q in range(2, 7):
        cube = bits(q)
        v = (0,) * q
        edges = {p: penalty((v, p), cube) for p in cube if p != v}
        for p, r in combinations(cube[1:], 2):
            i, j = next((i, j) for i, j in combinations(range(q), 2)
                        if p[i] * r[j] != p[j] * r[i])
            d = p[i] * r[j] - p[j] * r[i]
            tri = penalty((v, p, r), cube)
            totals[0] += 1
            totals[1] += sum(t == 0 for t in tri.values()) > 3
            for x in cube:
                a = r[j] * x[i] - r[i] * x[j]
                b = p[i] * x[j] - p[j] * x[i]
                cost = tri[x] + sum((d * k - a * l - b * h) ** 2
                                     for k, l, h in zip(x, p, r))
                assert (cost == 0) == (x in (v, p, r))
                for e in (p, r):
                    assert (edges[e][x] == 0) == (x in (v, e))
                    assert (cost + 2 * edges[e][x] == 0) == (x in (v, e))
                totals[2] += 1
    return totals


if __name__ == "__main__":
    print("partitions with switch, tested words", *join_checks())
    print("triangles, spurious pair-only tests, tested words", *seams())
