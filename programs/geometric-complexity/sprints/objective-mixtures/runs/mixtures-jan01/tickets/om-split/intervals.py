"""Exact examples of the interval control on the direct masks.
Use prescribed polynomial evaluations, never an optimization routine.
"""
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, prod


def rank(vectors):
    """Dimension by exact row elimination."""
    pivots = {}
    for row in vectors:
        v = list(map(Q, row))
        for j in range(len(v)):
            if v[j] and j in pivots:
                v = [x - v[j]*y for x, y in zip(v, pivots[j])]
            elif v[j]:
                pivots[j] = [x/v[j] for x in v]
                break
    return len(pivots)


def loss(j):
    return (j-1)*(j-2)//2


def fixture():
    # m=4, r=12, R=3, p=3. These small parameters are chosen to
    # check the geometric identities, not the asymptotic avoidance.
    m, r, p = 4, 12, 3
    H = [range(2), range(2, 4)]
    grid = list(product(range(m), range(m), range(2)))
    nodes = {slot: i+1 for i, slot in enumerate(grid)}
    left = lambda i, s: 6*i + 1 + s
    right = lambda j, t: 6*j + 3 + t
    marker = lambda i: 6*i
    dummy = lambda i: 6*i+5
    def pad(labels):
        return set(labels) | set(range(24, 24+r-len(labels)))

    def free_face(h):
        return {slot for slot in grid if slot[0] in h and slot[1] in h}

    def measurements(mask):
        return {(slot, s) for slot in grid for s in range(2)
                if left(slot[0], s) in mask and right(slot[1], slot[2]) in mask}

    def point(h, power):
        roots = free_face(h)
        v = {a: nodes[a]**power * prod(nodes[a]-nodes[b] for b in roots) for a in grid}
        assert all((w == 0 if a in roots else w > 0) for a, w in v.items())
        return {a: Q(w, sum(v.values())) for a, w in v.items()}

    occupied = [free_face(h) for h in H]
    assert len(occupied[0] | occupied[1]) >= len(occupied[0])+p
    assert not occupied[0] & occupied[1]
    totals = [0]*4
    for g, h in [(0, 1), (1, 0)]:
        points = [point(H[g], j) for j in range(p)]
        assert rank([[q[a] for a in grid] for q in points]) == p
        diff = sorted(occupied[h]-occupied[g])
        pairs = [i for i in H[h]]
        core = sorted({left(i, s) for i in pairs for s in range(2)}
                      | {right(i, t) for i in pairs for t in range(2)}
                      | {dummy(pairs[0])})
        assert len(core) == 9
        fixed = {marker(i) for i in H[g]}
        tests = [pad([marker(pairs[0]), *b]) for b in combinations(core, 3)]
        assert all(len(mask) == r for mask in tests)
        target = [fixed | {i for i, z in zip(core, bits) if z}
                  for bits in product(range(2), repeat=len(core))]
        for w in target:
            for mask in tests:
                assert loss(len(w & mask)) == loss(len((w-fixed) & mask))
                totals[0] += 1
        for slot in diff:
            i, j, t = slot
            for s in range(2):
                mask = pad([marker(pairs[0]), left(i, s), right(j, t), dummy(pairs[0])])
                assert mask in tests and measurements(mask) == {(slot, s)}
                totals[1] += 1
        for pattern in product(range(2), repeat=len(diff)):
            active = dict(zip(diff, pattern))
            yrows = []
            for q in points:
                # Both slacks over every measured position. At other
                # positions take the midpoint of the interval.
                y = {a: active.get(a, Q(1, 2))*q[a] for a in grid}
                paid = {(a, s): (q[a]-y[a] if s else y[a])
                        for a in grid for s in range(2)}
                assert sum(paid.values()) == 1 and min(paid.values()) == 0
                assert all(paid[a, s] == 0 for a in occupied[g] for s in range(2))
                assert all(paid[a, active[a]] == 0 for a in diff)
                assert sum(paid[a, s] for a in occupied[h] for s in range(2)) > 0
                yrows.append([y[a] for a in diff])
                totals[2] += 1
            assert rank(yrows) == min(p, sum(pattern))
            if sum(pattern) >= p:
                assert rank([[x-y for x, y in zip(row, yrows[0])]
                             for row in yrows[1:]]) == p-1
                totals[3] += 1
    print("Loss comparisons, isolated endpoint masks, normalized points, full affine ranks", totals)


def bounds():
    for v in range(128, 513):
        p = v//128
        h = v//32
        assert 2**(p-1) * sum(comb(v, i)*2**i for i in range(p+h+1)) < 2**(v//2)
        assert sum(comb(v, i) for i in range(p)) < 2**(v//2)
    print("Avoidance bound checks", 2*(513-128))


if __name__ == "__main__":
    fixture()
    bounds()
