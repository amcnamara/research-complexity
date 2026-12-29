"""Small synthetic controls only. Run with python3 -B padding.py."""
from collections import Counter
from fractions import Fraction


def rank(matrix):
    """Rational row elimination on the nonzero entries of a sparse matrix."""
    rows = {}
    for (i, j), v in matrix.items():
        if v:
            rows.setdefault(i, {})[j] = Fraction(v)
    pivots = {}
    for row in rows.values():
        while row:
            j = min(row)
            if j not in pivots:
                pivots[j] = row
                break
            p = pivots[j]
            a = row[j] / p[j]
            for k, v in p.items():
                value = row.get(k, 0) - a * v
                if value:
                    row[k] = value
                else:
                    row.pop(k, None)
    return len(pivots)


def difference(a, d):
    return {i: a[i] - d[i] for i in a.keys() | d.keys() if a[i] != d[i]}


def signature(a, d):
    net = difference(a, d)
    return a.total(), d.total(), sum(map(abs, net.values())), rank(net)


def observe(n, s, p):
    """Mutual edges only. Align both directions as (blue suffix, red suffix)."""
    assert p[0] == 0 and s[0] != 0 and p[s[0]] == 0
    h = 1 << (n - 1)
    a, d = Counter(), Counter()
    boundary = {}
    for i, j in enumerate(s):
        out = p[j] == i
        inc = s[p[i]] == i
        if inc != out:
            boundary[i] = int(inc) - int(out)
        if out and i < h <= j:
            a[i, j-h] += 1
        if out and j < h <= i:
            d[j, i-h] += 1
    assert rank(a) == a.total() and rank(d) == d.total()
    assert a.total() - d.total() == sum(v for i, v in boundary.items() if i >= h)
    return a, d, boundary


def base(n, edges):
    s, p = list(range(1 << n)), list(range(1 << n))
    for i, j in edges:
        s[i], p[j] = j, i
    return s, p


def pad(n, table, r, guarded):
    """Trailing r bits. In the guarded variant bit 0 selects the flip."""
    out = []
    for v in range(1 << (n + r)):
        i, z = divmod(v, 1 << r)
        flip = (z & 1) if guarded else z
        out.append(v ^ (1 << (n + r - 1)) if flip else table[i] << r)
    return out


def project(a, r):
    result = Counter()
    for (i, j), v in a.items():
        result[i >> r, j >> r] += v
    return result


def even_cycles(a, h):
    nxt = dict(a.keys())
    seen = set()
    count = 0
    for start in range(h):
        cur, path = start, {}
        while cur in nxt and cur not in seen:
            seen.add(cur)
            path[cur] = len(path)
            cur = nxt[cur]
        if cur in path and (len(path) - path[cur]) % 2 == 0:
            count += 1
    return count


def check(n, edges, colours):
    s, p = base(n, edges)
    a, d, boundary = observe(n, s, p)
    h = 1 << (n - 1)
    assert {i // h for i in boundary if i} == colours
    u, v, variation, rho = signature(a, d)
    for r in range(1, 5):
        for guarded in [False, True]:
            tables = [pad(n, t, r, guarded) for t in (s, p)]
            if not guarded:
                for t, target in zip((s, p), tables):
                    for j in range(r):
                        t = pad(n+j, t, 1, False)
                    assert t == target
            f, g = tables
            for i in range(2*h):
                assert (f[i << r], g[i << r]) == (s[i] << r, p[i] << r)
            # At the source every literal tag bit changes P's colour output.
            if not guarded:
                assert all(g[1 << j] >> (n+r-1) for j in range(r))
            x, y, ends = observe(n+r, f, g)
            assert ends == {i << r: sign for i, sign in boundary.items()}
            multiplicity = (1 << (r-1)) if guarded else (1 << r) - 1
            extra = h * multiplicity
            assert signature(x, y) == (u + extra, v + extra, variation, rho)
            assert difference(x, y) == {(i << r, j << r): value
                                         for (i, j), value in difference(a, d).items()}
            projected = project(x, r), project(y, r)
            assert difference(*projected) == difference(a, d)
            for w, orig in zip(projected, (a, d)):
                assert w == orig + Counter({(i, i): multiplicity for i in range(h)})
                lost = even_cycles(orig, h) if multiplicity == 1 else 0
                assert rank(w) == h - lost
    return u, v, variation, rho


if __name__ == "__main__":
    cases = [
        (1, [(0, 1)], {1}),
        (3, [(0, 1)], {0}),
        (3, [(0, 4), (5, 6)], {1}),
        (3, [(0, 1), (2, 4), (4, 2)], {0}),
        (3, [(0, 4), (1, 2)], {0, 1}),
        (3, [(0, 1), (2, 4)], {0, 1}),
        (3, [(0, 4), (1, 6), (6, 1), (2, 5), (5, 2)], {1}),
        (3, [(0, 1), (2, 3), (3, 6), (6, 7), (7, 2)], {0}),
    ]
    for n, edges, colours in cases:
        print(edges, check(n, edges, colours))
    # Collapsing multiplicities after projection destroys the red answer.
    s, p = base(1, [(0, 1)])
    a, d, _ = observe(2, pad(1, s, 1, False), pad(1, p, 1, False))
    assert project(a, 1).total() == 2 and project(d, 1).total() == 1
    assert set(project(a, 1)) == set(project(d, 1))
    print(f"{len(cases)*8} padding cases and projection checks passed")
