"""Exact prefix tests and an isolated test of the crossed-support count."""

from itertools import combinations, product
from math import comb

depth = 3
free = tuple(range(7))
markers = tuple(range(7, 7+depth))
ones = (10, 11)
count = len(free)+len(markers)+len(ones)
theta_inv = 100000


def trees(labels, n):
    if n == 0:
        yield ()
        return
    for e in combinations(labels, 3):
        for branch in trees(tuple(j for j in labels if j not in e[:2]), n-1):
            yield (e, *branch)


def mono(x, e):
    a, b, c = e
    return int(x[a] == x[b] == x[c])


# Each bit occurs with both signs. Distinct powers of two on all
# physical atoms implement a generic full-support perturbation here.
atoms = list(combinations(range(2*count), 3))
Z = (1 << len(atoms))-1
tests, generic = [], {}
for h in range(depth):
    batch = []
    for mask in product((0, 1), repeat=len(free)):
        x = mask + tuple(int(j == h) for j in range(depth)) + (1, 1)
        physical = x + tuple(1-a for a in x)
        z = sum(mono(physical, e) << j for j, e in enumerate(atoms))
        assert 0 < z <= Z
        generic[x] = z
        batch.append(x)
    tests.append(batch)
assert len(set(generic.values())) == len(generic)

# Before common normalization use unit leakage at the last level
# relative to 100000 copies of its moving triple.
scales = [theta_inv**(depth-j)*Z for j in range(depth)]
leaves = list(trees(free, depth))
checks = 0
fingerprints = set()
for row in leaves:
    def loss(x):
        return generic[x]+sum(w*mono(x, t)+(w//10000)*mono(x, (*ones, r))
                              for t, w, r in zip(row, scales, markers))
    all_losses = {x: loss(x) for x in generic}
    assert len(set(all_losses.values())) == len(generic)
    fingerprints.add(tuple(all_losses[x] for x in tests[0]))
    for j, e in enumerate(row):
        batch = [x for x in tests[j] if all((x[a], x[b]) == (0, 1) for a, b, _ in row[:j])]
        assert len(batch) == 2**(len(free)-2*j)
        assert sum(mono(x, e) for x in batch)*4 == len(batch)
        for x in batch:
            y = all_losses[x] - scales[j]*mono(x, e)
            assert y*10000 >= scales[j] and y*1000 < scales[j]
            if j:
                assert y*10000 < scales[j-1]
            checks += 1
assert len(fingerprints) == len(leaves)
print(len(leaves), 'different leaf readings,', checks, 'scaled loss checks')


def crossed():
    # Abstract supports, independent of the geometric example above.
    ground = frozenset(range(10))
    A = [frozenset(t) for t in combinations(ground, 5)]
    B = [ground - a for a in A]
    assert len(A) > (1 + len(ground))**2
    successes = 0
    for i, a in enumerate(A):
        # The columns on a of the selected payment matrix contain
        # the five unit vectors. This checks the claimed independence.
        for k in a:
            assert any(a & b == {k} for b in B)
        for j, b in enumerate(B):
            z = len(a & b)
            w = len(B[i] & A[j])
            assert (i == j) == (z == 0) == (w == 0)
            p = sum((-1)**h*comb(z, h) for h in range(2))
            assert p == 1 - sum(int(i in a)*int(i in b) for i in ground)
            if i != j and p*(1-w):
                assert z > 1 and w > 1
                successes += 1
    assert successes
    print(len(A)**2, 'crosses,', successes, 'ordered large intersections')


def conditional():
    # Different bad children at each node, always two of seven.
    leaves = list(product(range(7), repeat=5))
    counts = {}
    for leaf in leaves:
        bad = tuple(j for j, v in enumerate(leaf) if (v+sum(leaf[:j])) % 7 < 2)
        for length in range(len(bad)+1):
            for h in combinations(bad, length):
                counts[h] = counts.get(h, 0)+1
    assert len(counts) == 32
    for h, n in counts.items():
        assert n*7**len(h) == len(leaves)*2**len(h)
    print(len(counts), 'conditional level checks')


crossed()
conditional()
