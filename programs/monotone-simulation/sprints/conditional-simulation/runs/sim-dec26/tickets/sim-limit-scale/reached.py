"""Small exact decision trees on prefix promises and outside them."""
from fractions import Fraction as F
from functools import cache
from itertools import product

N = 4
words = tuple(product((0, 1), repeat=N))


def tilt(x, e):
    return x[:e]+(1-x[e],)+x[e+1:]


def table(P, G, p):
    wt = {x: p**sum(x)*(1-p)**(N-sum(x)) for x in words}
    T = {x: (P(x), G(x, P(x))) for x in words}
    # A bounded signed response can use the entire completion.
    Y = {x: (-1)**(sum(x)+P(x)+sum(T[x][1])) for x in words}

    @cache
    def solve(fibre, t, kind):
        # A nonempty tuple of completions. Only this tuple is promised.
        vals = {G(x, t) for x in fibre}
        if len(vals) == 1:
            return 0, next(iter(vals))
        choices = []
        for e in range(N):
            a = tuple(x for x in fibre if not x[e])
            b = tuple(x for x in fibre if x[e])
            if not a or not b:
                continue
            left, A = solve(a, t, kind)
            right, B = solve(b, t, kind)
            price = (1+max(left, right) if kind == "depth"
                     else sum(wt[x] for x in fibre)+left+right)
            choices.append((price, (e, A, B)))
        return min(choices)

    def walk(tree, x, cap=N):
        path = []
        while len(tree) == 3 and len(path) < cap:
            e, low, high = tree
            path.append(e)
            tree = high if x[e] else low
        return path, tree

    counts = [0]*6
    for rho in product((-1, 0, 1), repeat=N):
        live = [i for i, v in enumerate(rho) if v < 0]
        cube = tuple(x for x in words if all(v < 0 or x[i] == v for i, v in enumerate(rho)))
        mass = sum(wt[x] for x in cube)
        dist = {x: wt[x]/mass for x in cube}
        lo, hi = P(cube[0]), P(cube[-1])
        K = hi-lo+1
        support = sorted(set(map(P, cube)))
        # Full-cube, minimum-depth canonical surrogate. Every supplied
        # suffix can be asked even when its prefix is impossible.
        depth = {t: solve(cube, t, "depth") for t in range(lo, hi+1)}
        H = max(v[0] for v in depth.values())
        trees = {}
        for t in support:
            fibre = tuple(x for x in cube if P(x) == t)
            local, trees[t] = solve(fibre, t, "mean")
            # Force the answer on every completion, pay only on the fibre.
            # Here just use the full-cube tree for a feasible comparison.
            parent = sum(wt[x]*len(walk(depth[t][1], x)[0]) for x in fibre)
            assert local <= parent
            counts[1] += local < parent
        J = Z = Z2 = score = slope = 0
        marks = {}
        for x in cube:
            t = P(x)
            full, out = walk(trees[t], x)
            assert out == G(x, t)
            length = min(H, len(full))
            # Also stress every earlier cutoff, including zero.
            for stop in range(length+1):
                a, v = walk(trees[t], x, stop)
                if len(v) == 3:
                    b, v = walk(depth[t][1], x)
                    counts[2] += 1
                    counts[3] += len(set(a) & set(b))
                    a += [e for e in b if e not in a]
                assert v == out and len(a) == len(set(a)) <= stop+H
            # At cutoff H the path is either finished or restarted.
            assert len(a) <= 2*min(len(full), H)
            z = sum(x[e]-p for e in a)
            J += dist[x]*len(a)
            Z += dist[x]*abs(z)
            Z2 += dist[x]*z*z
            U = {e for e in live if P(tilt(x, e)) != t}
            marks[x] = U.union(a)
            score += dist[x]*Y[x]*sum(x[e]-p for e in marks[x])
        assert Z*Z <= 8*K*J
        counts[0] += 1
        counts[4] += Z2 > p*(1-p)*J
        for x in cube:
            for e in live:
                y = tilt(x, e)
                assert (e in marks[x]) == (e in marks[y])
                assert T[x] == T[y] or e in marks[x]
                if e in marks[x]:
                    slope += dist[x]*(2*x[e]-1)*(Y[x]-Y[y])
                counts[5] += 1
        assert p*(1-p)*slope == score
    return counts


def run():
    cases = [
        lambda x: 0,
        lambda x: x[0]+x[1],
        lambda x: 2*x[0]+x[1],
        lambda x: sum(x[:3]),
        lambda x: sum(a*b for a, b in zip(x, x[1:])),
    ]
    # Each guard below is positive, with no dependence or decreasing
    # dependence on t. All are implementable using the prefix complements.
    tests = [
        lambda x, t: (x[0],),
        lambda x, t: (int(sum(x) > t),),
        lambda x, t: ((x[0] or x[1]) and (x[2] or x[3]),),
        lambda x, t: (int(x[0]+x[2]+x[3] > t), x[1] and x[2]),
    ]
    totals = [0]*6
    for P, G, p in product(cases, tests, (F(1, 8), F(5, 32), F(1, 4), F(1, 2))):
        totals = [a+b for a, b in zip(totals, table(P, G, p))]
    assert min(totals) > 0
    print("subcubes, promised savings, restart probes, reused, variance failures, toggles", *totals)


if __name__ == "__main__":
    run()
