"""Finite checks of variable directions, the face condition, and two incidences."""

from functools import reduce
from itertools import product
from operator import or_

from check import sub, bounds
from squares import positive, marked, faces


def requested(w, image, triples):
    # Every step from the starting word to the hole is individually possible.
    out = []
    for mask, missing, tr in triples:
        y = tr[0]
        hole = y ^ mask
        if missing:
            if any(sub(x, y) and sub(hole, x | image[x]) for x in w):
                out.append(tr)
        elif any(sub(y, x) and sub(x & image[x], hole) for x in w):
            out.append(tr)
    return out


def joint(w, x, b, bits):
    return sum(i for i in bits if (x | i in w if i & b else x & ~i not in w))


def choices(w, extended, bits):
    """Count passing lower tuples. Check a resulting wire for each."""
    lo, hi = bounds(w)
    left = right = w
    if not extended:
        left, right = lo, hi
    count = 0
    for tau in product(*[[p for p in lo if sub(p, y)] for y in right]):
        z = {x: reduce(or_, (p for p, y in zip(tau, right) if sub(x, y)), 0)
             for x in w}
        if any(not any(sub(x | z[x], q) for q in hi) for x in left):
            continue
        count += 1
        for x in w:
            r = joint(w, x, z[x], bits)
            assert r in w
            if extended:
                assert z[x] == r
                assert all(y in w for y in faces(x, r))
    return count


def packs(w, r, bits):
    # Every marked cube includes its missing corner. Count a lower and
    # an upper side separately. Greedy packings use all requested failures.
    costs = 0
    for upper in (True, False):
        used, masks = set(), set()
        count = 0
        def before(x, y):
            return sub(x, y) if upper else sub(y, x)
        for x in w:
            limit = x | r[x] if upper else x & r[x]
            if limit in w:
                continue
            holes = [y for y in faces(x, limit) if y not in w]
            z = min(holes, key=lambda y: (x ^ y).bit_count())
            cube = set(faces(x, z))
            assert len(cube) >= 4 and cube - {z} <= set(w)
            if used.isdisjoint(cube):
                count += 1
                used.update(cube)
                masks.update(z ^ i for i in bits if (z ^ i) in w and before(z ^ i, z))
        assert len(masks) <= len(bits) * count
        for x in w:
            if (x | r[x] if upper else x & r[x]) not in w:
                assert any(before(x, z) for z in masks)
        costs += count
    return costs


def small(n):
    words = range(1 << n)
    bits = [1 << i for i in range(n)]
    inc = positive(n)
    ws = sorted({tuple(sorted(d-a)) for a in inc for d in inc if a <= d})
    # On each word store the zero positions of an increasing vector.
    directions = [tuple(sum(i for i, f in zip(bits, fs) if x not in f) for x in words)
                  for fs in product(inc, repeat=n)]
    maps = passed = fixed = repairs = feasible = packed = 0
    for w in ws:
        triples = list(marked(w, bits))
        moves = {(x, b): joint(w, x, b, bits) for x in w for b in words}
        images = {tuple(moves[x, b[x]] for x in w) for b in directions}
        maps += len(images)
        whole = every = False
        for values in images:
            r = dict(zip(w, values))
            whole |= all(y in w for y in values)
            ok = all(all(z in w for z in faces(x, r[x])) for x in w)
            assert ok == all(x | r[x] in w and x & r[x] in w for x in w)
            active = requested(w, r, triples)
            assert ok == (not active)
            passed += ok
            if not ok:
                packed += packs(w, r, bits)
            every |= ok
            cover = set()
            for triple in active:
                if cover.isdisjoint(triple):
                    cover.update(triple)
            for x in w:
                if x | r[x] not in w:
                    assert any(sub(x, z) for z in cover)
                    repairs += 1
                if x & r[x] not in w:
                    assert any(sub(z, x) for z in cover)
                    repairs += 1
        assert whole == bool(choices(w, False, bits))
        assert every == bool(choices(w, True, bits))
        feasible += every
        fixed += any(all(all(y in w for y in faces(x, moves[x, b])) for x in w)
                     for b in words)
    print(f"{n} bits: {len(ws)} pivotal sets, {len(directions)} directions/set, "
          f"{maps} maps, {passed} pass all faces, {repairs} failed sides covered, "
          f"{packed} cubes packed by side, {fixed} sets with constant choices, "
          f"{feasible} with variable choices")


def cyclic():
    bits = [1, 2, 4]
    b = {x: 7 ^ ((x >> 1) | ((x & 1) << 2)) for x in range(8)}
    for w in (range(1, 7), range(7)):
        r = {x: joint(w, x, b[x], bits) for x in w}
        holes = list(marked(w, bits))
        assert not any(b[tr[0]] & ij == v for ij, v, tr in holes)
        active = requested(w, r, holes)
        assert len(active) == (0 if 0 not in w else 3)
        print("cyclic rule:", sorted(w), "images", list(r.values()), "active", len(active))


def separation():
    # Last three bits indicate the pairs AB, AE, BE.
    cols = [3 | 16 | 32, 5 | 16 | 64, 9, 7, 14 | 32 | 64]
    w = [x for x in range(128) if x & 15 and any(sub(x, q) for q in cols)]
    lo, hi = bounds(w)
    assert lo == [1, 2, 4, 8] and set(hi) == set(cols)
    choices_by_col = [[p for p in lo if sub(p, q)] for q in cols]
    passing = []
    for tau in product(*choices_by_col):
        def possible(x):
            return any(sub(x, u) and all(sub(p, u) for p, q in zip(tau, cols)
                                        if sub(x, q)) for u in cols)
        if all(map(possible, lo)):
            passing.append(tuple(p.bit_length()-1 for p in tau))
            assert any(not possible(x) for x in (16 | 1, 32 | 2, 64 | 4))
    assert passing == [(0, 0, 3, 0, 1), (0, 0, 3, 0, 2),
                       (1, 2, 0, 1, 3), (1, 2, 0, 2, 3)]
    assert choices(w, False, [1 << i for i in range(7)]) == 4
    print("7 bits:", len(w), "pivots, 72 lower tuples, whole-cube choices", passing,
          "all fail a pair")


if __name__ == "__main__":
    for n in range(1, 4):
        small(n)
    cyclic()
    separation()
