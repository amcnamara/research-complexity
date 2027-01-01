"""Rational fixtures for the simultaneous rank review. Only the given mask layers."""
from itertools import combinations, product
from math import gcd, comb


def rank(rows):
    """Rational row dimension by integer elementary operations."""
    basis = {}
    for row in rows:
        v = list(row)
        for i, u in sorted(basis.items()):
            if v[i]:
                v = [u[i]*a - v[i]*b for a, b in zip(v, u, strict=True)]
        if any(v):
            g = gcd(*v)
            basis[next(i for i, x in enumerate(v) if x)] = [x//g for x in v]
    return len(basis)


def two_descriptions():
    # Six base columns: two have zero cost, two have constant cost one,
    # and two have cost equal to inclusion of label zero. Add four more
    # individual costs. The supplied joint width is the number of masks.
    r = 5
    def losses(bits):
        return [0, 0, 1, 1, bits[0], bits[0], *bits[1:]]

    def rows(second):
        # First four coordinate functions are duplicated so that positive
        # supports can differ even when the entire row is prescribed.
        base = [{1}, {2, 3}, {4}, {5}] if second else [{2}, {3}, {4}, {5}]
        groups = [g for g in base for _ in range(2)] + [{6}, {7}, {8}, {9}]
        return [[int(i in g) for i in range(10)] for g in groups]

    def coeff(second, bits):
        return [int(not second), 1, bits[0], bits[0], *bits[1:]]

    cases = 0
    seen = set()
    for mask in combinations(range(3*r), r):
        bits = tuple(int(i in mask) for i in range(r))
        seen.add(bits)
        for second in (False, True):
            z = rows(second)
            c = coeff(second, bits)
            for col, loss in zip(zip(*z), losses(bits), strict=True):
                assert sum(x*y for x, y in zip(c, col[:8:2]+col[8:], strict=True)) == loss
        cases += 1
    assert len(seen) == 2**r
    # All masks have the same affine reading span as zero and single hits
    # on the first five positions. Column zero is the reference difference.
    pure = [losses([0]*r)] + [losses([int(i == j) for i in range(r)]) for j in range(r)]
    assert rank(pure) == r+1
    good = [set(), set()]
    supports = 0
    for second in (False, True):
        z = rows(second)
        assert rank(z) == rank(pure)+2 == rank(z+pure)
        for bits in sorted(seen):
            win = [i for i, x in enumerate(losses(bits)) if x == 0]
            def face(mat):
                return [[row[i] for i in win] for row in mat]
            retained = rank(face(z))-rank(face(pure))
            c = coeff(second, bits)
            # All positive pairs can put their mass on the first copy,
            # the second, or both. Magnitudes do not affect the ranks.
            choices = [((0,), (1,), (0, 1)) if b else ((),) for b in c[:4]]
            for pick in product(*choices):
                I = [2*i+j for i, pair in enumerate(pick) for j in pair]
                I += [i+8 for i, b in enumerate(c[4:]) if b]
                assert all(z[i][j] == 0 for i in I for j in win)
                # rank on the kernel = stacked rank minus reading rank.
                active = rank(pure+[z[i] for i in I])-rank(pure)
                assert (active, retained) == (1+bits[0]-second, 1-bits[0]+second)
                if active and retained:
                    good[second].add(bits)
                supports += 1
    assert all(good) and good[0].isdisjoint(good[1])
    print("pure masks, lists of winners, supports, good list counts:",
          cases, len(seen), supports, *map(len, good))


def loss(word, mask):
    hits = len(word & mask)
    return (hits-1)*(hits-2)//2


def nested():
    # r = 32 and k = 96. Eight old items hold all eight inner labels.
    r = 32
    outer_items, outer_selectors, outer_gaps = range(8), range(8, 16), range(16, 19)
    pin, w, opposite = 19, 20, 21
    zeros = list(range(22, 3*r))
    assert len(zeros) >= r+2

    def pad(mask):
        assert len(mask) <= r
        out = mask | set(zeros[:r-len(mask)])
        assert len(out) == r
        return out

    outer = [pad({j, y} | {a for i, a in enumerate(outer_selectors)
                            if ell < (j*(i+1)+i) % 4})
             for j in outer_items for ell, y in enumerate(outer_gaps)]
    assert len(set(map(frozenset, outer))) == 24
    items, selectors, gaps = range(3), range(3, 6), range(6, 8)
    tight = square = compared = 0
    test_masks = [pad(set(c)) for t in range(3) for c in combinations(outer_items, t)]
    for pattern in product(range(3), repeat=3):
        array = [pattern, (1, 1, 1), (2, 1, 0)]
        inner = [pad({j, y} | {a for i, a in enumerate(selectors) if ell < array[i][j]})
                 for j in items for ell, y in enumerate(gaps)]
        assert len(set(map(frozenset, inner))) == 6
        for selector, col in zip(selectors, array, strict=True):
            for s in range(3):
                free = [j for j in items if col[j] == s]
                fixed = set(outer_gaps) | {pin} | {j for j in items if col[j] < s}

                def word(chosen, bit, spare):
                    return (fixed | set(chosen) | ({selector} if bit else set()) |
                            {y for ell, y in enumerate(gaps) if ell >= s or not bit} |
                            {w if spare else opposite})

                for values in product(range(2), repeat=len(free)+2):
                    x = word([j for j, bit in zip(free, values) if bit], *values[-2:])
                    for a in outer+inner:
                        assert loss(x, a) == 0
                        tight += 1
                for j in free:
                    for mask in test_masks+outer+inner:
                        delta = sum((-1)**(b+t) * loss(word([j] if b else [], t, 1), mask)
                                    for b, t in product(range(2), repeat=2))
                        expected = (j in mask)*((selector in mask) -
                                                sum(y in mask for y in gaps[:s]))
                        assert delta == expected
                        square += 1
        # Every pure gap direction is dual to exactly one defining inner mask.
        for j in items:
            for ell, y in enumerate(gaps):
                assert [int(j in a and y in a) for a in inner] == [
                    int(i == 2*j+ell) for i in range(6)]
                assert not any(j in a and y in a for a in outer)
                compared += 1
    print("nested tight entries, mixed differences, dual gap checks:", tight, square, compared)


def copy_spaces():
    # Exact layer dimensions when copies of the selector complement,
    # several fixed ones, a spare pair and zero fillers occur together.
    r = 5
    k = 3*r
    count = tested = 0
    edges = list(combinations(range(k), 2))
    for d, copies, pins in product((2, 3, 4), (0, 1, 2, 3), (1, 2, 3)):
        start = d+1+copies+pins
        if start > k-r-2:
            continue
        words = []
        for x in product((0, 1), repeat=d):
            values = list(x) + [1-x[0]] + [1-x[1]]*copies + [1]*pins
            words.append({i for i, v in enumerate(values) if v})
        # Pair row reduction with integer operations on the actual masks.
        def row(a):
            return [int(i in a and j in a) for i, j in edges]
        rows = []
        for a in combinations(range(k), r):
            mask = set(a)
            if all(1 <= len(mask & y) <= 2 for y in words):
                rows.append(row(mask))
        tested += len(rows)
        assert rank(rows) == len(edges)-1-comb(d+1, 2)
        padded = [row(set(c) | set(range(start, start+r-t))) for t in range(3)
                  for c in combinations(range(d), t)]
        assert rank(rows+padded) == len(edges)
        count += 1
    print("copy layouts and tight layer masks:", count, tested)


if __name__ == "__main__":
    two_descriptions()
    nested()
    copy_spaces()
