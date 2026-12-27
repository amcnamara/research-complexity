"""Check a change of shift and compare three signed tests on two base tables.

Integer density sums over cylinders use the same denominator, 2**m.
Fix charge one at vertex 0. Break equal-shore ties toward vertex 0.
"""

from fractions import Fraction
from itertools import combinations, product


def cut(edges, shore):
    return sum(1 << i for i, (a, b) in enumerate(edges)
               if ((shore >> a) ^ (shore >> b)) & 1)


def has_giant(n, edges, removed):
    components = [{v} for v in range(n)]
    for i, (a, b) in enumerate(edges):
        if removed >> i & 1:
            continue
        ca = next(c for c in components if a in c)
        cb = next(c for c in components if b in c)
        if ca is not cb:
            ca.update(cb)
            components.remove(cb)
    return max(map(len, components))*2 > n


def tests(n, edges):
    small, giant, all_cuts = {}, {}, {}
    for u in range(1 << n):
        k = 2*u.bit_count()
        if k > n or (k == n and not (u & 1)):
            continue
        f = cut(edges, u)
        assert f not in all_cuts
        all_cuts[f] = -1 if u & 1 else 1
        if k < n and f.bit_count() <= 3:
            small[f] = all_cuts[f]
        if k < n and has_giant(n, edges, f):
            giant[f] = all_cuts[f]
    assert len(all_cuts) == 1 << (n-1)
    return small, giant, all_cuts


def density(signs, m):
    return [sum(s if (a & f).bit_count() % 2 == 0 else -s
                for f, s in signs.items()) for a in range(1 << m)]


def cylinder_sums(table):
    if len(table) == 1:
        yield table[0]
    else:
        even, odd = table[::2], table[1::2]
        yield from cylinder_sums(even)
        yield from cylinder_sums(odd)
        yield from cylinder_sums([x+y for x, y in zip(even, odd)])


def comparison(n, edges):
    m = len(edges)
    stars = [cut(edges, 1 << i) for i in range(n)]
    defects = [sum(((a & f).bit_count() + (i == 0)) % 2 for i, f in enumerate(stars))
               for a in range(1 << m)]
    values = []
    for signs in tests(n, edges):
        table = density(signs, m)
        # Functional on the defect count minus any real shift has value -shift.
        assert sum(table) == 1 << m
        assert sum(z*d for z, d in zip(table, defects)) == 0
        least = count = 0
        for value in cylinder_sums(table):
            least = min(least, value)
            count += 1
        assert count == 3**m
        values.append(Fraction(least, 1 << m))
    print(f"n={n}, m={m}, {3**m} cylinders per test, minima", *values)
    return values


def shift_control():
    # x OR not x OR (x AND y). Do not simplify the DNF before counting.
    counts = [x + (1-x) + x*y for x, y in product((0, 1), repeat=2)]
    assert counts == [1, 1, 1, 2]
    for delta in (Fraction(1), Fraction(1, 2), Fraction(1, 2**64)):
        a, b, c, d = [v-delta for v in counts]
        assert a*d-b*c == 1-delta
    print("two-bit shift control: determinant 1 - shift")


if __name__ == "__main__":
    shift_control()
    k4 = list(combinations(range(4), 2))
    cube = [(i, j) for i, j in combinations(range(8), 2) if (i ^ j).bit_count() == 1]
    assert comparison(4, k4) == [Fraction(-1, 32), Fraction(-1, 32), Fraction(-1, 16)]
    results = comparison(8, cube)
    assert results[:2] == [Fraction(-1, 32), Fraction(-1, 64)]

    # Free edge 01, negative edge 23, all other signs positive.
    a = 1 << k4.index((2, 3))
    values = []
    for signs in tests(4, k4):
        table = density(signs, 6)
        values.append(Fraction(table[a]+table[a | (1 << k4.index((0, 1)))], 64))
    assert values == [Fraction(-1, 32), Fraction(-1, 32), Fraction(-1, 16)]
    print("single K4 cylinder", *values)
