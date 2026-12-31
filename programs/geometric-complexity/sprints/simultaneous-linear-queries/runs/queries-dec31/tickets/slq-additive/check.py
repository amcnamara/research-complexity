"""Exact finite controls. Run with python3, no optional packages required."""

from fractions import Fraction
from itertools import product
from math import comb

U = 2
K = U**4
N = U**2
L = U**3
GRID = tuple(product(range(K), repeat=U))
AXES = ((1, 0), (0, 1))
ZERO = (0,) * L
SCALE = N + 1  # make the inverse of I + all-ones integral
BIG = 10**40
MIX = ((BIG, 1), (BIG - 1, 1))
INV_TRANSPOSE = ((1, 1 - BIG), (-1, BIG))


class Span:
    """Incremental rational row reduction. Rows are stored by first pivot."""

    def __init__(self, rows=()):
        self.rows = {}
        for row in rows:
            self.add(row)

    def add(self, row):
        for i, value in enumerate(row):
            if value:
                if i not in self.rows:
                    self.rows[i] = tuple(Fraction(x, value) for x in row)
                    return
                # Keep the loop over later pivots synchronized with the new row.
                reduced = (x - value * y for x, y in zip(row, self.rows[i], strict=True))
                return self.add(tuple(reduced))

    def join(self, other):
        return Span((*self.rows.values(), *other.rows.values()))

    def __len__(self):
        return len(self.rows)


def target(a, z):
    return tuple(x * y for x in a for y in z)


def dot(x, y):
    return sum(a * b for a, b in zip(x, y, strict=True))


def right_mix(row):
    return tuple(sum(row[i * U + k] * MIX[k][j] for k in range(U))
                 for i, j in product(range(U), repeat=2))


def datum(masked):
    units = [tuple(int(i == j) for i in range(N)) for j in range(N)]
    if not masked:
        return tuple(units * 2)
    # Columns E_j + N_j, then N_j, where N_j = E_j + ones.
    return tuple(tuple(1 + multiplier * x for x in unit)
                 for multiplier in (2, 1) for unit in units)


def decoder(a, z, kind):
    values = target(a, z)
    positive = tuple(SCALE * x for x in values)
    if kind.startswith("color"):
        color = a[0] % 2
        return (0,) * (N * color) + positive + (0,) * (N * (1 - color))
    if kind == "saturated" and a in AXES:
        # Solve (I + ones) b = SCALE * values using just the four masks.
        return (0,) * N + tuple(x - sum(values) for x in positive)
    return positive + tuple(-x for x in positive)


def places(a, kind):
    if kind == "color-separated":
        return tuple(range(L))
    if kind == "color-aligned":
        return tuple(i % N for i in range(L))
    # Keep the ordinary pieces aligned. Split each mask by the low bit.
    return tuple(range(N)) + tuple(j + (a[0] % 2) * N for j in range(N, L))


def addends():
    for a, b in product(GRID, repeat=2):
        c = (a[0] + b[0], a[1] + b[1])
        if max(c) < K:
            yield a, b, c, not (a[0] & b[0] or a[1] & b[1])


def defect(x, y, z):
    return tuple(a + b - c for a, b, c in zip(x, y, z, strict=True))


def dimensions(kind):
    dictionary = datum(not kind.startswith("color"))
    mixed = tuple(map(right_mix, dictionary))
    used, defects, additional = Span(), Span(), Span()
    arrays = {}
    max_list = 0
    for a in GRID:
        which = places(a, kind)
        common = set()
        for j, z in enumerate(AXES):
            row = decoder(a, z, kind)
            used.add(row)
            common.update(i for i, x in enumerate(row) if x)
            expected = tuple(SCALE * x for x in target(a, z))
            assert tuple(dot(row, col) for col in zip(*dictionary)) == expected
            z_old = tuple(r[j] for r in INV_TRANSPOSE)
            moved = decoder(a, z_old, kind)
            assert tuple(dot(moved, col) for col in zip(*mixed)) == expected
            split = {t: tuple(v if k == t else 0 for v, k in zip(row, which, strict=True))
                     for t in set(which)}
            assert all(sum(bool(part[i]) for i in range(L)) <= 1 for part in split.values())
            assert tuple(map(sum, zip(*split.values()))) == row
            arrays[a, j] = row, split
        max_list = max(max_list, len(common))
    count = free = 0
    for a, b, c, no_carry in addends():
        count += 1
        free += int(no_carry)
        for j in range(U):
            (x, sx), (y, sy), (z, sz) = (arrays[t, j] for t in (a, b, c))
            value = defect(x, y, z)
            if any(value):
                defects.add(value)
            if no_carry:
                for t in sx.keys() | sy.keys() | sz.keys():
                    value = defect(sx.get(t, ZERO), sy.get(t, ZERO), sz.get(t, ZERO))
                    if any(value):
                        additional.add(value)
    assert count == (K * (K + 1) // 2)**U == 18496
    assert free == 3 ** (4 * U) == 6561
    assert len(used.join(defects)) == len(used)
    assert len(used) - len(defects) == N
    enlarged = defects.join(additional)
    # An extra piece defect need not be in V.
    surviving = len(used.join(enlarged)) - len(enlarged)
    return max_list, len(used), len(defects), len(enlarged), surviving


def concentration():
    """All subsets in four layers. Cover equal, unequal and zero layer ranks."""
    from collections import Counter
    layers = (((1, 0), (0, 1)),) * 4
    tests = [layers, layers[:2] + (((1, 0), (2, 0)), ((0, 0),)),
             (layers[0], ((2, 2),), ((-1, 1),), ((1, -1), (1, 1)))]
    for index, blocks in enumerate(tests):
        directions = tuple(x for block in blocks for x in block)
        ranks = sum(len(Span(block)) for block in blocks)
        counts = Counter(tuple(dot(axis, bits) for axis in zip(*directions))
                         for bits in product(range(2), repeat=len(directions)))
        atom = Fraction(max(counts.values()), sum(counts.values()))
        alpha = Fraction(comb(4, 2), 2**4)
        assert atom**4 <= alpha**ranks
        if index == 0:
            assert atom**4 == alpha**ranks


def overlap():
    """One piece per digit and matrix entry, repeated with signed weights.
    All copies of a digit use the *same* physical reading for that entry.
    """
    pieces = [(b, i, j, w) for b in range(4) for i, j in product(range(2), repeat=2)
              for w in (BIG, 1 - BIG)]
    charges = [0] * len(pieces)
    max_union = max_uses = 0
    for a in GRID:
        columns = [[0] * N for _ in range(U)]
        seen = set()
        uses = 0
        for t, (b, i, j, w) in enumerate(pieces):
            if (a[i] >> b) & 1:
                position = U * i + j
                uses += 1
                columns[j][position] += w * (1 << b)
                # A nonzero evaluated image here is exactly one coordinate axis.
                charges[t] += int(position not in seen)
                seen.add(position)
        assert [tuple(c) for c in columns] == [target(a, z) for z in AXES]
        max_union = max(max_union, len(seen))
        max_uses = max(max_uses, uses)
    assert (max_union, max_uses) == (4, 32)
    # Each piece has contraction rank one at its assigned bit and zero elsewhere.
    mean_rank = Fraction(sum(charges), len(GRID))
    assert mean_rank == Fraction(15, 4)
    for b in range(4):
        layer = sum((1 + 2 * (j == b)) * charges[t]
                    for t, (j, *_) in enumerate(pieces))
        assert layer >= N * len(GRID)
    assert N <= mean_rank * (1 + 2 * Fraction(1, 4)) == Fraction(45, 8)
    print("Overlapping pieces: distinct, uses, mean rank, upper bound",
          max_union, max_uses, mean_rank, mean_rank * Fraction(3, 2))


def tied_directions():
    """Linear constraints from singleton and pair tests in directions.md.
    This tests the equations alone. It does not plant the asymptotic dictionary.
    """
    b_count = 4
    bit_indices = tuple(product(range(b_count), range(U)))
    index = {bit: i for i, bit in enumerate(bit_indices)}
    pairs = [((0, 0), (0, 1))] + [((b, i), (0, 1 - i))
                                 for b, i in bit_indices if b]
    constraints = Span()
    for bit, (b, i) in enumerate(bit_indices):
        for j in range(U):
            row = [0] * (N * len(bit_indices))
            row[bit * N + (1 - i) * U + j] = 1
            constraints.add(tuple(row))
    assert len(constraints) == 16
    for first, second in pairs:
        a, i = first
        b, k = second
        assert k != i
        for j in range(U):
            row = [0] * (N * len(bit_indices))
            row[index[first] * N + i * U + j] = 1 << b
            row[index[second] * N + k * U + j] = -(1 << a)
            constraints.add(tuple(row))
    assert len(bit_indices) * N - len(constraints) == U
    for z in AXES:
        solution = tuple((1 << b) * v for b, i in bit_indices for v in target(AXES[i], z))
        assert all(dot(solution, row) == 0 for row in constraints.rows.values())


def controls():
    # Full coordinate list for one output, advance tabulation, independent count,
    # simultaneous bad-fraction bound. The last two estimates are asymptotic.
    for u in range(4, 121):
        grid_side = u**4
        h = u // 2
        assert u <= u**3 and u * u**2 == u**3
        assert comb(u**3, 3 * u) > grid_side**u
        assert u * (u**3)**h < grid_side**(u - h)
    # The scale exponents in the profile proof are checked for all ranks here.
    for u in range(2, 40):
        for r, n in product(range(u + 1), repeat=2):
            for h in range(min(r, n) + 1):
                assert 4 * (u * h + (r - h) * (n - h)) >= 3 * r * n


if __name__ == "__main__":
    controls()
    concentration()
    overlap()
    tied_directions()
    print("Common cost, dim V, dim H, enlarged rank, surviving dimension")
    for name, expected in (
        ("color-separated", (4, 8, 4, 8, 0)),
        ("color-aligned", (4, 8, 4, 4, 4)),
        ("masked", (8, 4, 0, 4, 4)),
        ("saturated", (8, 8, 4, 8, 0)),
    ):
        got = dimensions(name)
        print(name, got, flush=True)
        assert got == expected
