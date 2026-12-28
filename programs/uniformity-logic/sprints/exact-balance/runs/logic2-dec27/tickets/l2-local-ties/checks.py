"""Small exact tests of the comparison, representation, and mixture arguments."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
from math import factorial


def choice_layers():
    total = words = 0
    for n in range(1, 9):
        for cut in range(n + 1):
            # Labels before cut are select, the rest skip. Every order
            # of these labelled names is a possible test input.
            by_direction = {}
            for perm in permutations(range(n)):
                pos = dict(zip(perm, range(n)))
                directions = tuple(pos[a] < pos[b] for a in range(cut)
                                   for b in range(cut, n))
                word = tuple(v < cut for v in perm)
                assert by_direction.setdefault(directions, word) == word
                total += 1
            words += len(by_direction)
    return total, words


def alternate_prefix():
    attempts = 0
    for n in range(1, 13):
        for word in product((0, 1), repeat=n):
            start = [i for i in range(n) if i == 0 or word[i] != word[i-1]]
            for j in range(1, len(start)):
                endpoint = start[j]
                # The first endpoint of j+1 layers leaves exactly j layers.
                smaller = [i for i in start if i < endpoint]
                assert len(smaller) == j
                for i, l in enumerate(smaller):
                    r = start[i+1]
                    for t in range(l, r):
                        assert l <= t < min(r, j+1) or t > j
                        assert word[l] == word[t]
                attempts += 1
    return attempts


def perturbations():
    # Primary roots on an interval have balls of radius 10. The
    # translated backups have separate intervals with the same type.
    total = 0
    for k in range(2, 9):
        paths = set()
        for steps in product((12, 15), repeat=k-1):
            paths.add(steps)
            primary = [sum(steps[:i]) for i in range(k)]
            backup = [1000 + 40*i for i in range(k)]
            projection = [Counter() for _ in range(k)]
            connected = 0
            for switches in product((0, 1), repeat=k):
                sites = tuple((backup[i] if b else primary[i])
                              for i, b in enumerate(switches))
                weight = (-1)**sum(switches)
                # A missing centre never occurs inside a retained ball.
                assert min(abs(x-y) for x, y in combinations(sites, 2)) > 10
                for i in range(k):
                    projection[i][sites[:i]+sites[i+1:]] += weight
                xs = sorted(sites)
                if all(y-x <= 20 for x, y in zip(xs, xs[1:])):
                    # The forward spacings and midpoint identify the
                    # orientation. Either half of each link fits a ball.
                    assert tuple(y-x for x, y in zip(xs, xs[1:])) == steps
                    for x, y, gap in zip(xs, xs[1:], steps):
                        d = gap // 2
                        assert x + d == y - (gap-d) and max(d, gap-d) <= 10
                    connected += weight
                total += 1
            assert connected == 1
            assert all(not any(row.values()) for row in projection)
        assert len(paths) == 2**(k-1)
    return total


def checked_patterns(word, subset):
    # A tiny relational model. Each bit chooses which of two rows gets
    # colour one. Its two positions are independently addressable.
    return (tuple((word[i//4] ^ ((i//2) % 2), i % 2) for i in subset),
            tuple(i//2 == j//2 for i, j in combinations(subset, 2)),
            tuple((i//4 == j//4 and abs(i-j) == 2)
                  for i, j in combinations(subset, 2)))


def two_mixtures():
    # Polynomial cancellation via even and odd parity for four separated
    # sites, tested on every ordered tuple through three distinct names.
    h = 4
    total = 0
    for k in range(1, h):
        differences = Counter()
        denominator = 2**(h-1) * factorial(4*h)//factorial(4*h-k)
        for word in product((0, 1), repeat=h):
            sign = (-1)**sum(word)
            for subset in permutations(range(4*h), k):
                differences[checked_patterns(word, subset)] += sign
                total += 1
        assert all(Fraction(x, denominator) == 0 for x in differences.values())
    return total


if __name__ == "__main__":
    print("orders and distinct direction arrays", *choice_layers())
    print("earliest alternating endpoints", alternate_prefix())
    print("interval switches", perturbations())
    print("two mixture placements", two_mixtures())
