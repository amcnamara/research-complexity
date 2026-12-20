"""Rational positive-part compiler for unit-mass signed rational tables.

Imports the nearby fixed-rank compiler for exact linear algebra only.
"""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
from runpy import run_path

_parent = run_path(str(Path(__file__).with_name("i20-rank-search.py")))
dot, mv, transpose, det, solve, pivot_indices, mix = (
    _parent[name] for name in ("dot", "mv", "transpose", "det", "solve",
                               "pivot_indices", "mix"))


def basis(vectors):
    return [vectors[j] for j in pivot_indices(vectors)]


def reduced(initial, matrices, terminal):
    """Sufficient row coordinates with dimensions equal to ordinary cut ranks."""
    tests = [[terminal]]
    masses = [terminal]
    for site in reversed(matrices):
        tests.append(basis([mv(transpose(A), z) for A in site for z in tests[-1]]))
        masses.append(tuple(map(sum, transpose([mv(transpose(A), masses[-1]) for A in site]))))
    assert dot(masses[-1], initial) == 1
    tests.reverse()
    # The initial scalar is total mass; the last scalar is word weight.
    rows = [masses[-1]]
    cols = [initial]
    result = []
    for site, suffix in zip(matrices, tests[1:], strict=True):
        chart = transpose([mv(rows, c) for c in cols])
        images = [[mv(A, c) for c in cols] for A in site]
        pool = [c for group in images for c in group]
        axes = list(pivot_indices([mv(suffix, c) for c in pool]))
        cols = [pool[i] for i in axes]
        selected = list(pivot_indices([mv(cols, z) for z in suffix]))
        rows = [suffix[i] for i in selected]
        result.append([tuple(solve(transpose(chart), mv(group, z)) for z in rows)
                       for group in images])
    return result


def neg(v):
    return tuple(-x for x in v)


def polar_vertices(gens):
    """Vertices of {x: g.x <= 1 for all g in gens}."""
    b = len(gens[0])
    if b == 2:
        # Intersect consecutive supporting rows of the planar hull.
        order = sorted(set(gens))
        out = set()
        for seq in (order, order[::-1]):
            chain = []
            for p in seq:
                while len(chain) >= 2:
                    x, y = chain[-2]
                    u, v = chain[-1]
                    if (u-x)*(p[1]-y) > (v-y)*(p[0]-x):
                        break
                    chain.pop()
                chain.append(p)
            for a, c in zip(chain, chain[1:]):
                out.add(solve((a, c), (1, 1)))
        assert None not in out
        return sorted(out)
    out = set()
    for rows in combinations(gens, b):
        x = solve(rows, (1,)*b)
        if x and x not in out and all(dot(g, x) <= 1 for g in gens):
            out.add(x)
    assert out
    return sorted(out)


def approximate(pool, support, delta):
    """Inner symmetric list. pool spans and lies in the symmetric body."""
    b = len(pool[0])
    seed = max(combinations(pool, b), key=lambda s: abs(det(s)))
    assert det(seed)
    chosen = list(seed) + list(map(neg, seed))
    cache = {}
    while True:
        best = 1/(1-delta)
        add = None
        vertices = polar_vertices(chosen)
        for x in vertices:
            if x not in cache:
                v = support(x)
                cache[x] = dot(v, x), v
            value, v = cache[x]
            if value > best:
                best, add = value, v
        if add is None:
            return chosen, vertices
        chosen.extend([add, neg(add)])


def layer(site, rows, delta):
    images = [[mv(transpose(A), z) for z in rows] for A in site]
    def support(x):
        return tuple(map(sum, transpose([max(group, key=lambda z: dot(x, z))
                                         for group in images])))
    return approximate([v for group in images for v in group], support, delta)


def compile_signed(initial, matrices, terminal, eps):
    """Return initial distribution, stochastic kernels, and signed scaling G."""
    n = len(matrices)
    assert n >= 1 and 0 < eps <= 1
    sites = reduced(initial, matrices, terminal)
    delta = F(eps, 4*n)
    signs = [(F(1),), (F(-1),)]
    vertices = [signs]
    rows = signs
    for site in reversed(sites):
        rows, polar = layer(site, rows, delta)
        subset, _ = approximate(polar, lambda y: max(polar, key=lambda z: dot(y, z)), delta)
        vertices.append(subset)
    vertices.reverse()
    scale = (1-delta)**2
    G = max(r[0] for r in rows)/scale**n
    assert G >= 1
    # Initial unit ball is an interval. Pick its positive endpoint.
    root = max(range(len(vertices[0])), key=lambda i: vertices[0][i][0])
    assert vertices[0][root][0]*scale**n*G == 1
    raw = []
    for t, site in enumerate(sites):
        nxt = vertices[t+1]
        normals = polar_vertices(nxt)
        layer_rows = []
        for v in vertices[t]:
            row = {}
            for a, A in enumerate(site):
                target = tuple(scale*x for x in mv(A, v))
                mass, normal = max((dot(u, target), u) for u in normals)
                if not mass:
                    assert not any(target)
                    continue
                point = tuple(x/mass for x in target)
                face = [i for i, x in enumerate(nxt) if dot(x, normal) == 1]
                for k, p in mix(point, [nxt[i] for i in face], F(0)).items():
                    row[a, face[k]] = mass*p
            slack = 1-sum(row.values())
            assert slack >= 0
            if slack:
                for j in (0, nxt.index(neg(nxt[0]))):
                    row[0, j] = row.get((0, j), 0)+slack/2
            assert sum(row.values()) == 1 and min(row.values()) >= 0
            for a, A in enumerate(site):
                mean = tuple(sum(row.get((a, i), 0)*x[k] for i, x in enumerate(nxt))
                             for k in range(len(nxt[0])))
                assert mean == tuple(scale*x for x in mv(A, v))
            layer_rows.append(row)
        raw.append(layer_rows)
    # Local transformation; no path rejection and no final sign storage.
    future = [F(1), F(0)]
    result = []
    for site in reversed(raw):
        new = []
        weights = []
        for row in site:
            positive = {(a, j): p*future[j] for (a, j), p in row.items()
                        if p*future[j] > 0}
            g = sum(positive.values(), F(0))
            weights.append(g)
            new.append({key: p/g for key, p in positive.items()} if g else {(0, 0): F(1)})
        future = weights
        result.append(new)
    assert 2*G*future[root] == G+1
    return root, result[::-1], G


def score(n, eta, kappa):
    eta, kappa = F(eta), F(kappa)
    # Density 1 + (1-eta)s_1 + kappa*s_2/2 + ... + kappa*s_n/2^(n-1).
    # The first prefix s_1=-1 has total signed mass eta/2.
    sites = []
    for t in range(n):
        c = (1-eta if t == 0 else kappa/2**t)
        sites.append([((F(1, 2), 0), (s*c/2, F(1, 2))) for s in (-1, 1)])
    return (1, 0), sites, (1, 1)


def check_score(n, eta, kappa, eps):
    assert n >= 2 and eta < kappa / 2**(n-1) and 0 < kappa < 1
    root, kernels, G = compile_signed(*score(n, eta, kappa), eps)
    # Sign is determined by the first two letters. Negative mass occurs at --.
    mu = (kappa/2 - eta)/4
    assert 1+2*mu <= G <= (1+eps)*(1+2*mu)
    first = sum(p for (a, _), p in kernels[0][root].items() if a == 0)
    ref = (kappa/2+eta)/4/(1+mu)
    gap = 1-2*(1+mu)/(G+1)
    assert abs(first-ref) <= gap <= eps and first > 0
    assert all(sum(row.values()) == 1 for layer_rows in kernels for row in layer_rows)
    print(f"score: n={n}, zero prefix={eta == 0}, max labels={max(map(len, kernels))}, "
          f"mu={float(mu):.8g}, TV from positive part <= {float(gap):.8g}")


def check_product(n, eps):
    # Scalar signed product, exponentially large absolute mass.
    root, kernels, G = compile_signed((1,), [[((2,),), ((-1,),)]]*n, (1,), eps)
    assert 3**n <= G <= (1+eps)*3**n
    assert max(map(len, kernels)) == 2
    print(f"signed product: n={n}, variation=3^{n}, labels=2")


if __name__ == "__main__":
    check_score(14, F(0), F(1, 8), F(1, 8))
    check_score(9, F(1, 2**200), F(1, 8), F(1, 20))
    check_product(64, F(1, 10))
