"""Exact small controls for comparison.md and layers.md, with pinned geometry."""

from itertools import combinations, product
from math import comb
from pathlib import Path
from subprocess import check_output
from types import ModuleType

PARENT = "a86f577887c6d02b338950c60c9ac9fdab2d8405"
FIXTURE = ("programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/"
           "tickets/bit-few-faces/faces.py")


def geometry():
    src = check_output(["git", "show", f"{PARENT}:{FIXTURE}"],
                       cwd=Path(__file__).resolve().parent)
    module = ModuleType("pinned_geometry")
    exec(compile(src, FIXTURE, "exec"), module.__dict__)
    return module


def groups():
    # Exact enumeration for all support sizes on the two small blocks.
    cases = 0
    for N in range(1, 8):
        domain = range(N)
        for u in range(1, N + 1, 2):
            subs = list(combinations(domain, u))
            masks = [sum(1 << i for i in s) for s in subs]
            hits = [sum(t & x == x for t in masks) for x in range(1 << N)]
            for x, y in product(range(1 << N), repeat=2):
                a, b = x.bit_count(), y.bit_count()
                num = hits[x] * hits[y]
                den = len(subs)**2
                assert num * comb(N, a) * comb(N, b) == den * comb(u, a) * comb(u, b)
                assert num * N**(a+b) <= den * u**(a+b)
                cases += 1
    return cases


def periods(k):
    # Fold (i-1)^j into the two signed coefficient lists.
    u, v = [], []
    x, y = 1, 0
    for j in range(k + 1):
        for z, dst in ((x+y, u), (x-y, v)):
            dst.extend(([1] if z > 0 else [-1]) * (abs(z) * comb(k, j)))
        x, y = -x-y, x-y
    return u, v


def signed_rows(board, rows):
    answers = []
    for row in rows:
        width = 1 << (max(1, len(row))-1).bit_length()
        tab = tuple(row+[0]*(width-len(row)))
        assert board.signed(tab) == 6 * len(row) + 3
        answers.append(sum(row) > 0)
    return tuple(answers)


def inspect():
    board = geometry()
    pairs = 0
    # Three bits per part. Every distribution of the marked count.
    c = 1
    for a, b in product(range(4), repeat=2):
        x, y = signed_rows(board, ([1]*a+[-1]*c, [1]*b+[-1]*c))
        assert (x and y) == (a >= 2 and b >= 2)
        pairs += 1
    for k in range(4):
        x, y = signed_rows(board, periods(k))
        assert (x != y) == bool(k % 2)
        pairs += 1

    # On a singleton layer each of three pairs rejects. The empty set accepts.
    # Build pairs at fixed locations. The initial two slots always fire.
    scores = [(1, 1), (9, -1), (-1, 9), (-5, -5)]
    observed = []
    for x, y in scores:
        values = []
        for z in (x, y):
            B = board.empty(3)
            w = len(B)-1
            delta = (3*z-3)//2
            for i in range(2+abs(delta)):
                a = 4*i+2
                assert a+1 < w//2
                bit = int(i < 2 or delta > 0)
                B[a][w], B[a+1][w] = bit, 1-bit
            faces, boxes, _ = board.inspect(B)
            assert faces[w-1, 0, 0] == 1 and len(faces) == 5+2*abs(delta)
            assert 2*boxes[2, 0]-1 == 3*z
            values.append(boxes[2, 0] > 0)
        observed.append(tuple(values))
    assert observed == [(True, True), (True, False), (False, True), (False, False)]
    return pairs, len(observed)


if __name__ == "__main__":
    print("support inclusion tests", groups())
    print("pairs for counts or parity and for the mean control", inspect())
