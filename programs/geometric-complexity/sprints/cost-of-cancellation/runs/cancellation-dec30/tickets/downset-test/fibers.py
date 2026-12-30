"""Finite checks only. All heights and affine certificate tests use exact rationals."""
from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement, product
from math import ceil, log
from pathlib import Path
from runpy import run_path

triangular = run_path(str(Path(__file__).with_name("selectors.py")))["triangular"]


def bits(x, n):
    return tuple((x >> i) & 1 for i in range(n))


def q(x):
    return sum(64**i * a * b for i, (a, b) in enumerate(combinations(x, 2)))


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def inverse(rows):
    n = len(rows)
    a = [list(map(Q, row)) + [Q(i == j) for j in range(n)]
         for i, row in enumerate(rows)]
    for k in range(n):
        i = next((j for j in range(k, n) if a[j][k]), None)
        if i is None:
            return None
        a[k], a[i] = a[i], a[k]
        a[k] = [x / a[k][k] for x in a[k]]
        for j in range(n):
            if j != k:
                a[j] = [x - a[j][k]*y for x, y in zip(a[j], a[k])]
    return [r[n:] for r in a]


def cells(words):
    # Find full-dimensional upper cells relative to this fiber by minors.
    d = len(words[0])
    assert d <= 4
    for dim in range(d, -1, -1):
        for cols in combinations(range(d), dim):
            def row(x):
                return (1,) + tuple(x[i] for i in cols)
            found = []
            rank_ok = False
            for simplex in combinations(words, dim+1):
                inv = inverse([row(x) for x in simplex])
                if inv is None:
                    continue
                rank_ok = True
                correction = tuple(-dot(r, map(q, simplex)) for r in inv)
                gaps = {x: q(x) + dot(row(x), correction) for x in words}
                if max(gaps.values()) > 0:
                    continue
                assert {x for x in words if gaps[x] == 0} == set(simplex)
                found.append((simplex, cols, inv, correction))
            if rank_ok:
                assert found
                return found
    raise AssertionError("nonempty fiber expected")


def check_cover(words, m):
    cs = cells(words)
    sums = {tuple(map(sum, zip(*xs)))
            for xs in combinations_with_replacement(words, m)}
    # The sharp Boolean sumset estimate at m+1 a power of two.
    assert m == 3 and len(sums) >= len(words)**2
    samples = ceil(4*m*m*log(4*len(words[0])))
    for s in sums:
        for simplex, cols, inv, _ in cs:
            target = (m,) + tuple(s[j] for j in cols)
            bary = [dot(target, c) for c in zip(*inv)]
            if min(bary) < 0:
                continue
            assert sum(bary) == m
            assert tuple(dot(bary, c) for c in zip(*simplex)) == s
            # In these small dimensions deterministic rounding of weights works.
            counts = [int(a*samples/m) for a in bary]
            for j in range(samples - sum(counts)):
                counts[j] += 1
            assert sum(counts) == samples
            assert all(2*abs(m*dot(counts, c) - samples*v) < samples
                       for v, c in zip(s, zip(*simplex)))
            break
        else:
            raise AssertionError("sum outside all upper cells")
    return len(cs), len(sums)


def check_split(words):
    n = 4
    t = (len(words).bit_length()-1)//2
    current, labels, siblings = words, [], []
    for _ in range(t):
        sizes = [sum((x >> i) & 1 for x in current) for i in range(n)]
        bit = max(range(n), key=lambda i: min(sizes[i], len(current)-sizes[i]))
        large = int(2*sizes[bit] >= len(current))
        sides = [[x for x in current if (x >> bit) & 1 == b] for b in range(2)]
        labels.append(bit)
        siblings.append(sides[1-large])
        assert 2*n*len(siblings[-1]) >= len(current)
        current = sides[large]
    def project(x):
        return sum(((x >> j) & 1) << k for k, j in enumerate(labels))
    centers = []
    for group in siblings + [current]:
        hist = [0] * (1 << t)
        for x in group:
            hist[project(x)] += 1
        assert max(hist)*n*(1 << t) >= len(words)
        centers.append(hist.index(max(hist)))
    assert len(set(centers)) == t+1
    for i, y in enumerate(centers[:-1]):
        assert (y ^ centers[-1]) & ((2 << i)-1) == 1 << i
    return t


def joint():
    # Full exposed family on six labels, including a competing fourth row.
    fibers = {y: [bits(i, 4) for i in range(16)
                  if sum(bits(i, 4)) == 1+y.bit_count()] for y in range(4)}
    assert sum(map(len, fibers.values())) == 20
    patterns, lambdas = triangular({0, 1, 2}, 3)
    choices = [cells(fibers[y]) for y in patterns]
    faces = set()
    for chosen in product(*choices):
        scores = {}
        for y, words in fibers.items():
            c = lambdas(y)
            for x in words:
                corrections = [dot((1,) + tuple(x[j] for j in cols), a)
                               for _, cols, _, a in chosen]
                scores[y, x] = q(x) + dot(c, corrections) - 10**16*sum(a*(a-1) for a in c)
        assert max(scores.values()) == 0
        face = frozenset(pair for pair, v in scores.items() if v == 0)
        assert face == {(y, x) for y, (vs, _, _, _) in zip(patterns, chosen) for x in vs}
        faces.add(face)
    assert len(faces) == len(choices[0])*len(choices[1])*len(choices[2])
    return list(map(len, choices)), len(faces)


if __name__ == "__main__":
    tests = [check_cover([bits(i, 3) for i in range(8) if (mask >> i) & 1], 3)
             for mask in range(1, 256)]
    print("families, upper cells, sums", len(tests), *map(sum, zip(*tests)))
    steps = [check_split([i for i in range(16) if (mask >> i) & 1])
             for mask in range(1, 1 << 16)]
    print("split tests by depth", [steps.count(i) for i in range(3)])
    print("cell counts and joint faces on six labels", joint())
