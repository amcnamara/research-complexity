"""Two-path test over Z/121. No topology or optimization code."""
from collections import Counter
from itertools import combinations_with_replacement, product

from switch import MOD, basis, columns, dot, gram, image_type, scales, shear

UNITS = range(1, MOD, 11)


def check_rows():
    # Enumerate cyclic row modules up to multiplication by a unit.
    reps = {(0, 0)}
    space = list(product(range(MOD), repeat=2))
    for row in space[1:]:
        scale = 1 if any(a % 11 for a in row) else 11
        pivot = next(a // scale for a in row if a // scale % 11)
        reps.add(tuple(a * pow(pivot, -1, MOD // scale) % MOD for a in row))
    assert len(reps) == 145
    kernels = [frozenset(i for i, (a, b) in enumerate(space) if (a * x + b * y) % MOD == 0)
               for x, y in reps]
    counts = Counter(map(len, {a & b for a, b in combinations_with_replacement(kernels, 2)}))
    assert counts == {1: 1, 11: 12, 121: 133, 1331: 12, 14641: 1}
    print("Two terminal equations:", len(reps) - 1, "nonzero rows up to units,",
          sum(counts.values()), "distinct kernels")


def dilate(v, s):
    """Act on the final triple. Multiply t by s and its dual by 1/s."""
    t = (2, 6, 9)
    w = (61, 0, 0)
    p = tuple((a - 61 * dot(w, w) * b) % MOD for a, b in zip(w, t, strict=True))
    assert dot(t, p) == 1 and dot(p, p) == 0
    x = v[-3:]
    h, j = (s - 1) * dot(p, x), (pow(s, -1, MOD) - 1) * dot(t, x)
    return v[:-3] + tuple((a + h * b + j * c) % MOD for a, b, c in zip(x, t, p, strict=True))


def combine(left, right, u):
    return ([c[:-3] + (0,) * (right-1) + c[-3:] for c in columns(left, -u)]
            + [(0,) * (left-1) + c for c in columns(right, 1)])


def isometry(left, right, u, v, missing):
    first = missing < left
    k = left if first else right
    s = 1 if first else v * pow(u, -1, MOD) % MOD
    cs = columns(k, 0)
    w = [a * c[i] % MOD for i, (a, c) in enumerate(zip(scales(cs)[:-1], cs[:-1], strict=True))]
    f = shear(k, w, missing if first else missing - left, u - v if first else 1 - s)

    def apply(x):
        x = dilate(x, s)
        if first:
            y = f(x[:left-1] + x[-3:])
            return y[:-3] + x[left-1:-3] + y[-3:]
        return x[:left-1] + f(x[left-1:])

    return apply


def check_slope(left, right):
    k = left + right
    eye = [basis(k + 1, i) for i in range(k + 1)]
    cs = {u: combine(left, right, u) for u in UNITS}
    for u in UNITS:
        assert gram(cs[u]) == gram(cs[1])
        assert all((a - b) % 11 == 0 for c, d in zip(cs[u], cs[1], strict=True)
                   for a, b in zip(c, d, strict=True))
        for mask in range(1 << k):
            sub = [c for j, c in enumerate(cs[u]) if (mask >> j) & 1]
            assert image_type(sub) == (min(len(sub), k - 1), 0)

    # Choose independently among all four nonzero lifts at every mark.
    # Check which assignments pass the ordinary coordinates, then keep
    # precisely those for the full slope tests on the terminal triple.
    lam = scales(columns(left, 0)) + scales(columns(right, 0))
    signs = ((1, 0), (-1, 0), (0, 1), (0, -1))
    ordinary = list(zip(*cs[1]))[:-3]
    surviving = []
    for choices in product(signs, repeat=k):
        if all(dot(row, tuple(a * c[j] for a, c in zip(lam, choices, strict=True))) == 0
               for j in (0, 1) for row in ordinary):
            surviving.append(choices)
    assert len(surviving) == 16
    # A single unpaired map preserves all cyclic subgroups at once.
    assert [x for x in range(MOD) if x*x % MOD == 1] == [1, 120]
    for u, v in product(UNITS, repeat=2):
        s = v * pow(u, -1, MOD) % MOD
        assert (s*s % MOD == 1) == (u == v)
        for i, c in enumerate(cs[u]):
            mapped = c[:left-1] + tuple(s * x % MOD for x in c[left-1:])
            assert mapped == tuple((1 if i < left else s) * x % MOD for x in cs[v][i])
        for i in range(k):
            f = isometry(left, right, u, v, i)
            assert gram([f(x) for x in eye]) == gram(eye)
            assert all(f(c) == cs[v][j] for j, c in enumerate(cs[u]) if j != i)
        coeffs = lam[:left] + [a * v % MOD for a in lam[left:]]
        # Multiplying the second arm by v does not change its ordinary zeros.
        hits = 0
        for choices in surviving:
            if all(dot(row, tuple(q * c[j] for q, c in zip(coeffs, choices, strict=True)))
                   == 0 for j in (0, 1) for row in zip(*cs[u])):
                hits += 1
        assert hits == (4 if u == v else 0)
    print(f"{left}+{right} labels: 11 slopes, {121*k} omission isometries, all slope comparisons")


if __name__ == "__main__":
    assert __debug__
    check_rows()
    for sizes in ((2, 2), (3, 3), (3, 5)):
        check_slope(*sizes)
