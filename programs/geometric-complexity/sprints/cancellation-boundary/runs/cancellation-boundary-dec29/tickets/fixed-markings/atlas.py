"""Exact checks in one transposition copy of the fixed marking construction."""
from itertools import product

P, R = 11, 121
OPTIONS = tuple(range(1, R, P))


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True)) % R


def combine(a, cs):
    return tuple(dot(a, v) for v in zip(*cs, strict=True))


def sub(x, y):
    return tuple((a - b) % R for a, b in zip(x, y, strict=True))


def scale(a, x):
    return tuple(a * v % R for v in x)


def basis(n):
    return [tuple(int(i == j) for i in range(n)) for j in range(n)]


def inv(a):
    return pow(a, -1, R)


def deleted_maps(cs, targets, omit):
    """Rows of the linear map prescribed on the retained basis in W."""
    n = len(cs) - 1
    reduced = [list(c + y) for j, (c, y) in enumerate(zip(cs, targets, strict=True)) if j != omit]
    for j in range(n):
        i = next(i for i in range(j, n) if reduced[i][j] % P)
        reduced[j], reduced[i] = reduced[i], reduced[j]
        row = scale(inv(reduced[j][j]), reduced[j])
        reduced[j] = row
        for i in range(n):
            if i != j:
                reduced[i] = sub(reduced[i], scale(reduced[i][j], row))
    assert [row[:n] for row in reduced] == basis(n)
    return list(zip(*(row[n:] for row in reduced), strict=True))


def make(g, size, weights):
    m = g * (size-1)
    assert len(weights) == m and weights[-1] == 1 and m >= 2
    cols = basis(g + m - 1)[:g]
    rel = [0] * g
    for j, w in enumerate(weights):
        h, pos = divmod(j, size-1)
        sign = -1 if (size-1) % P == 0 and pos == 0 else 1
        v = [0] * (g + m - 1)
        v[h] = sign % R
        if j:
            v[g+j-1] = -inv(w) % R
        if j < m-1:
            v[g+j] = inv(w)
        cols.append(tuple(v))
        rel[h] = (rel[h] - w * sign) % R
    rel = tuple(rel) + weights
    assert all(x % P for x in rel) and not any(combine(rel, cols))
    return cols, rel


def ambient_map(g, f):
    """I+N-N* in coordinates E,T,T-dual. Extra orthogonal coordinates stay fixed."""
    n = len(f)
    r = n - g
    size = n + r
    pad = [0] * size
    perm = list(range(g)) + list(range(n, size)) + list(range(g, n))
    eye = basis(size)
    a = [sub(row + (0,) * r, eye[j]) for j, row in enumerate(f)] + [pad] * r
    assert all(v % P == 0 for row in a for v in row) and not any(map(any, a[:g]))
    mat = [tuple((eye[i][j] + a[i][j] - a[perm[j]][perm[i]]) % R
                 for j in range(size)) for i in range(size)]
    for i in range(size):
        dual = tuple(mat[i][j] for j in perm)
        for j in range(size):
            assert dot(dual, mat[j]) == int(perm[i] == j)
    assert [row[:n] for row in mat[:n]] == f and all(not any(row[:n]) for row in mat[n:])


def apply(matrix, x):
    return tuple(dot(row, x) for row in matrix)


def check_change(g, size, before, after, exhaustive):
    xs, a = make(g, size, before)
    ys, b = make(g, size, after)
    n = len(xs)
    assert before != after
    # The same permutation of alternatives across all charts.
    slots = []
    for i in range(n):
        for d in (OPTIONS if g <= i < n - 1 else (1,)):
            j = i - g
            def at(weights):
                if d == 1:
                    return weights
                return weights[:j] + ((weights[j] + d - 1) % R,) + weights[j+1:]
            x = make(g, size, at(before))[0][i]
            y = make(g, size, at(after))[0][i]
            assert not any(v % P for v in sub(x, y))
            slots.append((i, x, y))
    for i, x, y in slots:
        for j, z, w in slots:
            assert dot(x[:g], z[:g]) == dot(y[:g], w[:g])
    factors = [v * inv(u) % R for u, v in zip(a, b, strict=True)]
    q = deleted_maps(xs, [scale(s, y) for s, y in zip(factors, ys, strict=True)], 0)
    for i, x, y in slots:
        assert apply(q, x) == scale(factors[i], y)
    # Obstruction to gluing even though all named overlaps commute.
    stress = combine(a, ys)
    assert any(stress) and not any(scale(P, stress))
    for p in range(n):
        f = deleted_maps(xs, ys, p)
        if exhaustive:
            ambient_map(g, f)
        for i, x, y in slots:
            defect = sub(apply(f, x), y)
            assert defect == scale(-inv(a[p]) if i == p else 0, stress)
        # One genuine transition column recovers the entire ordered relation.
        kept = xs[:p] + xs[p+1:]
        to_coords = deleted_maps(xs, basis(n-1)[:p] + [()] + basis(n-1)[p:], p)
        column = apply(to_coords, xs[p])
        assert combine(column, kept) == xs[p]
        c = list(scale(-1, column))
        c.insert(p, 1)
        assert scale(inv(c[-1]), c) == a


if __name__ == "__main__":
    assert __debug__
    for g, size in [(2, 2), (3, 2), (2, 3), (1, 5), (1, 12)]:
        m = g * (size-1)
        start = (1,) * m
        profiles = set()
        if m <= 4:
            for prefix in product(OPTIONS, repeat=m-1):
                profiles.add(make(g, size, prefix + (1,))[1])
            assert len(profiles) == P**(m-1)
        # Exercise every displacement in small cases, all slots in larger ones.
        cases = product(OPTIONS, repeat=m-1) if m <= 3 else (
            tuple(OPTIONS[(j+2*i+1) % P] for i in range(m-1)) for j in range(4))
        total = 0
        for case in cases:
            other = case + (1,)
            if other != start:
                check_change(g, size, start, other, True)
                total += 1
        print("groups, width, enumerated relations, checked changes, deletion charts:",
              g, size, len(profiles) if profiles else "sample", total, total * g * size)
