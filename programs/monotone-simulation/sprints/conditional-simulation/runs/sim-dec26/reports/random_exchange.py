"""Finite checks for the small random exchange. Run with Python 3."""
from collections import Counter
from itertools import combinations, permutations, product
from math import comb, perm


def blocks():
    # Three two-row blocks of paired entries. Enumerate all binary
    # observations on each block, including constant ones.
    hist = Counter()
    for maps in product(product(range(2), repeat=4), repeat=3):
        small = [set(i for i, v in enumerate(f) if f.count(v) < 2)
                 for f in maps]
        assert all(len(u) <= 1 for u in small)
        tail = sum(sum(i in u for i, u in zip(start, small)) >= 2
                   for start in product(range(4), repeat=3))
        # Independence across rows before any conditioning on good starts.
        assert tail <= 3 * 4
        hist[tail] += 1
    print("arrays of binary maps by size of exceptional set:", sorted(hist.items()))


def sampling():
    # Two rows, two other columns. Draw a new column independently in each row.
    J = tuple(range(4))
    R = tuple(range(4, 9))
    counts = Counter()
    good_counts = Counter()
    for x, y in permutations(J, 2):
        for i, j, a, b in permutations(R, 4):
            picks = list(product((x, i, j), (y, a, b)))
            good = sum((u+v-x-y) % 5 == 0 for u, v in picks) >= 3
            for u, v in picks[1:]:
                old = frozenset((x, y)) - {u, v}
                fresh = frozenset((u, v)) - {x, y}
                assert len(old) == len(fresh) in (1, 2)
                counts[old, fresh] += 1
                if good:
                    good_counts[old, fresh] += 1
    for size in (1, 2):
        layer = [n for (old, _), n in counts.items() if len(old) == size]
        assert len(layer) == comb(len(J), size)*comb(len(R), size)
        assert len(set(layer)) == 1
        assert sum(layer) == perm(4, 2)*perm(5, 4) * comb(2, size)*2**size
    # Retaining only good arrays would bias the law.
    assert len({good_counts[pair] for pair in counts if len(pair[0]) == 2}) > 1
    print("distinct exchanges, ordered realizations:", len(counts), counts.total())


def avoidance():
    tests = 0
    for k in range(8, 40):
        for j in range(1, k//4+1):
            for q in range(k//4+1):
                assert comb(k-q, j)*2**j >= comb(k, j)
                tests += 1
    print("avoidance checks:", tests)


def certificates():
    # Arithmetic in the field of order five. A term can include many forms
    # while only the alternatives chosen on this input need be preserved.
    rows = [(1, 1, 0, 0, 0), (0, 1, 1, 0, 0), (0, 0, 1, 1, 0),
            (1, 2, 1, 0, 0), (0, 1, 2, 1, 0), (0, 0, 0, 1, 1)]
    # A signed literal and two alternative residue tests in each clause.
    clauses = [(4, 0, [(0, 2), (1, 1)]), (2, 1, [(3, 2), (2, 2)]),
               (1, 0, [(4, 2), (5, 1)])]
    words = list(product(range(2), repeat=5))
    def score(row, x):
        return sum(a*b for a, b in zip(row, x)) % 5

    def accepts(x, allowed):
        return all(x[i] == bit or any(j in allowed and score(rows[j], x) == v
                                    for j, v in options)
                   for i, bit, options in clauses)
    seen = 0
    gains = 0
    for size in range(3):
        for indices in combinations(range(len(rows)), size):
            span = {tuple(sum(a*rows[i][p] for a, i in zip(coeff, indices)) % 5
                          for p in range(5)) for coeff in product(range(5), repeat=size)}
            allowed = {j for j, row in enumerate(rows) if row in span}
            for x in words:
                vals = tuple(score(rows[i], x) for i in indices)
                keep = [(i, b) for i, b, opts in clauses
                        if not any(j in allowed and score(rows[j], x) == v for j, v in opts)]
                for y in words:
                    if vals != tuple(score(rows[i], y) for i in indices):
                        continue
                    frozen = all(y[i] == bit for i, bit in keep)
                    assert frozen == accepts(y, allowed)
                    assert not frozen or accepts(y, range(len(rows)))
                    gains += frozen and not accepts(y, indices)
                    seen += 1
    assert gains
    print("frozen comparisons, acceptances using dependent rows:", seen, gains)


if __name__ == "__main__":
    blocks()
    sampling()
    avoidance()
    certificates()
