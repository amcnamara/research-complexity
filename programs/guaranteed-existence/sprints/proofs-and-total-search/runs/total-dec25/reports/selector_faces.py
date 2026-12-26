"""Exact checks of moving defaults, split sections, copy errors and coverage."""

from collections import defaultdict
from fractions import Fraction
from itertools import combinations, permutations, product
from math import comb, perm


def signed(h, default):
    """Return the integer numerator table over common denominator (h-1)!."""
    out = defaultdict(int)
    for size in range(h):
        scale = (-1) ** (h - 1 - size) * perm(h - 1 - size, h - 1 - size)
        for keep in combinations(range(h), size):
            for image in permutations(range(h - 1), size):
                a = [default] * h
                for i, k in zip(keep, image, strict=True):
                    a[i] = k
                out[tuple(a)] += scale
    return out


def proper_faces():
    checked = 0
    for h in range(3, 7):
        for k in range(h - 1):
            w = signed(h, k)
            assert sum(w.values()) == perm(h - 1, h - 1)
            for a in w:
                assert {x for x in a if a.count(x) > 1} == {k}
            for miss in range(h):
                marg = defaultdict(int)
                for a, weight in w.items():
                    marg[a[:miss] + a[miss + 1 :]] += weight
                assert {a: v for a, v in marg.items() if v} == {
                    a: 1 for a in permutations(range(h - 1))
                }
                checked += 1
            # A full test can see a collision with nonzero signed mass.
            assert any(v and a[0] == a[1] == k for a, v in w.items())
    return checked


def costs():
    cases = 0
    for h, n in [(3, 6), (4, 7), (5, 8)]:
        counts = defaultdict(int)
        for draw in permutations(range(n), h):
            for default in range(h - 1):
                for i, j in combinations(range(h), 2):
                    counts[i, j, draw[i], draw[j], default] += 1
        total = perm(n, h) * (h - 1)
        assert len(counts) == comb(h, 2) * n * (n - 1) * (h - 1)
        assert {Fraction(x, total) for x in counts.values()} == {
            Fraction(1, n * (n - 1) * (h - 1))
        }
        for b in range(h, n + 1):
            good = sum(max(a) < b for a in permutations(range(n), h))
            assert Fraction(good, perm(n, h)) == Fraction(comb(b, h), comb(n, h))
        cases += len(counts)
    return cases


def sections():
    # Symmetry reduces each forbidden word to zero. Each set of true
    # positions fixes a forward and backward witness for its split.
    checked = 0
    for width in range(4, 17, 2):
        size = width - 2
        for word in range(1 << width):
            hits = [bool(word & 3)]
            hits.extend(bool(word & (1 << i)) for i in range(2, width - 2))
            hits.append(bool(word >> (width - 2)))
            for order in [range(size), reversed(range(size))]:
                pivot = next((i for i in order if hits[i]), 0)
                z = [int(j <= pivot) for j in range(size + 1)]
                bad = [i for i in range(size) if z[i] > z[i + 1] and not hits[i]]
                assert bad == ([] if word else [0])
                checked += 1
    return checked


def copying():
    # Check mixed-polarity replacement on inconsistent paths, even with
    # several mismatches. Every correction includes a path disagreement.
    checked = 0
    for w in range(1, 5):
        for values in product([0, 1], repeat=3 * w):
            paths = [values[j : j + 3] for j in range(0, len(values), 3)]
            for flips in product([0, 1], repeat=w):
                bits = [
                    [v ^ sign for v in path]
                    for path, sign in zip(paths, flips, strict=True)
                ]
                a = [p[0] for p in bits]
                b = [p[-1] for p in bits]
                result = int(all(b))
                for i, path in enumerate(bits):
                    if all(b[:i]) and all(a[i + 1 :]):
                        for u, v in zip(path, path[1:]):
                            result += u * (1 - v) - v * (1 - u)
                assert result == all(a)
                checked += 1
    return checked


if __name__ == "__main__":
    print("omitted-coordinate marginals", proper_faces())
    print("collision events", costs())
    print("ordered split sections", sections())
    print("signed path replacements", copying())
