"""Incidence checks for the face restrictions. No objective solver."""
from collections import defaultdict
from itertools import combinations, product
from math import comb
from random import Random


def partition(t, shifts):
    return tuple((v+a) % t for a in (0, *shifts) for v in range(t))


def edges(n):
    return list(combinations(range(n), 2))


def quotient(block):
    """Class -1 is internal, all other classes are unordered block pairs."""
    return [-1 if block[i] == block[j] else tuple(sorted((block[i], block[j])))
            for i, j in edges(len(block))]


def respects(classes, w):
    values = {-1: 0}
    return all(values.setdefault(cl, x) == x for cl, x in zip(classes, w))


def check_separation(t, k):
    maps = [partition(t, a) for a in product(range(t), repeat=k)]
    for b, c in combinations(maps, 2):
        comp = list(range(len(b)))
        for mapping in (b, c):
            for i, j in edges(len(mapping)):
                if mapping[i] == mapping[j]:
                    x, y = comp[i], comp[j]
                    comp = [y if u == x else u for u in comp]
        assert len(set(comp)) == 1
    print(t, "blocks,", k, "shifts,", comb(len(maps), 2), "connected joins")


def perturb(classes, walls):
    """A strict exposure, made transverse to every listed wall."""
    indexes = defaultdict(list)
    for j, cl in enumerate(classes):
        indexes[cl].append(j)
    unit = [int(cl == -1) for cl in classes]
    normal = [-x for x in unit]
    # Basis of the orthogonal complement of all directions of the face.
    basis = [(j, None) for j in indexes[-1]]
    for cl, idx in indexes.items():
        if cl != -1:
            basis += [(j, idx[0]) for j in idx[1:]]
    # Use a moment curve with enough integer choices to avoid all roots.
    for t in range(len(walls)*len(basis)+1):
        delta = [0]*len(classes)
        for k, (j, ref) in enumerate(basis):
            delta[j] += t**k
            if ref is not None:
                delta[ref] -= t**k
        # Pick the large coefficient separately to avoid exact cancellation.
        for i in range(len(walls)+1):
            scale = 1 + sum(map(abs, delta)) + i
            u = tuple(scale*x + y for x, y in zip(normal, delta))
            if all(sum(x*y for x, y in zip(u, w)) != 0 for w in walls):
                return u
    raise AssertionError("unavoidable wall")


def full_face():
    t, k = 3, 2
    blocks = [partition(t, a) for a in product(range(t), repeat=k)]
    classes = list(map(quotient, blocks))
    # Each wall belongs to exactly one of the first eight direction spaces.
    walls = [tuple(int(cl == (0, 1)) for cl in cls) for cls in classes[:-1]]
    assert [sum(respects(cls, w) for cls in classes) for w in walls] == [1]*8
    assert [cls for cls in classes if not any(respects(cls, w) for w in walls)] == classes[-1:]
    # Add one final wall. This particular list of faces is now exhausted.
    final = tuple(int(cl == (1, 2)) for cl in classes[-1])
    assert all(any(respects(cls, w) for w in walls + [final]) for cls in classes)
    cls = classes[-1]
    # Include ordinary single-coordinate comparisons.
    names = blocks[-1]
    order = len(names)
    walls += [tuple(int(j == i) for j in range(len(cls))) for i in range(len(cls))]
    u = perturb(cls, walls)
    selected = set()
    for x in product((0, 1), repeat=order):
        equal = all(x[i] == x[names[i]] for i in range(order))
        v = tuple(x[i] ^ x[j] for i, j in edges(order))
        score = sum(a*b for a, b in zip(u, v))
        assert score <= 0 and (score == 0) == equal
        if equal:
            selected.add(tuple(x[i] ^ x[j] for i, j in edges(t)))
    assert len(selected) == 2**(t-1)
    assert all(sum(a*b for a, b in zip(u, w)) for w in walls)
    print("9 faces, 8 targeted directions, all 512 assignments checked")
    # Two distinct shifts modulo four can preserve parity.
    composite = tuple((i-j) % 2 for i, j in edges(8))
    assert any(composite)
    assert all(respects(quotient(partition(4, (shift,))), composite) for shift in (0, 2))
    print("Composite collision witnessed for shifts 0 and 2 modulo 4")


def shared_derivatives():
    """A reconvergent signed calculation with a tied second maximum."""
    rng = Random(123)
    ties = 0
    for _ in range(256):
        # The first maximum is strict. Its output feeds both second branches.
        l, r, b, c = (rng.randint(-4, 4) for _ in range(4))
        if l == r:
            r += 1
        m = max(l, r)
        if rng.randrange(2):
            c = b + 3*m
        p, q = b + 2*m, c - m
        ties += int(p == q)
        for dl, dr, db, dc in product((-1, 0, 1), repeat=4):
            dm = dl if l > r else dr
            dp, dq = db + 2*dm, dc - dm
            d = (max(dp, dq) if p == q else dp if p > q else dq) - 2*dm
            scale = 32
            changed = max(scale*l+dl, scale*r+dr)
            exact = max(scale*b+db+2*changed, scale*c+dc-changed) - 2*changed
            assert d == exact - scale*(max(p, q) - 2*m)
    assert ties > 0
    print("Signed derivative:", 256*81, "comparisons,", ties, "tied bases")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    for p, k in ((2, 3), (3, 2), (5, 2), (7, 2)):
        check_separation(p, k)
    full_face()
    shared_derivatives()
