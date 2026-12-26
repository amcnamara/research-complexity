"""Exact finite checks of the geometry in controls.md. Standard library only."""

from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import comb


def plane(x, a, b):
    result = frozenset((x, x ^ a, x ^ b, x ^ a ^ b))
    assert len(result) == 4
    return result


def project(x, d):
    return min(x, x ^ d)


def add_affine(totals, points, mass, *, minimal_dimension=2):
    """Add one uniform measure and verify its support is affine."""
    a = min(points)
    assert len(points) >= 2**minimal_dimension
    assert all((x ^ y ^ a) in points for x in points for y in points)
    for x in points:
        totals[x] += Fraction(mass, len(points))


def extend_core(planes):
    core = set().union(*planes)
    assert len(core) == 4 * len(planes)
    pairs = Counter(x ^ y for x, y in combinations(core, 2))
    assert max(pairs.values()) == 2
    assert sum(v == 2 for v in pairs.values()) == 3 * len(planes)
    assert sum(comb(v, 2) for v in pairs.values()) == 3 * len(planes)
    # Each pair collision is in a designated plane. No others are possible.
    cover = Counter()
    for face in planes:
        a = min(face)
        for y in core - face:
            span = face | {z ^ a ^ y for z in face}
            assert len(span & core) == 5
            add_affine(cover, span, 1, minimal_dimension=3)
    assert set(cover[x] for x in core) == {Fraction(5 * (len(planes) - 1), 8)}
    assert Fraction(sum(cover[x] for x in core), cover.total()) == Fraction(5, 8)
    return core


def check_geometry(k):
    # Use independent coordinate bits for representatives and translations.
    # This tests the incidence construction, not the small Fourier biases.
    u = set(range(8))
    reps = [1 << (3 + i) for i in range(3 * k)]
    aux = [{b ^ x for x in u} for b in reps]
    triples = [(i, k + j, 2 * k + (i + j) % k) for i in range(k) for j in range(k)]
    faces = []
    bad = {}
    for h, triple in enumerate(triples):
        a, b, c = (reps[i] for i in triple)
        f = plane(1 << (3 + len(reps) + h), a ^ b, a ^ c)
        faces.append(f)
        for v, w in combinations(triple, 2):
            (z,) = set(triple) - {v, w}
            d = reps[v] ^ reps[w]
            assert d not in bad
            bad[d] = (w, z, f)
    assert len(bad) == 3 * k**2
    core = extend_core(faces)
    support = core | set().union(*aux)
    assert len(support) == 4 * k**2 + 24 * k
    cases = Counter()
    directions = set(bad) | set(range(1, 8)) | {1 << 3}
    if k == 2:
        directions.update(x ^ y for x, y in combinations(support, 2))
    # A direction outside the support differences is injective there.
    for d in directions:
        def image(face):
            return {project(x, d) for x in face}

        out = Counter()
        units = [8] * len(aux)
        line = None
        if d in bad:
            w, z, line = bad[d]
            for x in u:
                flat = image(line) | image((reps[w] ^ x, reps[z] ^ x))
                assert len(flat) == 4
                add_affine(out, flat, 1)
            units[w] -= 2
            units[z] -= 2
        for f in faces:
            if f != line:
                add_affine(out, image(f), 4)
        for f, mass in zip(aux, units, strict=True):
            add_affine(out, image(f), mass)
        assert out == Counter(project(x, d) for x in support)
        cases["repaired" if d in bad else "direct"] += 1
    return len(support), dict(cases)


def six_points():
    triples = []
    for missing in combinations(range(8), 2):
        remaining = set(range(8)) - set(missing)
        flats = [set(c) for c in combinations(remaining, 4) if c[0] ^ c[1] ^ c[2] ^ c[3] == 0]
        assert len(flats) == 3
        assert all(len(x & y) == 2 for x, y in combinations(flats, 2))
        triples.append(flats)
    return len(triples)


def check_constants():
    m = 512
    k = 2 * m
    r = 4 * k**2 + 24 * k
    assert r <= 17 * m**2
    assert 8 * ((3 * k)**2 + (3 * k)**4) + 3 * (r**2 + r**4) < 2**(m - 400)
    assert (m + 1)**8 < 2 * m**8
    # exp(1) > 2, so 4 * 2^m * exp(-m^2/400) < 1/4.
    assert m**2 > 400 * (m + 4) and 2 * m > 400
    auxiliary = Fraction(24 * k, r)
    assert auxiliary == Fraction(3, m + 3)
    assert Fraction(1, 20) + auxiliary <= Fraction(1, 15)
    assert Fraction(3, 8) - auxiliary > Fraction(21, 100)
    assert 8 * (k**2 // 2 + 3 * k) == r


if __name__ == "__main__":
    check_constants()
    print("six-point sets:", six_points())
    for size in (2, 3, 4, 7):
        print("k, support size, directions:", size, *check_geometry(size))
