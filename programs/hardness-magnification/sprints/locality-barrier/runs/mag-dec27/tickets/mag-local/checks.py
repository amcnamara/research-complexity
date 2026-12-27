"""Finite falsification tests for the distinct-list image and boundary arguments."""

from functools import reduce
from itertools import combinations, permutations, product
from operator import xor
from random import Random


def rank(columns):
    basis = {}
    for a in columns:
        while a:
            bit = a.bit_length() - 1
            if bit not in basis:
                basis[bit] = a
                break
            a ^= basis[bit]
    return len(basis)


def apply(columns, x):
    return reduce(xor, (v for j, v in enumerate(columns) if (x >> j) & 1), 0)


def cube(blocks, witness):
    """Use rank deletion and actual bit positions. Check every point of one cube."""
    m, b = len(blocks), len(blocks[0])
    assert m * m == 1 << b and len(set(witness)) == m
    slots = range(m)
    labels = range(m * m)

    def on(positions):
        return rank(a for i in positions for a in blocks[i])

    def syndrome(z):
        return reduce(xor, (apply(row, x) for row, x in zip(blocks, z, strict=True)), 0)

    c, rhs = on(slots), syndrome(witness)
    assert c <= m - 2
    # Equivalent to maximizing rank loss minus the number of frozen slots.
    remaining = max((T for n in range(m, -1, -1) for T in combinations(slots, n)),
                    key=lambda T: len(T) - on(T))
    q = on(remaining)
    assert len(remaining) - q >= m - c

    # Independent of the proof of the representatives theorem, try real choices.
    def pivots(rest, need, columns):
        if need == 0:
            return []
        for h, i in enumerate(rest):
            if len(rest) - h < need:
                break
            for j, v in enumerate(blocks[i]):
                if rank(columns + [v]) == len(columns) + 1:
                    tail = pivots(rest[h+1:], need - 1, columns + [v])
                    if tail is not None:
                        return [(i, j)] + tail
        return None

    pivot = pivots(remaining, q, [])
    assert pivot is not None
    owners = {i for i, _ in pivot}
    free = [i for i in remaining if i not in owners]
    B = {witness[i] for i in slots if i not in remaining}
    a = next(v for v in range(m) if all(x // m != v for x in B))
    u = next(v for v in range(m) if all(x % m != v for x in B))
    cross = {x for x in labels if x // m == a or x % m == u}
    z = witness.copy()
    for i, j in pivot:
        z[i] = next(x for x in labels if {x, x ^ (1 << j)}.isdisjoint(cross | B))
        B.update([z[i], z[i] ^ (1 << j)])
    assert len(B) == m - len(remaining) + 2 * q <= 2 * c
    parking = iter(sorted(set(labels) - cross - B))
    for i in free[2:]:
        z[i] = next(parking)
    pivot_cols = [blocks[i][j] for i, j in pivot]
    solve = {apply(pivot_cols, v): v for v in range(1 << q)}
    assert len(solve) == 1 << q
    points = {}
    for col, row in product(range(m), repeat=2):
        p = z.copy()
        p[free[0]], p[free[1]] = a * m + col, row * m + u
        mask = solve[syndrome(p) ^ rhs]
        for k, (i, j) in enumerate(pivot):
            p[i] ^= ((mask >> k) & 1) << j
        assert syndrome(p) == rhs
        assert (len(set(p)) < m) == (row == a and col == u)
        points[col + row * m] = sum(x << (i * b) for i, x in enumerate(p))
    assert len(set(points.values())) == 1 << b
    columns = [points[1 << j] ^ points[0] for j in range(b)]
    assert all(points[x] == points[0] ^ apply(columns, x) for x in labels)
    return c, q, m - len(remaining)


def projection_checks():
    rng = Random(2701)
    # All block span profiles in two equations, one realization and RHS apiece.
    spaces = [(0,), (0, 1), (0, 2), (0, 3), (0, 1, 2, 3)]
    profiles = set()
    for family in product(spaces, repeat=4):
        blocks = [rng.sample(space * (4 // len(space)), 4) for space in family]
        profiles.add(cube(blocks, rng.sample(range(16), 4)))
    assert (2, 0, 1) in profiles and (2, 2, 0) in profiles
    # Local high rank, repeated columns, and global constraints on eight words.
    counts = set()
    for c in range(7):
        for live in range(1, 9):
            for _ in range(4):
                blocks = [[rng.randrange(1 << c) if i < live else 0 for _ in range(6)]
                          for i in range(8)]
                counts.add(cube(blocks, rng.sample(range(64), 8)))
    assert {c for c, _, _ in counts} == set(range(7))
    return len(spaces)**4, 7 * 8 * 4


def rigidity_checks():
    # Four-bit words in a 4x4 array. Intersection 0, parked labels 5 and 10.
    # A path through the origin of the crossed cube determines a linear map
    # from each changed word to its two solved halves. Exhaust all such maps.
    off_cross = [x for x in range(16) if x // 4 and x % 4]
    parked, solved = [], []
    for columns in product(range(16), repeat=4):
        if all(apply(columns, x ^ 5) == 0 for x in off_cross if x != 10):
            parked.append(columns)
        # Free row r and column c determine the other halves. Check every
        # assignment with one forbidden label off the cross.
        for rc in range(16):
            r, c = divmod(rc, 4)
            other_row, other_col = divmod(apply(columns, rc), 4)
            i, j = 4 * r + other_col, 4 * other_row + c
            if i != j and 15 not in (i, j):
                break
        else:
            solved.append(columns)
    assert parked == [(0, 0, 0, 0)]
    assert solved == [(1, 2, 4, 8)]
    return 16**4


def affine_checks():
    # All affine spaces in the yes sets for up to four two-bit words.
    # Extend a flat only when its whole parallel copy is in the yes set.
    costs = []
    for k in range(1, 5):
        yes = {sum(v << (2 * i) for i, v in enumerate(xs))
               for xs in permutations(range(4), k)}
        flats = {frozenset([v]) for v in yes}
        dimension = -1
        while flats:
            dimension += 1
            more = set()
            for flat in flats:
                origin = min(flat)
                for v in yes - flat:
                    copy = {a ^ origin ^ v for a in flat}
                    if copy <= yes:
                        more.add(flat | copy)
            flats = more
        costs.append(2 * k - dimension)
        assert costs[-1] == sum((i-1).bit_length() for i in range(1, k+1))
    # Check the balanced recurrence without constructing exponentially long lists.
    cost = [0]
    for k in range(1, 10001):
        cost.append(cost[-1] + (k-1).bit_length())
        assert cost[k] == k-1 + cost[k//2] + cost[(k+1)//2]
    return costs


def scaling_checks():
    pairs = 0
    for w in range(16, 257):
        m = 1 << w
        b = 2*w
        for d in range(1, b):
            g = b - d
            if g >= 7:
                r = min(w//8, (g-1)//6)
                assert 1 <= r and g <= 32*r and b-6*r > d
                assert m//4 + (1 << (w-2*r+1)) + m*(1 << (3*r)) < (1 << (b-3*r))
                assert 2*(m//4)*(1 << (w-2*r)) < (1 << (b-2*r))
                assert r*m//4 < w*m//4
            else:
                assert 128*(m-1) >= m*g
            pairs += 1
    return pairs


if __name__ == "__main__":
    print("block profiles and seeded cubes", projection_checks())
    print("maps per rigidity test", rigidity_checks())
    print("minimum codimensions", affine_checks())
    print("width and depth pairs", scaling_checks())
