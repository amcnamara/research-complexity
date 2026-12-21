"""Exact action-dependent kernels. Two input coordinates and scalar terminal in these controls."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from runpy import run_path

HERE = Path(__file__).resolve().parent
repair = run_path(str(HERE.parent / "information-dec20" / "i20-rank-repair.py"))
approximate, dot, mv, neg, transpose, polar_vertices, mix, det = (
    repair[name] for name in
    ("approximate", "dot", "mv", "neg", "transpose", "polar_vertices", "mix", "det"))


def scale(x, t):
    return tuple(v*t for v in x)


def row(v, action, labels, factor):
    """One joint distribution on observation and next label, for this action."""
    weights = {}
    normals = polar_vertices(labels)
    for y, mat in enumerate(action):
        target = scale(mv(mat, v), factor)
        mass, normal = max((dot(u, target), u) for u in normals)
        if not mass:
            assert not any(target)
            continue
        face = [i for i, label in enumerate(labels) if dot(label, normal) == 1]
        parts = mix(scale(target, 1/mass), [labels[i] for i in face], F(0))
        for i, p in parts.items():
            weights[y, face[i]] = p*mass
    slack = 1-sum(weights.values(), F(0))
    assert slack >= 0
    for i in (0, labels.index(neg(labels[0]))):
        weights[0, i] = weights.get((0, i), 0)+slack/2
    assert sum(weights.values()) == 1 and min(weights.values()) >= 0
    for y, mat in enumerate(action):
        means = tuple(sum(weights.get((y, i), 0)*label[j] for i, label in enumerate(labels))
                      for j in range(len(labels[0])))
        assert means == scale(mv(mat, v), factor)
    return weights


def compile_controlled(x, sites, tol):
    steps = len(sites)
    delta = tol/(16*steps)
    factor = (1-delta)**2
    signs = [(F(1),), (F(-1),)]
    axes = [signs]
    rows = signs
    for site in reversed(sites):
        images = [[[mv(transpose(mat), h) for h in rows] for mat in act] for act in site]
        pool = sorted({v for act in images for group in act for v in group})

        def best(vectors, z):
            return max(vectors, key=lambda u: dot(u, z))

        def support(z):
            return best([tuple(map(sum, transpose([best(group, z) for group in act])))
                         for act in images], z)
        # The examples use full dimension at every nonterminal layer.
        rows, polar = approximate(pool, support, delta)
        primal, _ = approximate(polar, lambda z: best(polar, z), delta)
        axes.append(primal)
    axes.reverse()
    cost = max(dot(h, x) for h in rows)
    assert cost > 0
    axes[0] = [scale(x, 1/cost)]
    kernels = []
    for i, site in enumerate(sites):
        kernels.append([[row(v, act, axes[i+1], factor) for act in site] for v in axes[i]])
    return cost/factor**steps, kernels


def value(sites, i, v):
    if i == len(sites):
        return abs(v[0])
    return max(sum(value(sites, i+1, mv(mat, v)) for mat in act) for act in sites[i])


def test(sites, tol):
    x = (F(1), F(0))
    g, kernels = compile_controlled(x, sites, tol)
    absolute = value(sites, 0, x)
    assert absolute <= g <= absolute/(1-tol/8)
    leaves = 0

    def visit(i, z, weights, target):
        nonlocal leaves
        if i == len(sites):
            leaves += 1
            assert g*(weights[0]-weights[1]) == z[0]
            assert g*sum(weights) >= abs(z[0])
            return abs(z[0]-target), abs(sum(weights)-target)/2
        metrics = []
        for a, action in enumerate(sites[i]):
            err = tv = F(0)
            for y, mat in enumerate(action):
                nxt = [F(0)]*(2 if i+1 == len(sites) else len(kernels[i+1]))
                for old, mass in enumerate(weights):
                    for (out, j), p in kernels[i][old][a].items():
                        if out == y:
                            nxt[j] += mass*p
                e, t = visit(i+1, mv(mat, z), nxt, target*y)
                err += e
                tv += t
            metrics.append((err, tv))
        return tuple(map(max, transpose(metrics)))

    # Maxima may use different feedback policies for the two objectives.
    err, tv = visit(0, x, [F(1)], F(1))
    assert tv <= tol/8+2*err
    return leaves, sum(len(k)*2 for k in kernels), err, tv


def runs(n, eps):
    # Outcomes 0 and 1. The clean comparator always emits 1.
    # A prefix ending in its first zero has zero mass but signed descendants.
    matrices = [[((F(0), b), (eps, F(0))), ((F(1), -b), (F(0), F(0)))]
                for b in (F(0), F(1))]
    terminal = [[(mat[0],) for mat in act] for act in matrices]
    x = (F(1), F(0))
    u = mv(matrices[1][0], x)
    assert u[0] == 0 and [mv(mat, u)[0] for mat in terminal[1]] == [eps, -eps]
    assert [mv(mat, u)[0] for mat in terminal[0]] == [0, 0]
    return [matrices]*(n-1)+[terminal]


def delay(h):
    # Only the final observation can be one. Anti-triangular Hankel minor.
    mat = [[int(i+j+1 == h) if i+j+1 <= h else 0 for j in range(h)]
           for i in range(h)]
    assert all(mat[i][h-1-i] == 1 for i in range(h))
    assert abs(det(mat)) == 1


def feedback(n, eta):
    # State (mass, hidden column). The hidden column stores the latest bit
    # until the first wrong action. Each update preserves summed mass.
    maps = [[((F(1, 2), eta*(2*y-1)*(1-a), eta*(2*y-1)*a),
              (0, (1-y)*(1-a), (1-y)*a), (0, y*(1-a), y*a))
             for y in [0, 1]] for a in [0, 1]]
    basis = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    assert all(tuple(map(sum, transpose([m[0] for m in act]))) == basis[0] for act in maps)
    for actions in product([0, 1], repeat=n):
        for start in basis:
            states = [start]
            for a in actions:
                states = [mv(m, x) for x in states for m in maps[a]]
            assert sum(abs(z) for x in states for z in x) <= 2+2*n*eta
    states = [(1, 1, 0)]
    for _ in range(n):
        states = [mv(m, x) for x in states for m in maps[int(x[2])]]
    assert sum(z[0] for z in states) == 1
    assert sum(abs(z[0]-F(1, 2**n)) for z in states) >= eta*2**n
    return 3*2**n


if __name__ == "__main__":
    cells = rows = 0
    for n, b in product([2, 3, 5], [6, 20, 192]):
        c, p, e, tv = test(runs(n, F(1, 2**b)), F(1, 8))
        cells += c
        rows += p
        assert e > 0 and tv < F(1, 4)
    for n in range(1, 8):
        delay(n)
    cases = sum(feedback(n, F(1, 8)) for n in range(1, 7))
    print(f"{cases} open-loop column tests and 6 feedback controls")
    print(f"{cells} action-output leaves, {rows} exact stochastic rows, 7 clock minors")
