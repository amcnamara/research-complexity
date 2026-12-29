"""Bit-preserving replacement, literal face accounting and the size filter."""

from fractions import Fraction as Q
from itertools import product
from math import comb, prod
from pathlib import Path
from subprocess import check_output
from types import ModuleType


def geometry():
    rev = "a86f577887c6d02b338950c60c9ac9fdab2d8405"
    path = ("programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/"
            "tickets/bit-few-faces/faces.py")
    source = check_output(["git", "show", rev+":"+path],
                          cwd=Path(__file__).resolve().parent)
    board = ModuleType("geometry")
    exec(compile(source, path, "exec"), board.__dict__)
    return board


def replace(row, signs, d):
    out = list(row)
    for terms in product(signs, repeat=2*d):
        for term in row+row+(1,):
            out.append(prod(terms)*term)
    u, n = sum(map(abs, row)), sum(map(abs, signs))
    assert sum(map(abs, out)) == u+n**(2*d)*(2*u+1)
    z = 2*sum(row)+1
    assert 2*sum(out)+1 == z*(1+2*sum(signs)**(2*d))
    return out


def transformations():
    count = 0
    for row, signs, d in product(product((-1, 0, 1), repeat=3),
                                 product((-1, 0, 1), repeat=3), (1, 2)):
        replace(row, signs, d)
        count += 1
    return count


def seams():
    board = geometry()
    count = 0
    for old, signs in product((-1, 0, 1), product((-1, 0, 1), repeat=2)):
        words = replace((old,), signs, 1)
        width = 1 << (len(words)-1).bit_length()
        words += [0]*(width-len(words))
        grid = board.empty(width)
        w = len(grid)-1
        expected = {(w-1, 0, 0): 1}
        for i, sign in enumerate(words*3+[1, 1]):
            if sign:
                y = 4*i+2
                bit = int(sign > 0)
                grid[y][w], grid[y+1][w] = bit, 1-bit
                expected[w-1, y, 0] = -sign
                expected[w, y, 1] = sign
        faces, boxes, ports = board.inspect(grid)
        assert expected == faces
        assert len(faces) == 6*sum(map(abs, words))+5 == ports[1, 0]+ports[2, 0]
        assert set(boxes) == {(1, 0), (2, 0)}
        assert 2*boxes[2, 0]-1 == 3*(1+2*sum(signs)**2)*(2*old+1)
        for x, y, _ in faces:
            assert ((x >= w) == (boxes[x//(w//2), y//(w//2)] > 0)) == (old >= 0)
        count += 1
    return count


def slices():
    tests = 0
    for r in range(2, 66):
        for a in range(1, r//2+1):
            p = [Q(comb(a, i)*comb(r-a, i), comb(r, a)) for i in range(a+1)]
            assert sum(p) == 1
            # The same match expansion as in the text, with base 1/3.
            assert sum(t*Q(1, 3)**i for i, t in enumerate(p)) <= Q(2, 3)**a
            tests += 1
    return tests


def sizes():
    tests = 0
    for n in range(1, 19):
        evens = range(0, n+1, 2)
        for selector in range(1 << len(evens)):
            T = {j for i, j in enumerate(evens) if selector & (1 << i)}
            for t in range(n+1):
                a = prod((t-i)**2 for i in T)
                for x, y in ((-3, -5), (1, -1), (-5, 9)):
                    signs = (1+2*a*x > 0, 1+2*a*y > 0)
                    assert all(signs) == (t in T)
                    assert all(signs) == (t % 2 == 0) or (t % 2 == 0 and t not in T)
                    tests += 1
    return tests


if __name__ == "__main__":
    print("transformations", transformations(), "slices", slices(), "size cases", sizes())
    print("full seam boards", seams())
