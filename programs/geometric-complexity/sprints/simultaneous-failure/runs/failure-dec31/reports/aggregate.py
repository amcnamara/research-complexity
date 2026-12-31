"""Finite stress tests for the aggregate rank obstruction. No optimization."""
from fractions import Fraction
from itertools import combinations, product


def rank(rows):
    pivots = {}
    for row in rows:
        r = list(map(Fraction, row))
        for k in range(len(r)):
            if not r[k]:
                continue
            if k not in pivots:
                pivots[k] = [x / r[k] for x in r]
                break
            r = [x - r[k] * y for x, y in zip(r, pivots[k])]
    return len(pivots)


def bits(n):
    return list(product((0, 1), repeat=n))


def features(x):
    return tuple(x) + tuple(a * b for a, b in combinations(x, 2))


def loss(a, b):
    t = sum(i * j for i, j in zip(a, b))
    return (t - 1) * (t - 2)


def tables(n):
    words = bits(n)
    v = {b: features(b) for b in words}
    signs = [-2] * n + [2] * (len(v[words[0]]) - n)
    d = len(signs)
    ref = words[1]
    mixed = []
    count = 0
    for a in words[1:]:
        mixed.append([loss(a, b) - loss(ref, b) for b in words])
        for z in words:
            diff = [abs(i-j) for i, j in zip(v[a], v[z])]
            reserve = [4*n*abs((n+1)*x-sum(a)) for x in a]
            budget = sum(r*f for r, f in zip(reserve, diff))
            reduced = [(r-4*n)*f for r, f in zip(reserve, diff)]
            reduced += [4*(diff[i]+diff[j]-diff[k])
                        for k, (i, j) in enumerate(combinations(range(n), 2), n)]
            assert min(reduced) >= 0
            assert sum(reduced)+4*sum(diff) == budget
            for b in words:
                comp = [f*(4+(2*x-1)*s*y)
                        for x, s, y, f in zip(v[a], signs, v[b], diff)]
                assert all((c >= 2) == bool(f) and c >= 0
                           for c, f in zip(comp, diff))
                assert loss(z, b)+sum(comp)+sum(reduced) == loss(a, b)+budget
                if a == z:
                    assert not any(comp + reduced)
                count += 1
    assert rank(mixed) == d
    for a in words[1:]:
        f = [v[b] for b in words if loss(a, b) == 0]
        dim = rank([[x-y for x, y in zip(w, f[0])] for w in f])
        assert dim == (d - 1 if sum(a) >= 2 else d - n)
    return count


def check_rays():
    n = 3
    pairs = list(combinations(range(n), 2))
    passed = 0
    for raw in product(range(-2, 3), repeat=6):
        if not any(raw):
            continue
        u = raw[:n]
        fire = any(x < 0 for x in u)
        for e, (i, j) in zip(raw[n:], pairs):
            fire |= bool(u[i] and u[j] and u[i] != u[j])
            fire |= bool(e and (e + u[i] or e + u[j]))
            fire |= bool(u[i] and u[j] and e + u[i])
        good = max(u) > 0 and all(x in (0, max(u)) for x in u)
        good &= all(e == (-u[i] if u[j] else 0)
                    for e, (i, j) in zip(raw[n:], pairs))
        assert (not fire) == good
        passed += 1
    return passed


def tilted():
    # A graph over seven singles, supported on the ten pairs of the first five.
    n, h = 7, 5
    edges = list(combinations(range(n), 2))
    ix = [k for k, (_, j) in enumerate(edges) if j < h]
    words = bits(n)
    v = {b: features(b) for b in words}
    scale = 10000
    extra = [[int(k == ix[i]) - int(k == ix[-1]) for k in range(len(edges))]
             for i in range(n)]
    assert rank(extra) == n and all(sum(row) == 0 for row in extra)
    projected = {b: [scale*y-sum(b[i]*extra[i][k] for i in range(n))
                     for k, y in enumerate(v[b][n:])] for b in words}
    for b in words:
        if sum(b) >= 2:
            c = [2*y-1 for y in v[b][n:]]
        else:
            c = [-8]*len(edges)
            for i in range(n):
                c[ix[i]] += 1-2*b[i]
        for w in words:
            if w != b:
                assert sum(s*(x-y) for s, x, y in zip(c, projected[b], projected[w])) > 0
    for a in words[1:]:
        r = sum(a)
        values = [scale*a[i]-sum(x*y for x, y in zip(extra[i], v[a][n:]))
                  for i in range(n)]
        for x, z in zip(a, values):
            w = (n+1)*z-sum(values)
            assert (2*x-1)*2*w > scale and abs(w-scale*((n+1)*x-r)) < scale
        if r == 1:
            i = a.index(1)
            differences = [list(v[b]) for b in words if b[i]]
            base = differences[0]
            dirs = [[x-y for x, y in zip(point, base)] for point in differences]
            for j in range(n):
                if i != j:
                    dirs.append([scale*int(j == k) for k in range(n)] + extra[j])
            assert rank(dirs) == len(base)-1
    return len(words)*(len(words)-1)


if __name__ == "__main__":
    print("Three-index slack identities", sum(tables(n) for n in (3, 4, 5)))
    print("Ray tests", check_rays())
    print("Strict projected word comparisons", tilted())
