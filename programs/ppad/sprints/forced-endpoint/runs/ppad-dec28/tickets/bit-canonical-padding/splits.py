"""Small exhaustive checks of the affine partition for overlapping tests."""
from itertools import combinations, combinations_with_replacement
from math import prod


def parity_set(d, mask, bit):
    return frozenset(x for x in range(1 << d) if (x & mask).bit_count() % 2 == bit)


def clauses(d, w):
    # One representation per nonempty forbidden fibre of positive codimension.
    terms = {}
    whole = frozenset(range(1 << d))
    for r in range(1, w+1):
        for masks in combinations(range(1, 1 << d), r):
            for y in range(1 << r):
                rows = tuple(parity_set(d, m, (y >> i) & 1) for i, m in enumerate(masks))
                bad = whole.intersection(*rows)
                if bad:
                    terms.setdefault(bad, rows)
    return list(terms.items())


def partition(d, w, tests, limit):
    whole = frozenset(range(1 << d))
    accepting = whole.difference(*(bad for bad, _ in tests))
    live, easy = [whole], []
    for level in range(limit):
        new = []
        for F in live:
            if not F.intersection(accepting):
                continue
            if F <= accepting:
                easy.append(F)
                continue
            bad, rows = next(t for t in tests if F.intersection(t[0]))
            rem = F
            children = []
            for eq in rows:
                diff = rem-eq
                if diff:
                    children.append(diff)
                rem = rem.intersection(eq)
            assert rem == F.intersection(bad)
            assert len(rem)*(1 << w) >= len(F)
            assert len(children) <= w
            assert len(rem) + sum(map(len, children)) == len(F)
            new.extend(children)
        live = new
        assert len(live) <= w**(level+1)
        assert sum(map(len, live))*2**(w*(level+1)) <= (2**w-1)**(level+1)*len(whole)
        for F in live+easy:
            assert len(F) & (len(F)-1) == 0
            assert len(F)*(1 << (w*(level+1))) >= len(whole)
        assert accepting <= set().union(*easy, *live)
    assert all(F <= accepting for F in easy)
    assert all(not F.intersection(G) for F, G in combinations(easy+live, 2))
    return sum(map(len, easy)), len(accepting)


if __name__ == "__main__":
    universe = clauses(4, 2)
    assert len(universe) == 170
    count = 0
    for pair in combinations_with_replacement(universe, 2):
        partition(4, 2, pair, 2)
        count += 1
    print("two forbidden fibres, dimension four", count)
    # Each condition is (x0 OR xi), so their satisfaction events overlap.
    tests = []
    for i in (1, 2, 3):
        rows = (parity_set(4, 1, 0), parity_set(4, 1 << i, 0))
        tests.append((rows[0] & rows[1], rows))
    easy, size = partition(4, 2, tests, 4)
    assert easy == size == 9 and prod(16-len(bad) for bad, _ in tests) < size*16**2
    print("shared parity, accepting points", size, "out of 16")
    wide = clauses(5, 3)
    for i in range(1000):
        tests = [wide[(i*97+j*19) % len(wide)] for j in range(8)]
        partition(5, 3, tests, 4)
    print("width three, eight tests", 1000)
