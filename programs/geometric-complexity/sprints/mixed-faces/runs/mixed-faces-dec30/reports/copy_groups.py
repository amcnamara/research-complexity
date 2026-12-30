"""Exact controls for copying left bits using complementary right bits."""
from fractions import Fraction
from itertools import combinations_with_replacement, product
from random import Random


def rank(columns):
    basis = {}
    for column in columns:
        v = list(map(Fraction, column))
        for i in range(len(v)):
            if v[i] == 0:
                continue
            if i not in basis:
                basis[i] = [x / v[i] for x in v]
                break
            v = [x - v[i] * y for x, y in zip(v, basis[i])]
    return len(basis)


def columns(groups, tags):
    return [tuple(x * y for x in group for y in word) for group in groups for word in tags]


def mixtures():
    # k=2 labels, r=2 retained bits per bank. Each row group straddles the two halves.
    tags = [(1, 0, 1, 1, 0, 0), (0, 1, 1, 0, 1, 0)]
    atoms = []
    for j, v in product(range(2), product(range(2), repeat=4)):
        x = (1, *v) * 2
        y = tuple(1-t for t in v) + tags[j]
        atoms.append((j, x, y))
    for j in range(2):
        projected = {(x[1:3], y[2:4]) for i, x, y in atoms if i == j}
        assert len(projected) == 16
    count = 0
    for sample in combinations_with_replacement(atoms, 3):
        # Scaled by the denominator, including zero weights on the absent labels.
        s = [sum(i == j for i, x, y in sample) for j in range(2)]
        X = [[sum(x[a] for i, x, y in sample if j == i) for a in range(10)] for j in range(2)]
        Y = [[sum(y[b] for i, x, y in sample if j == i) for b in range(10)] for j in range(2)]
        V = [[sum(x[a]*y[b] for i, x, y in sample) for b in range(10)] for a in range(10)]
        for a in range(10):
            g = a % 5
            if g == 0:
                assert all(X[j][a] == s[j] for j in range(2))
            else:
                assert V[a][g-1] == 0
                assert all(X[j][a] + Y[j][g-1] == s[j] for j in range(2))
            assert X[0][a] == X[0][g] and X[1][a] == X[1][g]
            for b in range(6):
                assert V[a][4+b] == sum(X[j][g] * tags[j][b] for j in range(2))
        for a, b, mask in product([1, 2], [2, 3], product(range(2), repeat=2)):
            gap = V[a][b] - sum(X[j][a] + Y[j][b] - s[j] for j in range(2) if mask[j])
            assert gap == sum(x[a] == y[b] == 1-mask[j] for j, x, y in sample)
        count += 1
    return count


def simultaneous():
    # A quotient sees one half, or a dense combination of both. Additionally
    # forget a pair of fixed column directions in each visible row.
    groups = [tuple(int(a % 5 == g) for a in range(10)) for g in range(5)]
    visible = [(1, 0), (0, 1), (2, -1)]
    m = 6
    quotient = [(1, -1, 1, 0, -1, 0), (0, 1, 1, -1, 0, -1)]
    nuisance = [tuple(int(i == g)*v for i in range(5) for v in w)
                for g in range(5) for w in quotient]
    tags = tuple(product(range(2), repeat=m))
    passed = 0
    for d, e in product(tags, repeat=2):
        if rank(quotient + [d, e]) < 4:
            continue
        passed += 1
    # Verify directly in full coordinates on a reproducible sample.
    rng = Random(220651)
    tests = 0
    for _ in range(48):
        d, e = rng.choices(tags, k=2)
        for a, b in visible:
            rows = [tuple(a*l+b*r for l, r in zip(g[:5], g[5:])) for g in groups]
            expected = 5*rank(quotient + [d, e])
            assert rank(nuisance + columns(rows, [d, e])) == expected
            tests += 1
    # A single row always disappears in one of the first two quotients.
    for i in range(10):
        assert any((a if i < 5 else b) == 0 for a, b in visible)
    return passed, tests


def low_rank():
    # Three stars, each adding four dimensions. Earlier star images may overlap
    # later ones. A fixed offset can depend on all twelve output coordinates.
    rng = Random(215151)
    cases = hits = 0
    for trial in range(150):
        maps = []
        for i in range(3):
            maps.append([[rng.randint(-2, 2) if h < 4*i else int(h == 4*i+j)
                          for h in range(12)] for j in range(4)])
        offset = [[rng.randint(-1, 1) for _ in range(12)] for _ in range(4)]
        if trial % 2:
            offset = [[-sum(f[j][h] for f in maps[:2]) for h in range(12)] for j in range(4)]
            offset[1][2] += 1
        bad = 0
        for bits in product(range(2), repeat=3):
            op = [[offset[j][h] + sum(x*f[j][h] for x, f in zip(bits, maps))
                   for h in range(12)] for j in range(4)]
            bad += rank(op) < 2  # half the rank increment is two
            cases += 1
        assert bad <= 1
        hits += bad
    return cases, hits


if __name__ == "__main__":
    print("mixtures", mixtures())
    print("full-rank code pairs of 4096, direct quotient tests", simultaneous())
    print("star tuples tested, exceptional tuples", low_rank())
