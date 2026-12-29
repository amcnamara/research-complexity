"""Exact algebra tests for one transposition in a path of labeled lifts."""
from itertools import combinations, product

MOD = 121
SETTINGS = (0, 11, 1)


def dot(u, v):
    return sum(a * b for a, b in zip(u, v, strict=True)) % MOD


def basis(n, i):
    return tuple(int(i == j) for j in range(n))


def columns(k, d):
    """The k-1 ordinary coordinates precede the three coordinates of t."""
    assert k >= 2
    result = []
    for i in range(k):
        c = [0] * (k + 2)
        if i:
            c[i - 1] = -(1 if i == k - 1 else 14)
        if i < k - 1:
            c[i] = 1 if i == 0 else 17
        else:
            c[-3:] = [d * a for a in (2, 6, 9)]
        result.append(tuple(a % MOD for a in c))
    return result


def scales(cs):
    lam = [1] * len(cs)
    for i in reversed(range(len(cs) - 1)):
        lam[i] = -lam[i + 1] * cs[i + 1][i] * pow(cs[i][i], -1, MOD) % MOD
    assert all(a % 11 for a in lam)
    return lam


def shear(k, w, missing, delta):
    t = (0,) * (k - 1) + (2, 6, 9)
    z = tuple(-delta * pow(a, -1, MOD) if i >= missing else 0
              for i, a in enumerate(w)) + (0, 0, 0)
    q = 61 * dot(z, z) % MOD
    assert dot(t, t) == dot(t, z) == 0

    def apply(x):
        s = dot(t, x)
        h = dot(z, x) - q * s
        return tuple((xi - s * zi + h * ti) % MOD
                     for xi, zi, ti in zip(x, z, t, strict=True))

    return apply


def image_type(cs):
    """Count cyclic factors of sizes 121 and 11 by independent row reduction."""
    def pivots(rows, mod):
        count = 0
        for j in range(len(rows[0]) if rows else 0):
            i = next((i for i, row in enumerate(rows) if row[j] % 11), None)
            if i is None:
                continue
            pivot = rows.pop(i)
            inv = pow(pivot[j], -1, mod)
            rows = [[(a - row[j] * inv * b) % mod for a, b in zip(row, pivot, strict=True)]
                    for row in rows]
            count += 1
        return count, rows

    units, residual = pivots(list(cs), MOD)
    assert all(x % 11 == 0 for row in residual for x in row)
    small, rest = pivots([[x // 11 for x in row] for row in residual], 11)
    assert not any(x for row in rest for x in row)
    return units, small


def gram(cs):
    return [[dot(c, v) for v in cs] for c in cs]


def check():
    assert __debug__
    sublists = isometries = 0
    for k in range(2, 12):
        blocks = {d: columns(k, d) for d in SETTINGS}
        lam = scales(blocks[0])
        w = [lam[i] * blocks[0][i][i] % MOD for i in range(k - 1)]
        eye = [basis(k + 2, i) for i in range(k + 2)]
        for d, cs in blocks.items():
            assert all(dot(c, c) == 1 for c in cs)
            assert gram(cs) == gram(blocks[0])
            assert tuple(dot(lam, row) for row in zip(*cs)) == (
                (0,) * (k - 1) + tuple(d * a % MOD for a in (2, 6, 9)))
            for size in range(k + 1):
                for sub in combinations(cs, size):
                    expected = (size, 0) if size < k or d == 1 else (k - 1, int(d == 11))
                    assert image_type(sub) == expected
                    sublists += 1
        assert all((a - b) % 11 == 0 for a, b in zip(*[blocks[d][-1] for d in (0, 11)]))
        for i, (d, e) in product(range(k), product(SETTINGS, repeat=2)):
            f = shear(k, w, i, e - d)
            g = shear(k, w, i, d - e)
            assert gram([f(v) for v in eye]) == gram(eye)
            assert all(g(f(v)) == v for v in eye)
            assert all(f(blocks[d][j]) == blocks[e][j] for j in range(k) if i != j)
            isometries += 1
    print(f"k=2..11, {sublists} subsets with settings, {isometries} proper-list isometries")


if __name__ == "__main__":
    check()
