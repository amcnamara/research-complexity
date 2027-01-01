"""Exact finite checks for the binary comparison. Standard library only."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, gcd


def basis_add(rows, v):
    """Integer row operations preserving the rational span, for the small fixtures."""
    while v:
        i = max(v)
        if i not in rows:
            g = gcd(*v.values())
            rows[i] = {j: w // g for j, w in v.items()}
            return
        q = rows[i]
        a, b = q[i], v[i]
        v = {j: a*w for j, w in v.items()}
        for j, w in q.items():
            t = v.get(j, 0) - b*w
            if t:
                v[j] = t
            else:
                del v[j]


def rank(vectors):
    rows = {}
    for v in vectors:
        basis_add(rows, {i: x for i, x in enumerate(v) if x})
    return len(rows)


def pair_row(mask):
    return dict.fromkeys(combinations(sorted(mask), 2), 1)


def check_slice(r, d, pins):
    # Labels 0,...,d-1 are independent, d is opposite to d-1.
    # The pins are next, then all constant zeros. Test functions on the
    # whole layer using pair coordinates. On that layer they span degree <= 2.
    k = 3*r
    p = set(range(d+1, d+1+pins))
    zero = tuple(range(d+1+pins, k))
    assert len(zero) >= r+2
    words = [p | {i for i, b in enumerate(v) if b} | ({d} if not v[-1] else set())
             for v in product((0, 1), repeat=d)]
    rows, count = {}, 0
    witness = False
    for a in combinations(range(k), r):
        # A quadratic missed if we only check tight masks containing the first pin.
        missed = int(d in a and d+1 not in a)
        if not all(len(w.intersection(a)) in (1, 2) for w in words):
            continue
        count += 1
        basis_add(rows, pair_row(a))
        witness |= bool(missed)
        if d+1 in a:
            assert not missed
    assert witness
    deficit = comb(k, 2) - len(rows)
    assert deficit == 1 + comb(d+1, 2)
    # Even the empty, single and double masks with fixed padding suffice.
    for size in range(3):
        for x in combinations(range(d), size):
            padded = x + zero[:r-size]
            assert d not in padded and len(padded) == r
            basis_add(rows, pair_row(padded))
    assert len(rows) == comb(k, 2)
    return count


def slice_fixtures():
    total = shapes = 0
    for r in (5, 6):
        for d in range(1, r):
            for pins in sorted({2, r-d}):
                total += check_slice(r, d, pins)
                shapes += 1
    print("cube shapes, tight masks:", shapes, total)


def signed_items(a):
    return tuple(int(j in a)*(int(3 in a)-len((set(range(3))-{j}).intersection(a)))
                 for j in range(3))


def dot(x, y):
    return sum(a*b for a, b in zip(x, y, strict=True))


def redundant_supports():
    # Three items and a gap on the r=5 slice. Take masks with no selectors.
    r = 5
    masks = [(j, 3, 12, 13, 14) for j in range(3)]
    item = [signed_items(a) for a in masks]
    assert item == [tuple(int(i == j) for i in range(3)) for j in range(3)]
    # Coordinates (x,y,u). The pure loss lists depend only on x.
    # Include ties with different unused coordinates, and a nonvertex.
    cols = [(x, 0, 0) for x in product((0, 1), repeat=3)]
    cols += [((1, 1, 1), y, 0) for y in (-1, 1)]
    cols += [((0, 0, 0), 0, 1 << i) for i in range(4)]
    cols += [((F(1, 2),)*3, 0, 0)]
    slopes = (2, -2, 1, -1)

    def jmap(x, y, u):
        return ([2*z + t*y for z in x for t in slopes] + [1-z for z in x] +
                [sum(x)] + [(u >> i) & 1 for i in range(4)])

    def facets(x, y, u):
        return list(x) + [1-z for z in x]

    J = [jmap(*z) for z in cols]
    L = [facets(*z) for z in cols]
    assert min(map(min, J+L)) >= 0
    assert rank([[int(2*(a-b)) for a, b in zip(row, J[0])] for row in J]) == 8
    assert rank([[int(2*(a-b)) for a, b in zip(row, L[0])] for row in L]) == 3

    def price(c):
        return [dot(c, x) - sum(min(0, z) for z in c) for x, _, _ in cols]

    def certificate(c, choices):
        pos = [max(z, 0) for z in c]
        neg = [max(-z, 0) for z in c]
        d = []
        for mass, support in zip(pos, choices, strict=True):
            d.extend(F(mass, 2*len(support)) if l in support else 0 for l in range(4))
        return d + neg + [0]*5, pos + neg

    # Every pure mask, then an average for which the raw average of the
    # two minima would be wrong, and three positive-support masks.
    choices = [(0, 1), (2, 3), (0, 1, 2, 3)]
    pure = 0
    for a in combinations(range(3*r), r):
        c = signed_items(a)
        d, f = certificate(c, [choices[0]]*3)
        expected = price(c)
        assert min(expected) == 0
        assert [dot(d, z) for z in J] == expected == [dot(f, z) for z in L]
        pure += 1
    opposite = signed_items((0, 1, 12, 13, 14))
    mixed = [F(a+b, 2) for a, b in zip(item[0], opposite)]
    assert min(a+b for a, b in zip(price(item[0]), price(opposite))) > 0
    d, f = certificate(mixed, [choices[2]]*3)
    assert [dot(d, z) for z in J] == price(mixed) == [dot(f, z) for z in L]
    assert min(price(mixed)) == 0

    c = [F(i, 11) for i in (1, 2, 8)]
    all_bases = set()
    common = None
    supports = 0
    for choice in product(choices, repeat=3):
        d, _ = certificate(c, choice)
        assert [dot(d, z) for z in J] == price(c)
        active = [i for i, z in enumerate(d) if z]
        # Restriction to the item preimage in x,y,u coordinates.
        forms = {l: [2*int(i == l//4) for i in range(3)] +
                 [slopes[l % 4]] + [0]*4 for l in active}
        assert rank([v[3:] for v in forms.values()]) == 1
        assert rank(forms.values()) == 4
        bases = {k for k in combinations(active, 4) if rank([forms[l] for l in k]) == 4}
        assert bases
        for k in bases:
            assert rank([forms[l] for l in k] + [list(u)+[0]*5 for u in item]) == 4
            # All winning columns have zeros on the recorded coordinates.
            assert all(not z[l] for l in k for z, loss in zip(J, price(c)) if not loss)
        all_bases.update(bases)
        common = bases if common is None else common & bases
        supports += 1
    assert not common
    # Negative control for the genericity step. At uniform weights one
    # coordinate suffices, but no individual mask evaluation is in its span.
    assert [F(z[15], 3) for z in J] == price([F(1, 3)]*3)
    assert all(rank([(1, 1, 1), u]) == 2 for u in item)
    print("pure rows, columns, active supports, distinct bases:",
          pure, len(cols), supports, len(all_bases))


if __name__ == "__main__":
    slice_fixtures()
    redundant_supports()
