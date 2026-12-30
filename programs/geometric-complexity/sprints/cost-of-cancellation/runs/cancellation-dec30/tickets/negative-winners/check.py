"""Exact finite checks for the two counts. No input files or third-party packages."""

from itertools import combinations, product
from math import comb, log2


def cyclic(s, h):
    return comb(s - (h + 1) // 2, s - h) + comb(s - (h + 2) // 2, s - h)


def budget_checks():
    tests = 0
    improved = 0
    for s in range(2, 101):
        for d in range(1, s):
            primal = cyclic(s, d)
            for k in range(1, d + 1):
                h = s - d + k - 1
                assert k <= h < s
                r = k - 1
                factor = comb(h, r)
                dual_scaled = cyclic(s, h) * factor
                # The minimum in (2) times k, with no rounding.
                bound = min(k * primal, dual_scaled)
                assert bound**4 * 4**s * 3**r <= 16 * 27**s * 4**r * factor**2 * k**2
                improved += dual_scaled < k * primal
                tests += 1
    print(f"{tests} dimension triples, {improved} strict dual improvements at fixed dimension")
    for s in (128, 512, 2048):
        # k = 2, so use the exact edge incidence count for the comparator.
        old = max(cyclic(s, d) for d in range(2, s))
        new = max(min(cyclic(s, d), (s - d + 1) * cyclic(s, s - d + 1) // 2)
                  for d in range(2, s))
        # The loss from counting edges can mask the gain at small sizes.
        assert new <= old and (new == old) == (s == 128)
        print(f"s={s}, k=2, log2 per row of finite envelopes {log2(old)/s:.8f} -> {log2(new)/s:.8f}")
    gamma = log2(27 / 4) / 4
    golden = log2((1 + 5**0.5) / 2)
    print(f"gamma={gamma:.10f}, stretch={1/(4*gamma):.10f}, old critical exponent={2-gamma/golden:.10f}")


def dot(u, v):
    return sum(a * b for a, b in zip(u, v, strict=True))


def display(x):
    return x + tuple(a * b for a, b in combinations(x, 2))


def labels(x):
    return dot((1, 2, 4, 8), x[:4]), dot((1, 4, 16, 64), x[:4])


def determinant(p, q, t):
    return (q[0] - p[0]) * (t[1] - p[1]) - (q[1] - p[1]) * (t[0] - p[0])


def prices(x, y, pairs):
    """Return the constant and linear coefficient of the affine wall price."""
    n = len(x)
    j = next(i for i in range(n) if x[i] != y[i])

    def score(z):
        loss = determinant(labels(x), labels(y), labels(z))**2 if j < 4 else 0
        for i in range(4 if j < 4 else 0, n):
            if x[i] == y[i]:
                loss += z[i] != x[i]
            elif i != j:
                loss += (z[i] ^ z[j]) != (x[i] ^ x[j])
        return -loss

    # Recover all linear and quadratic coefficients by finite differences.
    zero = score((0,) * n)
    linear = [score(tuple(int(i == j) for i in range(n))) - zero for j in range(n)]
    quad = [score(tuple(int(i in pair) for i in range(n))) - zero - linear[pair[0]] - linear[pair[1]]
            for pair in pairs]
    a = [128 * t for t in linear + quad]
    b = [0] * len(a)
    for w, pair, value in ((a, (0, 1), -1), (b, (2, 3), 16)):
        p = n + pairs.index(pair)
        w[p] += value
        w[j] -= value * (display(x)[p] - display(y)[p]) * (x[j] - y[j])
    return a, b


def cube_image(n, pairs, v, u):
    """Enumerate the actual lifted vertices with common denominator L."""
    d = n + len(pairs)
    m = d
    L = 4**(m - 1)
    scale = 2**(5 * m + 40)
    free = [i for i in range(d) if i not in (n + pairs.index((0, 1)), n + pairs.index((2, 3)))]
    # Complement by unit columns, leaving a nonsingular two by two minor.
    i, j = [i for i in range(d) if i not in free]
    assert v[i] * u[j] - v[j] * u[i] != 0
    vertices = []
    for bits in product(range(2), repeat=m):
        zs = []
        t, h = 0, 0
        for bit in bits:
            assert t % 4 == 0
            y = L - t // 4 if bit else t // 4
            assert h % 16 == 0
            h = h // 16 + L * (y - t // 4)
            assert h == y**2
            t = y
            zs.append(y)
        # Coordinates of the output times L squared.
        z = [scale * (a * t * L + b * h) for a, b in zip(v, u, strict=True)]
        for index, value in zip(free, zs[:m-2], strict=True):
            z[index] += value * L
        vertices.append((t, z))
    assert len(set(t for t, _ in vertices)) == 2**m
    return sorted(vertices), L


def wall_checks(n):
    words = list(product(range(2), repeat=n))
    points = [display(x) for x in words]
    pairs = list(combinations(range(n), 2))

    def direction(data):
        return [0] * n + [data.get(pair, 0) for pair in pairs]

    v = direction({(0, 3): 8, (1, 3): -6, (2, 3): 1})
    u = direction({(0, 1): 8, (0, 2): -6, (0, 3): 1})
    if n == 4:
        vertices, L = cube_image(n, pairs, v, u)
    walls = witnesses = 0
    for i, j in combinations(range(len(words)), 2):
        a, b = prices(words[i], words[j], pairs)
        assert (dot(a, v), dot(a, u), dot(b, v), dot(b, u)) == (0, -8, 16, 0)
        # Both ends of the closed price interval expose exactly this edge.
        for w in (a, [x + y for x, y in zip(a, b, strict=True)]):
            values = [dot(w, point) for point in points]
            assert sum(map(abs, w)) <= 2**33 * n
            best = max(values)
            assert {p for p, value in enumerate(values) if value == best} == {i, j}
        walls += 1
        if n != 4:
            continue
        prev = None
        for t, vertex in vertices:
            A, B = dot(a, vertex) * L, dot(b, vertex)
            if prev is not None:
                s, C, E = prev
                # Consecutive score lines cross strictly between s and t.
                # Thus at every listed parameter the corresponding line
                # beats all earlier and all later lines by transitivity.
                assert C + E * s > A + B * s
                assert C + E * t < A + B * t
            prev = t, A, B
            witnesses += 1
        if (i, j) == (0, 1):
            # On this wall, adding this fixed segment gives two distinct
            # full endpoints and the same projected point at every witness.
            segment = [x - y for x, y in zip(points[i], points[j], strict=True)]
            assert any(segment) and dot(segment, a) == dot(segment, b) == 0
    print(f"n={n}, {walls} complete price intervals, {witnesses} full-dimensional winner tests")


if __name__ == "__main__":
    budget_checks()
    triples = list(combinations(map(labels, product(range(2), repeat=4)), 3))
    assert len(triples) == 560 and all(determinant(*t) for t in triples)
    for order in (4, 5, 6):
        wall_checks(order)
