"""Combinatorial replacement around one reading. Coordinates local to the window.

A flag vertex is named by its old simplex, a sorted tuple of old vertices
in units of 1/12 of a grid edge. No affine embedding of the new tetrahedra
in the old chart is intended. Run with --emit to print the complete patch.
"""

import argparse
from itertools import permutations, product
import json


SCALE = 12
POLES = ((0, 0, -3), (7, 0, 0), (-7, 0, 0))


def vertex(pt):
    return (tuple(SCALE*i for i in pt),)


def sectors():
    """Unit cube lower corners, ordered from the back to the right, then left."""
    blocks = [set(), set(), set()]
    for x, y, z in product(range(-8, 8), range(-1, 1), range(-4, 4)):
        if -6 <= x < 6 and -2 <= z < 2:
            continue
        h = 1 if z >= 0 else 0 if x >= 0 else 2
        blocks[h].add((x, y, z))
    return blocks


def mean(points):
    return tuple(sum(row)//len(points) for row in zip(*points))


def cyclic_pairs(items):
    return zip(items, items[1:] + items[:1])


def exposed(block):
    """Old triangles before flag subdivision, with x active at both steps."""
    for cell in sorted(block):
        for axis, step in product(range(3), (-1, 1)):
            other = list(cell)
            other[axis] += step
            if tuple(other) in block:
                continue
            i, j = (axis + 1) % 3, (axis + 2) % 3
            square = []
            for a, b in ((0, 0), (1, 0), (1, 1), (0, 1)):
                pt = list(cell)
                pt[axis] += int(step > 0)
                pt[i] += a
                pt[j] += b
                square.append(tuple(SCALE*q for q in pt))
            # On z-normal faces the two diagonals cut the x,y square.
            pieces = ([a, b, mean(square)] for a, b in cyclic_pairs(square)) if axis == 2 else [square]
            for face in pieces:
                for a, b in cyclic_pairs(face):
                    yield tuple(sorted((a, b, mean(face))))


def flags(block):
    for face in exposed(block):
        for a, b, c in permutations(face):
            yield (a,), tuple(sorted((a, b))), face


def patch():
    blocks = sectors()
    faces = [list(flags(block)) for block in blocks]
    keys = sorted({v for row in faces for tri in row for v in tri})
    ids = {v: i for i, v in enumerate(keys)}
    poles = [ids[vertex(pt)] for pt in POLES]

    def indices(tris):
        return [tuple(sorted(ids[v] for v in tri)) for tri in tris]

    sides = [indices(row) for row in faces]
    pieces = []
    for p, row in zip(poles, sides):
        pieces.append([tuple(sorted((p,) + tri)) for tri in row if p not in tri])
    outer = indices(flags(set.union(*blocks)))
    return dict(scale=SCALE, old_simplices=keys, outer=outer,
                sectors=pieces, positive_cycle=poles + poles[:1])


if __name__ == "__main__":
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("--emit", action="store_true")
    data = patch()
    if args.parse_args().emit:
        print(json.dumps(data, separators=(",", ":")))
    else:
        print("vertices", len(data["old_simplices"]), "outside triangles", len(data["outer"]),
              "tetrahedra by sector", [len(row) for row in data["sectors"]],
              "cycle", data["positive_cycle"])
