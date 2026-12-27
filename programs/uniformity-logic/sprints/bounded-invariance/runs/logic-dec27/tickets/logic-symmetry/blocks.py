"""Finite check of the bijection game on the fixed cubic base K4.

An incidence name (v, w, i) sits in block v on the edge {v,w}.
Only compare induced relational tables and the announced moves.
"""
from itertools import combinations, permutations, product

VERTICES = range(4)
EDGES = tuple(combinations(VERTICES, 2))
NAMES = tuple((v, w, i) for v, w in permutations(VERTICES, 2) for i in (0, 1))


def table(twist):
    marked = set()
    for v in VERTICES:
        neighbors = [w for w in VERTICES if w != v]
        for bits in product((0, 1), repeat=3):
            row = tuple((v, w, i) for w, i in zip(neighbors, bits))
            marked.add((row, sum(bits) % 2 ^ (twist and v == 0)))
    for v, w in EDGES:
        for i, j in product((0, 1), repeat=2):
            marked.add((((v, w, i), (w, v, j)), i ^ j))
    return marked


def translate(flips):
    return {
        (v, w, i): (v, w, i ^ (tuple(sorted((v, w))) in flips))
        for v, w, i in NAMES
    }


def induced(marked, blocks, move):
    return {(tuple(move[x] for x in row), a) for row, a in marked
            if all(x[0] in blocks for x in row)}


def check():
    plain, twisted = table(False), table(True)
    identity = translate(set())
    assert len(plain) == len(twisted) == 56
    states = replies = unsafe = 0
    # All 64 edge flip sets. A usable state has one defective vertex z.
    for mask in range(1 << len(EDGES)):
        flips = {e for i, e in enumerate(EDGES) if mask >> i & 1}
        defects = {v for v in VERTICES if sum(v in e for e in flips) % 2} ^ {0}
        if len(defects) != 1:
            continue
        z, = defects
        old = translate(flips)
        for size in range(3):
            for occupied in combinations(sorted(set(VERTICES) - {z}), size):
                states += 1
                fixed = {x for x in NAMES if x[0] in occupied}
                assert induced(plain, occupied, old) == induced(twisted, occupied, identity)
                # K4 minus at most three vertices is connected. Each block gets
                # its own continuation before any new name is selected.
                next_map = {}
                for block in VERTICES:
                    used = set(occupied) | {block}
                    target = min(set(VERTICES) - used) if block == z else z
                    step = {tuple(sorted((z, target)))} if z != target else set()
                    move = translate(flips ^ step)
                    assert all(move[x] == old[x] for x in fixed)
                    assert induced(plain, used, move) == induced(twisted, used, identity)
                    next_map[block] = move
                announced = {x: next_map[x[0]][x] for x in NAMES}
                assert set(announced.values()) == set(NAMES)
                assert all(announced[x] == old[x] for x in fixed)
                for x in NAMES:
                    replies += 1
                    continuation = next_map[x[0]]
                    assert all(continuation[y] == announced[y] for y in fixed | {x})
                    # Announcing the old map and then taking this same path
                    # can change the image of the newly selected name.
                    unsafe += old[x] != continuation[x]
    assert (states, replies, unsafe) == (224, 5376, 448)
    print(f"K4: {states} states, {replies} replies, {unsafe} old-map mismatches")


if __name__ == "__main__":
    check()
