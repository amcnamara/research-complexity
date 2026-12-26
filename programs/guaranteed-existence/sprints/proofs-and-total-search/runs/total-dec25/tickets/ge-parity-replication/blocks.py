"""Exact checks for the independent block identity and alternating test."""
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import combinations, product
from math import comb

# A column contains directed edges. Opposite orientations annihilate a product.
def star(v, labels):
    return frozenset((v, w) for w in labels if w != v)


def triangles(labels):
    for a, b, c in combinations(labels, 3):
        yield frozenset(((a, b), (b, c), (c, a)))
        yield frozenset(((b, a), (c, b), (a, c)))


def add(total, terms, factors=frozenset(), sign=1):
    for col, coeff in terms.items():
        joined = col | factors
        if not any((b, a) in joined for a, b in joined):
            total[joined] += sign * coeff
            if total[joined] == 0:
                del total[joined]


@cache
def defect(labels):
    n = len(labels)
    if n < 3:
        return Counter()
    if n == 3:
        return Counter(triangles(labels))
    a, b = labels[:n//2], labels[n//2:]
    terms = Counter()
    add(terms, defect(a))
    for w in b:
        add(terms, defect(a), star(w, b), -1)
        add(terms, defect(a + (w,)), star(w, b))
    for v in a:
        add(terms, defect((v,) + b), star(v, a))
    return terms


def point(variables, values):
    return frozenset(e if x else e[::-1] for e, x in zip(variables, values))


def alternating(col, fixed, variables):
    return sum((-1)**sum(bits) * int(col <= (fixed | point(variables, bits)))
               for bits in product((0, 1), repeat=len(variables)))


def stress(n):
    labels = tuple(range(n))
    s = star(0, labels)
    matching = tuple(zip(labels[1::2], labels[2::2]))
    rest = frozenset(combinations(labels[1:], 2)) - set(matching)
    cols = Counter({s | point(matching, x): 1
                    for x in product((0, 1), repeat=len(matching))})
    add(cols, {s: 1}, sign=-1)
    # A nonzero signed list for zero, with no duplicates to merge away.
    assert len(cols) == 2**len(matching)+1
    assert sum(abs(c) for c in cols.values()) == len(cols)
    assert sum(c * alternating(col, rest | s, matching)
               for col, c in cols.items()) == 0
    for bits in product((0, 1), repeat=len(matching)):
        col = s | point(matching, bits)
        assert len(col) > n
        assert alternating(col, rest | s, matching) == (-1)**sum(bits)
    if n == 5:
        # For every setting of the remaining loser edges, also vary the star.
        for x in product((0, 1), repeat=len(rest)):
            fixed = point(sorted(rest), x)
            axes = sorted(s) + list(matching)
            for col in cols:
                assert abs(alternating(col, fixed, axes)) == int(col != s)
            for col in defect(labels):
                assert alternating(col, fixed, axes) == 0
        # Each full tournament containing either orientation on the first triple.
        axes = list(combinations(labels, 2))
        count = 0
        for bits in product((0, 1), repeat=len(axes)):
            col = point(axes, bits)
            if any(t <= col for t in triangles(labels[:3])):
                assert alternating(col, frozenset(), axes) == (-1)**sum(bits)
                count += 1
        assert count == 256
    print(f"N={n} matching={len(matching)} added_zero_mass={len(cols)}")


def verify(n):
    labels = tuple(range(n))
    pairs = list(combinations(labels, 2))
    stars = [star(v, labels) for v in labels]
    terms = defect(labels)
    assert all(len(c) <= n and any(t <= c for t in triangles(labels))
               and all((v, u) not in c for u, v in c) for c in terms)
    # Accumulate on exactly the free completions of each signed column.
    column_ids = {e: j for j, e in enumerate(pairs)}
    full = 1 << len(pairs)
    rows = [0] * full
    for c, weight in list(terms.items()) + [(s, 1) for s in stars]:
        required = sum(1 << column_ids[e] for e in c if e in column_ids)
        free = (full-1) ^ sum(1 << column_ids[tuple(sorted(e))] for e in c)
        x = free
        while True:
            rows[required | x] += weight
            if x == 0:
                break
            x = (x-1) & free
    assert set(rows) == {1}
    print(f"N={n} rows={full} degree={max(map(len, terms))} "
          f"merged={len(terms)+n} mass={sum(map(abs, terms.values()))+n}")


def dense(n):
    # Uniform m-label active set U and a uniformly chosen outside label v.
    # A winner star and an unrelated triangle survive when all four labels
    # lie in U. Moving v from below to above U erases this column.
    m = n//2
    prob = Fraction(comb(m, 4), comb(n, 4))
    reverse = Fraction(comb(m, 3), n * comb(n-1, 3))
    if n <= 12:
        labels = tuple(range(n))
        col = star(0, labels) | next(triangles((1, 2, 3)))
        kept = gained = 0
        total = 0
        for active in combinations(labels, m):
            for v in set(labels) - set(active):
                total += 1
                low = [x for x in labels if x not in active and x != v]
                for pos in (0, 1):
                    order = ([{v}, set(active)] if pos else [set(active), {v}])
                    order += [{x} for x in low]
                    ranks = {x: k for k, block in enumerate(order) for x in block}
                    alive = all(ranks[x] <= ranks[y] for x, y in col)
                    if pos:
                        assert alive == (v == 0 and {1, 2, 3} <= set(active))
                        gained += alive
                    else:
                        kept += alive
        assert Fraction(kept, total) == prob
        assert Fraction(gained, total) == reverse
    print(f"N={n} lost={prob} gained={reverse} changed={float(prob+reverse):.6f}")


if __name__ == "__main__":
    for n in range(3, 8):
        verify(n)
    for n in range(5, 12):
        stress(n)
    for n in (8, 10, 12, 100, 1000):
        dense(n)
