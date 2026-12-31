"""Exact finite checks of the partition charge and the interval control."""

from fractions import Fraction
from itertools import combinations, product
from math import comb
from random import Random


def rank(rows):
    """Integer row reduction, used only on the small test arrays."""
    pivots = {}
    for row in rows:
        v = list(row)
        for i, x in enumerate(v):
            if not x:
                continue
            if i not in pivots:
                pivots[i] = v
                break
            b = pivots[i]
            v[:] = [b[i] * y - x * z for y, z in zip(v, b)]
    return len(pivots)


def test_cuts():
    rng = Random(7301)
    n = 7
    labels = range(n)
    total = strict = 0
    for _ in range(24):
        # K is the kernel of A. Its part supported on J has nullity
        # |J| - rank(A_J), including after a further coordinate mask.
        a = [[rng.choice([-1, 0, 1]) for _ in labels] for _ in range(rng.randrange(n))]
        groups = [rng.randrange(3) for _ in labels]

        def dim(indices):
            return len(indices) - rank(([row[j] for j in indices] for row in a))

        def cost(indices):
            return dim(indices) - sum(
                dim([j for j in indices if groups[j] == t]) for t in range(3)
            )

        full = cost(labels)
        for mask in product([0, 1], repeat=n):
            face = cost([i for i in labels if mask[i]])
            assert 0 <= face <= full
            strict += face < full
            total += 1
    assert strict > 0
    # The diagonal in the plane is not a coordinate restriction.
    # Its two singleton moves vanish, so its charge is one vs zero.
    print(f"Coordinate restrictions: {total}, strict decreases: {strict}")


def test_pivots():
    # Small explicit banks after selection. These test (7) onward.
    k, g, s = 3, 6, 2
    t = g * s
    p = k + comb(k, 2)
    assert p == g
    u = [[int(j // 3 == i // 2 and j % 3 in (i % 2, 2)) for j in range(3*g)]
         for i in range(t)]
    v = [[int(j == i or j >= t) for j in range(3*g)] for i in range(t)]
    # Independent outer products modulo the subspace of ANY single
    # data row or ANY single data column, by deleting that position.
    for bank in (u, v):
        assert rank(bank) == t
        for j in range(3*g):
            assert rank([w[:j] + w[j+1:] for w in bank]) == t

    outputs = 0
    for pattern in product(range(s+1), repeat=g):
        xi = [sum(u[i*s+a][j] for i, a in enumerate(pattern) if a < s)
              for j in range(3*g)]
        assert set(xi) <= {0, 1}
        for right in range(t):
            assert all(xi[3*(i//2) + i%2] * v[right][j] ==
                       int(pattern[i//2] == i%2 and right == j)
                       for i in range(t) for j in range(t))
            outputs += 1

    # Row and column are left selector and right selector. Exceed the
    # threshold by one pivot. Only column 0 offers a sixth batch.
    cells = list(product(range(t), repeat=2))
    pivots = [(i, j) for i, j in cells if i < 2*(g-1) or (i, j) == (10, 0)]
    tail = [z for z in cells if z not in pivots]
    assert len(pivots) == t*s*(p-1)+1
    assert [len({i//s for i, l in pivots if l == j}) for j in range(t)] == [6]+[5]*11
    selected = [(2*i, 0) for i in range(p)]
    assert all(z in pivots for z in selected)

    def alpha(c, z):
        return (7*c[0] + 2*c[1] + z[0] + 5*z[1]) % 9 - 4

    def form(c, mat):
        return mat[c] + sum(alpha(c, z) * mat[z] for z in tail)

    # A translated product of segments within the mixed display.
    # Each direction can be lifted to the span of target differences,
    # since each matrix unit occurs and so does zero.
    q = {c: (c[0]-c[1])**2 for c in cells}
    shifts = [q]
    for z in tail:
        step = {c: (-alpha(c, z) if c in pivots else int(c == z)) for c in cells}
        assert all(form(c, step) == 0 for c in pivots)
        shifts.append({c: q[c] + step[c] for c in cells})

    def penalty(a, b, c):
        return a*b - 2*a*c - 2*b*c + 3*c

    pairs = list(combinations(range(k), 2))
    entries = 0
    winning = 0
    for word in product(range(2), repeat=p):
        loss = sum(penalty(word[i], word[j], word[k+i0])
                   for i0, (i, j) in enumerate(pairs))
        assert loss >= 0
        assert (loss == 0) == all(word[k+a] == word[i]*word[j]
                                  for a, (i, j) in enumerate(pairs))
        if loss:
            continue
        winning += 1
        for shift in shifts:
            col = shift.copy()
            for c, bit in zip(selected, word):
                col[c] += bit
            read = [form(c, col)-form(c, q) for c in selected]
            assert tuple(read) == word
            for row in product(range(2), repeat=k):
                if not any(row):
                    continue
                hit = sum(row[i]*word[i] for i in range(k))
                score = sum(row[i]*read[i] for i in range(k)) - 2*sum(
                    row[i]*row[j]*read[k+a] for a, (i, j) in enumerate(pairs))
                assert 1-score == (1-hit)**2
                entries += 1
    assert winning == 2**k
    print(f"Selector words: {outputs}, pivots: {len(pivots)}, "
          f"independent motions: {len(tail)}, translated entries: {entries}")


def det3(rows):
    (a, b, c), (d, e, f), (g, h, i) = rows
    return a*(e*i-f*h) - b*(d*i-f*g) + c*(d*h-e*g)


def test_intervals():
    # Nonzero intersections for a line with x=(2,-3,1), so Ax has
    # exactly two vanishing positions. Its vertical part is zero.
    u, v = 3, 16
    A = [(1, i, i*i) for i in range(1, v+1)]
    ax = [2-3*i+j for _, i, j in A]
    masks = list(product(range(2), repeat=v))
    bad = sum(all(not bit or not x for bit, x in zip(mask, ax)) for mask in masks)
    assert bad == 2**(u-1) <= 2**(v-v//4)

    # Kernel count with two-dimensional spaces. Smaller v here tests
    # the encoding bound before using the asymptotic dimension cut.
    total = 0
    for u0, u1 in [(0, 1), (1, 2), (0, 2)]:
        for seed in range(4):
            rows = A[:10]
            fixed = [(seed+i) % 3 == 0 for i in range(len(rows))]
            hits = sum(rank([(a-b)*row[j] for j in (u0, u1)]
                            for a, b, row in zip(fixed, mask, rows)) < 2
                       for mask in product(range(2), repeat=len(rows)))
            assert hits <= 2**(u-1) * (1+2*len(rows))
            total += hits

    # Top determinant coefficient for every selected three-row minor.
    minor_count = 0
    C = [(2, -1, 3), (2, 2, 1), (0, 2, -2)]
    for rows in combinations(A[:8], 3):
        coeff = 0
        for mask in product(range(2), repeat=3):
            mat = [[a + bit*b for a, b in zip(c, row)]
                   for c, bit, row in zip(C, mask, rows)]
            coeff += (-1)**(3-sum(mask)) * det3(mat)
        assert coeff == det3(rows) != 0
        minor_count += 1

    # Scaled integer points in the one-coordinate interval sum.
    for l, r in product(range(1, 10), repeat=2):
        assert {x+y for x in range(l+1) for y in range(r+1)} == set(range(l+r+1))
    print(f"Line hits: {bad}/{len(masks)}, plane hits: {total}/{12*2**10}, "
          f"nonzero determinant coefficients: {minor_count}, interval sums: 81")



def test_repetitions():
    assert 9**16 < 8**16 * 8 and 41**32 < (2**25) * 24**32
    # Exact worst concentration. There are k equally likely zero
    # outcomes, and one outcome for each unit vector.
    atoms = 0
    for k in range(1, 6):
        for coeff in product(range(-2, 3), repeat=k):
            l = sum(x != 0 for x in coeff)
            values = [0]*k + list(coeff)
            assert max(values.count(y) for y in set(values)) == 2*k-l
            atoms += 1
    for k in range(1, 17):
        u = 16*k*(2*k-1).bit_length()
        total = sum(comb(k, l) * comb(u, l-1) * Fraction(2*k-l, 2*k)**(u-l+1)
                    for l in range(1, k+1))
        assert k*total < 1

    # Every raw position is killed by at least one of two maps.
    # The two recorded maps see disjoint sets of four coordinates.
    # The later row of the original display also has arbitrary
    # components in the span of the earlier row.
    raw = [[tuple(int(i == j) for i in range(8)) for j in range(4)] +
           [(0,)*8 for _ in range(4)],
           [tuple((i+j)**2 if i < 4 else int(i == j) for i in range(8))
            for j in range(8)]]
    assert all(not any(raw[1][j][4:]) or not any(raw[0][j]) for j in range(8))
    count = 0
    for assignments in product(range(3), repeat=8):
        if any(not {1, 2} <= set(half)
               for half in (assignments[:4], assignments[4:])):
            continue
        columns = [[sum(row[j][i] for j, label in enumerate(assignments) if label == a)
                    for i in range(8)] for row in raw for a in [1, 2]]
        assert rank(columns) == 4
        count += 1
        for x, y in product((0, 1), repeat=2):
            left = [x, y]
            right = [0, x, y]
            mixed = [sum(left[a]*right[assignments[j]]*raw[a][j][i]
                         for a in range(2) for j in range(8)) for i in range(8)]
            expected = [sum(bit * col[i] for bit, col in zip((x, x*y, x*y, y), columns))
                        for i in range(8)]
            assert mixed == expected
    assert count == (3**4 - 2*2**4 + 1)**2
    print(f"Offset atom checks: {atoms}, probability bounds: 16, "
          f"shared choices: {count}/{3**8}, mixed word readings: {4*count}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable exact assertions.")
    test_cuts()
    test_pivots()
    test_intervals()
    test_repetitions()
