"""Finite checks of the supplied wall certificates. No target support queries."""

from itertools import combinations, permutations, product


def basis(word):
    return word + tuple(a*b for a, b in combinations(word, 2))


def verify(extra):
    d = 2 + extra
    square = tuple(product((0, 1), repeat=2))
    words = tuple(product((0, 1), repeat=d))
    p = {z: basis(z) for z in words}
    rows = 0
    walls = 0
    for top, other, bottom, spare in permutations(square):
        if top[0] == other[0]:
            continue
        diag = tuple(1-x for x in spare)
        for suffix in product(product((0, 1), repeat=extra), repeat=3):
            i, k, j = (corner + u for corner, u in zip(
                (top, other, bottom), suffix, strict=True))
            raw = {}
            for tail in product((0, 1), repeat=extra):
                a = {z[:2]: sign*sum(x != y for x, y in zip(tail, z[2:], strict=True))
                     for z, sign in ((i, -1), (k, -1), (j, 1))}
                a[spare] = sum(a.values()) - 2*a[diag]
                for c, h in ((top, 0), (other, 0), (bottom, -14), (spare, -7)):
                    raw[c+tail] = h + a[c]
            assert raw[i] == raw[k] == 0 and raw[j] == -14
            assert all(-14 < raw[z] < 0 for z in words if z not in (i, k, j))
            base = raw[(0,)*d]
            one = [raw[tuple(int(r == a) for r in range(d))]-base for a in range(d)]
            coeff = one + [raw[tuple(int(r in (a, b)) for r in range(d))]
                           - base - one[a] - one[b] for a, b in combinations(range(d), 2)]
            assert sum(t*t for t in coeff) < 34**2
            for z in words:
                assert base + sum(t*u for t, u in zip(coeff, p[z], strict=True)) == raw[z]
            walls += 1
            for a in range(len(coeff)):
                scalar = (p[i][a]-p[k][a]) * (i[0]-k[0])
                for sign in (1, -1):
                    score = {z: 2*raw[z] + sign*(p[z][a]-scalar*z[0]) for z in words}
                    assert score[i] == score[k]
                    assert all(score[j] <= score[z] <= score[i] for z in words)
                    rows += len(words)
    return walls, rows


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions must be enabled.")
    for extra in range(3):
        print("bits, walls, signed comparisons", extra+2, *verify(extra))
