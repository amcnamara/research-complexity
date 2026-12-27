"""Finite falsification tests of the total-query statement. Python 3.10+."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import floor


def bit(mask, i):
    return (mask >> i) & 1


def cuts(n):
    """Every query on every label, including the all-zero answer profile."""
    h = 2**n
    blank = h  # use 0 through h-1 for the nonempty answers
    labels = {x if bit(v, x) else blank for x in range(h) for v in range(1 << h)}
    profiles = {tuple(a == i for i in range(h)) for a in labels}
    assert len(profiles) == h + 1
    assert (len(profiles) - 1).bit_length() == n + 1
    # Hold the visible inputs fixed. The two outputs require opposite guesses.
    for i in range(h):
        assert {x == i for x in range(h)} == {False, True}  # first, V all ones
        assert {a == i for a in labels} == {False, True}  # second

    # Public parity of a padded label and a finite fair gate.
    c = F(1, 2 * h)
    threshold = 2 / (3 * (1 - c))
    scale = 8 * h
    theta = F(floor(threshold * scale) + 1, scale)
    assert threshold < theta < min(1, 1 / (3 * (F(1, 2) - c)))

    def color(r, a):
        return (r & a).bit_count() % 2

    worst = F(1)
    for a, i in product(labels, range(h)):
        matches = sum(color(r, a) == color(r, i) for r in range(1, 2 * h))
        positive = theta * F(matches, 2 * h)
        assert positive == theta * ((1 if a == i else F(1, 2)) - c)
        worst = min(worst, positive if a == i else 1 - positive)
    assert worst > F(2, 3)
    print(f"h={h}: {len(profiles)} profiles, parity gate {theta}, worst {worst}")


def concentrate():
    """A public choice concentrates one full symbol on one of three rows."""
    h, t = 4, 3
    rows = range(t)
    indices = range(h)
    tables = range(1 << h)
    seeds = list(product(rows, tables, range(2)))  # row, coloring, fallback bit
    worst = [F(1), F(1)]
    tested = 0
    for x in product(indices, repeat=t):
        encodings = []
        for active, coloring, coin in seeds:
            rest = [j for j in rows if j != active]
            header = (x[active] << 2) | sum(
                bit(coloring, x[j]) << k for k, j in enumerate(rest)
            )
            assert 0 <= header < 16
            encodings.append((header, active, coloring, coin, rest))
        for u, v in product(rows, tables):
            correct = [0] * h
            for header, active, coloring, coin, rest in encodings:
                if u == active:
                    index = header >> 2
                    report = (bit(coloring, index) << 1) | bit(v, index)
                else:
                    report = (bit(header, rest.index(u)) << 1) | coin
                assert 0 <= report < 4
                for i in indices:
                    answer = ((report >> 1) == bit(coloring, i)) and bit(report, 0)
                    correct[i] += answer == ((x[u] == i) and bit(v, i))
            for i in indices:
                match = int(x[u] == i)
                worst[match] = min(worst[match], F(correct[i], len(seeds)))
                tested += 1
    assert worst == [F(2, 3)] * 2
    print(f"t=3, h=4: {tested} triples x {len(seeds)} seeds, worst 2/3 in each class")


def partitions():
    """Exact maximum on the diagonal test, h=4, t=2 and p=q=1."""
    h = 4
    indices = range(h)
    tables = range(1 << h)
    words = list(product(indices, repeat=2))
    # An ordered pair of decoder strings describes D. Replacing V by V xor
    # the first string merely permutes the uniform sum. For each pair and
    # (header, row, table), the observer can take the better of its two bits.
    pairs = Counter(a ^ b for a, b in product(tables, repeat=2))
    assert pairs == {d: 16 for d in tables}
    scores = {}
    for counts in product(range(h + 1), repeat=h):
        agreement = [
            sum(k for i, k in enumerate(counts) if not bit(v, i)) for v in tables
        ]
        scores[counts] = [
            sum(max(agreement[v], agreement[v ^ d]) for v in tables)
            for d in tables
        ]
    # Verify the permutation on unequal, uniform and empty cells directly.
    for counts in ((0, 0, 0, 0), (2, 2, 2, 2), (4, 3, 0, 1), (0, 4, 0, 0)):
        literal = [
            [sum(k for i, k in enumerate(counts) if bit(v, i) == bit(a, i))
             for v in tables] for a in tables
        ]
        for a, b in product(tables, repeat=2):
            direct = sum(map(max, literal[a], literal[b]))
            assert direct == scores[counts][a ^ b]

    # Encode each arbitrary A by 16 bits, indexed by supplier word.
    fibers = [
        sum(1 << k for k, x in enumerate(words) if x[u] == i)
        for u in range(2) for i in indices
    ]
    best = [0] * (len(words) + 1)
    winners = set()
    max_count = examined = top = 0
    for mask in range(1 << len(words)):
        a, b = (tuple((mask & f).bit_count() for f in subset)
                for subset in (fibers[:h], fibers[h:]))
        assert sum(a) == sum(b) == mask.bit_count()
        sa, sb = scores[a], scores[b]
        ca = scores[tuple(h - k for k in a)]
        cb = scores[tuple(h - k for k in b)]
        size = mask.bit_count()
        for d, multiplicity in pairs.items():
            successes = sa[d] + sb[d] + ca[d] + cb[d]
            examined += multiplicity
            best[size] = max(best[size], successes)
            if successes > top:
                top, max_count = successes, 0
                winners.clear()
            if successes == top:
                max_count += multiplicity
                winners.add((mask, d))

    assert examined == (1 << 16) * 256 and best == best[::-1]
    trials = len(words) * 2 * len(tables)
    # The maximizers isolate the union of a row and a column, or its
    # complement, and flip every decoder bit between the two reports.
    full = (1 << len(words)) - 1
    crosses = {r | c for r in fibers[:h] for c in fibers[h:]}
    assert winners == {(m, 15) for s in crosses for m in (s, full ^ s)}
    assert max_count == 512 and F(top, trials) == F(49, 64)
    assert F(best[8], trials) == F(3, 4)
    # Replay one optimum on literal triples, without permuting decoder bits.
    wins = 0
    for u, v in product(range(2), tables):
        for m in (False, True):
            xs = [x for x in words if (0 in x) == m]
            wins += max(sum(bit(v, x[u]) == bit(d, x[u]) for x in xs)
                        for d in (5, 10))
    assert wins == top
    print(f"{examined} choices of (A,D), {max_count} attaining {F(top, trials)}")
    print("By size 0..8:", " ".join(str(F(x, trials)) for x in best[:9]))


if __name__ == "__main__":
    for n in (1, 2, 3):
        cuts(n)
    concentrate()
    partitions()
