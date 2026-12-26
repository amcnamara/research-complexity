"""Adverse finite panels for the simultaneous comparison. No asymptotic check."""
from itertools import product

# For k=4 and c=2 the qualifying images are the nonconstant length-four
# progressions. Eight times the row labels separates different rows.
m = 257
labels = (0, 1, 3, 4, 9)
indices = range(len(labels))
panels = (0, 1)
R = {80, 96, 104}
W = [frozenset(range(8*i, 8*i + 4)) for i in labels]
X = R.union(*W)
on_X = set()
for start, step in product(range(m), range(1, m)):
    image = frozenset((start + j*step) % m for j in range(4))
    if image <= X:
        on_X.add(image)
assert on_X == set(W)
# The positive control accepts containment of any qualifying image
# omitted from on_X, so it vanishes everywhere below X.


def hole(i, j):
    return 8*labels[i] + j


def absent(j):
    return {hole(i, j) + offset for i in indices for offset in (0, 2)}


def tests(j):
    # Each observer has ten missing singleton wires. Five ORs share
    # a center, the AND pairs two rows, and the large counts overlap.
    lost = absent(j)
    a = [({x}, 1) for x in range(m) if x not in lost]
    a += [({hole(i, j), 80}, 1) for i in indices]
    a += [({hole(0, j), hole(1, j)}, 2),
          (set(range(m)), 4), (lost | R, 3), (set(range(m)), m)]
    assert len(lost) == 10 and len(a) == m - 1
    return a


def data(j, word):
    return frozenset(idx for idx, (support, b) in enumerate(tests(j))
                     if len(support & word) >= b)


assert absent(0).isdisjoint(absent(1))
inputs = [[data(j, w) for w in W] for j in panels]
for row in inputs:
    assert all((row[i] <= row[r]) == (i == r) for i in indices for r in indices)

# Each deletion defeats one of the two data comparisons on each row.
# Record which winners force a high answer by monotonicity alone.
below = {}
for f in product(panels, repeat=len(W)):
    N = X - {hole(i, f[i]) for i in indices}
    assert R <= N and all(not w <= N for w in on_X)
    below[f] = []
    for j in panels:
        low = data(j, N)
        forced = {i for i in indices if inputs[j][i] <= low}
        assert forced == {i for i in indices if f[i] == j}
        below[f].append(forced)

# Arbitrary answers on the incomparable inputs are realizable. Extend by
# taking only the high answers forced from below, the hardest case for (3).
checked = 0
for colors in product(tuple(product(panels, repeat=2)), repeat=len(W)):
    i0, i1 = next((i, r) for i in indices for r in indices
                  if i < r and colors[i] == colors[r])
    f = tuple(int(i == i1) for i in indices)
    for j in panels:
        least = max((colors[i][j] for i in below[f][j]), default=0)
        assert colors[i0][j] <= least
    checked += 1

assert checked == 1024 and len(below) == 32
print("witnesses, deletion maps, independent Boolean colorings:",
      len(W), len(below), checked)
print("ordered data comparisons:", sum(len(ids) for v in below.values() for ids in v))


def dependent_hits():
    # Two fixed progressions share only part of their values. One common
    # random affine map preserves dependence of their transformed copies.
    from fractions import Fraction
    p = 13
    w, y = {0, 1, 2, 3}, {0, 2, 4, 6}
    support = {0, 1, 2, 3}
    hits = []
    for slope in range(1, p):
        for off in range(p):
            def move(s):
                return {(slope*x + off) % p for x in s}
            count = len(move(w) & support)
            z = len(move(y) & support)
            hits.append((count, z))
    def avg(fn):
        return Fraction(sum(fn(r, z) for r, z in hits), len(hits))

    assert avg(lambda r, z: r*(r-1)) == Fraction(4*3*4*3, p*(p-1))
    delta = avg(lambda r, z: r >= 2)
    mixed = avg(lambda r, z: z * (r >= 2))
    selected = mixed / avg(lambda r, z: z)
    assert selected != delta
    for t in range(1, 6):
        assert t**3 * mixed <= t**4 * delta + avg(lambda r, z: z**4)
    print("pair exception before and after conditioning on a row hit:", delta, selected)


dependent_hits()
