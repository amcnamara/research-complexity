"""Deterministic checks of the four-axis transitions and repeated moves."""
from collections import Counter
from itertools import product
from random import Random

rng = Random(918)
stats = Counter()
W = 2
pitch = 32*W
# The six positive pairwise differences are distinct, in [1,6].
centres = [pitch*j for j in (0, 1, 4, 6)]
period = 13*pitch
S = period+32*W
labels = [0, 1, 0, 1]


def nearby(x, r):
    hits = [i for i,c in enumerate(centres)
            if (c-x+r) % period <= 2*r]
    assert len(hits) <= 1
    return {labels[j] for j in hits}


def choices(base, i, shift):
    for j,c in enumerate(centres):
        if labels[j] != i:
            continue
        a = base+(c-base) % period
        if not nearby(a+shift, 8*W)-{i}:
            assert base <= a <= base+S and nearby(a, 0) == {i}
            return a
    raise AssertionError("both translations bad")


def test_geometry():
    for i,delta in product(range(2), range(period)):
        choices(rng.randrange(3*period), i, delta)
        stats['translations'] += 1
    for _ in range(400):
        old = [rng.randrange(2*period) for _ in range(4)]
        new = [rng.randrange(2*period) for _ in range(4)]
        i = rng.randrange(2)
        v = [choices(x, i, 0) for x in old]
        after = [choices(x, i, 0) for x in new]

        def transition(axis, dst):
            # This axis may travel anywhere. Each unchanged one may
            # drift by W units and then be measured with W more error.
            sure = [nearby(x, 2*W) for j,x in enumerate(v) if j != axis]
            possible = [nearby(x, 6*W) for j,x in enumerate(v) if j != axis]
            assert sure.count({i}) >= 2 and all(z <= {i} for z in possible)
            v[axis] = dst
            stats['protected changes'] += 1

        for j in (0,1):
            transition(j, choices(old[j], i, new[j]-old[j]))
        for j in (2,3):
            transition(j, old[j]+choices(new[j], i, old[j]-new[j])-new[j])
        for j in range(4):
            v[j] += new[j]-old[j]
            assert new[j] <= v[j] <= new[j]+S
        assert all(nearby(v[j], 0) == {i} for j in (2,3))
        for j in range(4):
            transition(j, after[j])
        assert v == after
        stats['crossings'] += 1


def test_residues():
    # Pairwise coprime within the moved support. Exhaust every pair of target residues.
    for p,q in [(11,13), (17,19)]:
        for a,b in product(range(1,6), repeat=2):
            table = {(a*j%p,b*j%q):j for j in range(p*q)}
            assert len(table) == p*q
            for key,j in table.items():
                assert (a*(j+p*q)%p,b*(j+p*q)%q) == key
                stats['type settings'] += 1
    # Random labelling can give every colour a representative pair at every shift.
    p = 12289
    code = [0]+[rng.randrange(16) for _ in range(p-1)]
    for colour in range(16):
        mask = sum(1 << i for i,x in enumerate(code) if x == colour)
        double = mask | mask << p
        for shift in range(p):
            assert (double >> shift) & mask
            stats['paired colours'] += 1
    assert all(r%8 == (r-8)%8 for r in range(8,99))


test_residues()
test_geometry()
print(dict(stats))
