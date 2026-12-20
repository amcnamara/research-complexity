"""Rational compiler for finite signed linear models. Input law must be valid.

The general LP fallback enumerates fixed-dimensional faces. No dependencies.
"""
from fractions import Fraction as F
from itertools import combinations, product


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def diff(a, b):
    return tuple(x-y for x, y in zip(a, b, strict=True))


def mv(A, x):
    return tuple(dot(row, x) for row in A)


def transpose(A):
    return tuple(zip(*A, strict=True))


def pivot_indices(rows):
    pivots = {}
    for i, row in enumerate(rows):
        x = list(row)
        for j in sorted(pivots):
            if x[j]:
                x = list(diff(x, tuple(x[j]*a for a in pivots[j])))
        if any(x):
            j = next(k for k, v in enumerate(x) if v)
            pivots[j] = tuple(F(v, x[j]) for v in x)
            yield i


def det(A):
    if not A:
        return 1
    if len(A) == 1:
        return A[0][0]
    return sum(v*(-1)**i * det(tuple(row[:i]+row[i+1:] for row in A[1:]))
               for i, v in enumerate(A[0]) if v)


def solve(A, b):
    den = det(A)
    if not den:
        return None
    cols = transpose(A)
    return tuple(F(det(cols[:i]+(tuple(b),)+cols[i+1:]), den) for i in range(len(A)))


def chart(points):
    diffs = [diff(p, points[0]) for p in points]
    proj = tuple(pivot_indices(transpose(diffs)))
    b = len(proj)
    if b == 0:
        return [()] * len(points)
    vs = [tuple(p[i] for i in proj) for p in diffs]
    I = max(combinations(range(1, len(vs)), b),
            key=lambda ids: abs(det([vs[i] for i in ids])))
    H = transpose([vs[i] for i in I])
    coords = [solve(H, v) for v in vs]
    assert max(abs(x) for p in coords for x in p) <= 1
    return coords


def directions(hull, b):
    # Vertices of the cells of the support function on the dual cube.
    for i in range(b):
        for s in (-1, 1):
            yield tuple(F(s*(i == j)) for j in range(b))
    if b == 1:
        return
    if b == 2:
        # Each edge of the planar hull gives one outward normal.
        order = sorted(set(hull))
        for seq in (order, order[::-1]):
            chain = []
            for p in seq:
                while len(chain) >= 2:
                    x, y = diff(chain[-1], chain[-2])
                    u, v = diff(p, chain[-1])
                    if x*v > y*u:
                        break
                    chain.pop()
                chain.append(p)
            for a, c in zip(chain, chain[1:]):
                x, y = diff(c, a)
                scale = max(abs(x), abs(y))
                yield (y/scale, -x/scale)
        yield from product((-1, 1), repeat=2)
        return
    cube = [(tuple(int(i == j) for j in range(b)), s)
            for i in range(b) for s in (-1, 1)]
    for x in hull:
        eqs = cube + [(diff(y, x), 0) for y in hull if x != y]
        for active in combinations(eqs, b):
            w = solve(*transpose(active))
            if w and any(w) and max(map(abs, w)) <= 1:
                yield w


def choose(coords, delta):
    b = len(coords[0])
    if not b:
        return [0]
    selected = [max(range(len(coords)), key=lambda i: coords[i][0])]
    while len(selected) < len(coords):
        gap = delta
        j = None
        for w in directions([coords[i] for i in selected], b):
            scores = [dot(w, p) for p in coords]
            gain = max(scores) - max(scores[i] for i in selected)
            if gain > gap:
                gap, j = gain, scores.index(max(scores))
        if j is None:
            break
        selected.append(j)
    return selected


def mix(point, vertices, delta):
    b = len(point)
    if point in vertices:
        return {vertices.index(point): F(1)}
    def valid(ids, weights):
        if not weights or min(weights) < 0 or sum(weights) != 1:
            return False
        total = sum(abs(x - sum(a*vertices[i][k] for i, a in zip(ids, weights)))
                    for k, x in enumerate(point))
        return total <= delta
    # Try pairs first, splitting at each zero of an absolute value.
    for i, j in combinations(range(len(vertices)), 2):
        for x, u, v in zip(point, vertices[i], vertices[j]):
            if u != v:
                t = (x-v)/(u-v)
                if valid((i, j), (t, 1-t)):
                    return {i: t, j: 1-t}
    # Enumerate a vertex of the feasible weight polytope for some simplex.
    for size in range(1, min(b+1, len(vertices))+1):
        for ids in combinations(range(len(vertices)), size):
            faces = [(tuple(int(i == j) for i in range(size)), 0) for j in range(size)]
            for s in product((-1, 1), repeat=b):
                faces.append((tuple(dot(s, vertices[i]) for i in ids), dot(s, point)+delta))
            for active in combinations(faces, size-1):
                weights = solve(*transpose((((1,)*size, 1),)+active))
                if valid(ids, weights):
                    return {i: x for i, x in zip(ids, weights) if x}
    raise AssertionError("hull certificate failed")


def compile_law(initial, matrices, end, eps):
    """Return kernels and a whole-word TV certificate.

    Kernel indices are the current label, then (letter, next label).

    matrices[t][a] acts on a column. end is a row. All numbers are rational.
    """
    n = len(matrices)
    assert n and 0 < eps <= 1
    delta = F(eps, max(1, n-1))
    bases = [[tuple(end)]]
    masses = [tuple(end)]
    for site in reversed(matrices):
        pool = [mv(transpose(A), z) for A in site for z in bases[-1]]
        bases.append([pool[i] for i in pivot_indices(pool)])
        masses.append(tuple(map(sum, transpose([mv(transpose(A), masses[-1]) for A in site]))))
    bases.reverse()
    masses.reverse()
    assert dot(masses[0], initial) == 1
    states = [tuple(initial)]
    output = []
    bound = F(0)
    pi = [F(1)]
    for t, site in enumerate(matrices):
        kernel = [{} for _ in states]
        children, edge, points = [], [], []
        for i, x in enumerate(states):
            for a, A in enumerate(site):
                y = mv(A, x)
                m = dot(masses[t+1], y)
                assert m >= 0
                if not m:
                    continue
                children.append(y)
                edge.append((i, a, F(m, dot(masses[t], x))))
                points.append(tuple(F(dot(z, y), m) for z in bases[t+1]))
        coords = chart(points)
        local = F(0) if len(coords[0]) <= 1 else delta
        ids = choose(coords, local)
        vertices = [coords[i] for i in ids]
        states = [children[i] for i in ids]
        for (i, a, p), point in zip(edge, coords, strict=True):
            weights = mix(point, vertices, local)
            residual = sum(abs(x - sum(a*vertices[j][k] for j, a in weights.items()))
                           for k, x in enumerate(point))
            assert residual <= local
            bound += pi[i]*p*residual
            for j, weight in weights.items():
                if weight:
                    kernel[i][a, j] = p*weight
        assert all(min(row.values()) > 0 and sum(row.values()) == 1 for row in kernel)
        output.append(kernel)
        following = [F(0)] * len(ids)
        for i, row in enumerate(kernel):
            for (_, j), p in row.items():
                following[j] += pi[i]*p
        pi = following
    assert bound <= eps
    return output, bound


def parabola(n):
    # State coordinates (mass, mass*x, mass*x^2).  The new bit a sends
    # x to (x+a)/2. A final binary test succeeds with probability 4x(1-x).
    sites = []
    for i in range(n):
        p = F(1, 2**401) if i == 0 else F(0) if i == 3 else F(1, 2)
        site = []
        for a, prob in enumerate((1-p, p)):
            site.append(((prob, 0, 0), (a*prob/2, prob/2, 0),
                         (a*prob/4, a*prob/2, prob/4)))
        sites.append(site)
    sites.append([((1, -4, 4),), ((0, 4, -4),)])
    return (1, 0, 0), sites, (1,)


def check(n=18, eps=F(1, 3)):
    init, sites, end = parabola(n)
    kernels, bound = compile_law(init, sites, end, eps)
    assert sum(p for (a, _), p in kernels[0][0].items() if a) == F(1, 2**401)
    assert all(not a for row in kernels[3] for a, _ in row)
    # Compare the final success marginal by separate forward sums.
    x = init
    mu = {0: F(1)}
    for site, rows in zip(sites[:-1], kernels[:-1], strict=True):
        x = tuple(map(sum, transpose([mv(A, x) for A in site])))
        new = {}
        for i, row in enumerate(rows):
            for (a, j), p in row.items():
                new[j] = new.get(j, F(0)) + mu[i]*p
        mu = new
    p = mv(sites[-1][1], x)[0]
    q = sum(mu[i]*row.get((1, 0), F(0)) for i, row in enumerate(kernels[-1]))
    assert abs(p-q) <= bound <= eps
    widths = [len(K) for K in kernels]
    assert widths[-1] < 2**(n-1)
    print(f"{n+1} sites, max {max(widths)} labels, final marginal gap {float(abs(p-q)):.8g}, TV <= {float(bound):.8g}")


def checks_small_rank():
    # Two latent coins, padded with a signed mode invisible to the end row.
    base = [((p, 0, 0), (0, 1-p, 0), (1, -1, -2))
            for p in (F(1, 3), F(2, 3))]
    kernels, bound = compile_law((F(1, 2), F(1, 2), 1), [base]*40, (1, 1, 0), F(1, 8))
    assert bound == 0 and max(map(len, kernels)) == 2
    # One site, deterministic and rank one.
    kernels, bound = compile_law((1,), [[((0,),), ((1,),)]], (1,), F(1))
    assert bound == 0 and kernels == [[{(1, 0): F(1)}]]


if __name__ == "__main__":
    checks_small_rank()
    check(36, F(1, 4))
    # A three-dimensional chart exercises the general direction enumerator.
    e = [tuple(F(i == j) for i in range(3)) for j in range(3)]
    points = [(F(0),)*3, *e, (F(1),)*3, (F(1, 2),)*3]
    ids = choose(points, F(1, 32))
    assert sorted(ids) == [0, 1, 2, 3, 4]
    # A simplex interior requires a full set of four vertices.
    assert len(mix((F(1, 4),)*3, points[:4], F(1, 32))) == 4
