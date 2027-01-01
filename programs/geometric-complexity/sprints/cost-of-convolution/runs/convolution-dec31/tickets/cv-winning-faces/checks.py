"""Exact identity checks for projection.md and rows.md. Run python3 -B checks.py."""

from itertools import combinations, product
from math import comb


def signs(n):
    return tuple(product((-1, 1), repeat=n))


def frames():
    distances = entries = interiors = 0
    for n in range(2, 8):
        words = signs(n)
        pairs = tuple(combinations(range(n + 1), 2))
        vectors = {
            x: tuple(s[i] * s[j] for i, j in pairs)
            for x in words for s in [(1,) + x]
        }
        for x, y in product(words, repeat=2):
            d = sum(a != b for a, b in zip(x, y))
            assert sum((a - b)**2 for a, b in zip(vectors[x], vectors[y])) == 4*d*(n+1-d)
            distances += 1
        for i, j in product(range(len(pairs)), repeat=2):
            assert sum(v[i] * v[j] for v in vectors.values()) == (i == j) * 2**n
            entries += 1

        # A different isotropic family, all signs in n dimensions, with only
        # the two constant signs retained. The quotient reads the sum. Use
        # mixtures with both weights positive for every nonconstant input.
        total = 0
        for x in words:
            k = x.count(1)
            z_scaled = 2*k - n  # n times each coordinate of the retained mixture
            diff = [n*a - z_scaled for a in x]
            assert sum(diff) == 0
            b = int(0 < k < n)
            assert 4*b <= 4*k and 4*b <= 4*(n-k)
            assert n*n*b <= sum(a*a for a in diff)
            total += sum(a*a for a in diff)
            interiors += b
        assert total == 2**n * n*n * (n-1)
    print("signed distances", distances, "second moments", entries, "strict mixtures", interiors)


def chains():
    identities = orthants = 0
    for m in range(3, 8):
        labels = set(range(m))
        sets = [set(i for i, s in enumerate(x) if s > 0) for x in signs(m)]
        # Two prescribed outside settings. The position of each bit is
        # affine in the outside switch, hence pair coefficients are fixed.
        for ordering in (tuple(range(m)), tuple(reversed(range(m)))):
            def g(a):
                return sum(2*ordering[i] + 1 for i in a) - len(a)**2

            for a in sets:
                assert g(a) >= 0
                assert (g(a) == 0) == (a == {i for i in labels if ordering[i] < len(a)})
            for a, b in product(sets, repeat=2):
                assert g(a) + g(b) - g(a | b) - g(a & b) == 2*len(a-b)*len(b-a)
                if g(a) == g(b) == 0:
                    assert a <= b or b <= a
                identities += 1

        # Ordinary losing inputs in the first order. Include a fixed outside
        # switch and the sign anchor. Permit every word off this subcube.
        fixed = (1, -1, 1, -1)
        for free in signs(m-2):
            x = fixed + free
            for y in signs(m+1):
                y = (1,) + y
                if y[:4] == fixed:
                    continue
                for j in range(4, len(x)):
                    gap = sum(fixed[i]*(x[i]*x[j] - y[i]*y[j]) for i in range(4))
                    assert gap*x[j] >= 2
                orthants += 1

    tested = 0
    for k in (9, 12):
        # A fixed counted set of size k/3. Three of its bits are on.
        for free in product((0, 1), repeat=k-3):
            hits = sum(((1, 1, 1) + free)[:k//3])
            assert (hits - 1)*(hits - 2) > 0
            tested += 1
    for n in (256, 512, 1024, 2048, 4096):
        m = n//16
        balls = 2*(m+1)*sum(comb(n, i) for i in range(n//512 + 1))
        assert 2*balls < 2**m
    print("chain identities", identities, "off-subcube tests", orthants,
          "second-part losses", tested, "two-tail sizes", 5)


def box_slacks(t, z):
    return (t, 2-t) + tuple(b + s*a for a in z for b in (2+t, 3) for s in (-1, 1))


def boxes():
    columns = rays = losing = 0
    for h in range(1, 8):
        center = box_slacks(0, (0,)*h)
        assert center[0] == 0 and all(a > 0 for a in center[1:])
        assert len(center) + 2*h + 2 == 6*h + 4
        for t, e, q in product((0, 1), signs(h), signs(h)):
            z = tuple((1+t)*a + b for a, b in zip(e, q))
            slacks = box_slacks(t, z)
            assert slacks[0] == t and all(a >= 0 for a in slacks)
            z0 = tuple(a - t*b for a, b in zip(z, q))
            assert all(a >= 0 for a in box_slacks(0, z0))
            assert all(a >= 0 for a in box_slacks(t+1, z))  # losing negative translate
            columns += 1
            losing += 1
            if t and e == q:
                assert any(a < 0 for a in box_slacks(0, z))
                # Every feasible horizontal residual has e_i * w_i >= 1.
                # The unit-height cone gives the reverse inequality.
                assert all(a*b - 2 == 1 for a, b in zip(e, z))
                assert all(a - b == 2*b for a, b in zip(z, e))
                rays += 1
    print("box winning columns", columns, "losing translates", losing, "forced rays", rays)


def binary():
    columns = grid = 0
    for h in range(1, 4):
        assert 4*h + (2+5*h) == 9*h + 2
        for t in (0, 1):
            corners = [(0, 0), (0, 1), (1, 0)] + ([(1, 1)] if t else [])
            for x in product(corners, repeat=h):
                for q in product(tuple(product((0, 1), repeat=2)), repeat=h):
                    for (a, b), (c, d) in zip(x, q):
                        assert a+c <= 2 and b+d <= 2 and a+b+c+d <= 3+t
                    columns += 1
    # Fixed quarter grid in a single pair, in scaled integer units.
    for t, a, b in product(range(5), range(9), range(9)):
        if a+b > 12+t:
            continue
        c, d = max(0, a-4), max(0, b-4)
        assert 0 <= a-c <= 4 and 0 <= b-d <= 4
        assert c <= 4 and d <= 4 and c+d <= 4+t
        grid += 1
    for b, c in product(range(-4, 5), repeat=2):
        inc = min(max(0, b), max(0, c))
        dec = min(max(0, -b), max(0, -c))
        assert max(0, b) + max(0, c) - max(0, b, c) == inc
        assert (inc + dec == 0) == (b*c <= 0)
    print("binary columns", columns, "scaled section points", grid, "support identities", 81)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    frames()
    chains()
    boxes()
    binary()
