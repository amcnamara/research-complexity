"""Finite certificate for uncut rows, and tests against the pinned product rule."""
from hashlib import sha256
from itertools import product
from pathlib import Path
import sys

base = Path(__file__).resolve().parents[1] / "l2-balance-scale"
assert sha256((base/"controls_scale.py").read_bytes()).hexdigest() == (
    "cafaa5f77bf1a240dedecf076495cf65bebee413874cac0f8115a5cbb95a96a6")
sys.path.insert(0, str(base))
from controls_scale import compile_rows, shortcut, digits, Letter, rule


def certificate():
    """A complete period on each side. No bound on the exponents assumed."""
    M = 512*243*17*641
    assert pow(2, 9+5184, M) == pow(2, 9, M)
    assert pow(3, 5+640, M) == pow(3, 5, M)
    A = {pow(2, t, M) for t in range(9, 9+5184)}
    B = {pow(3, t, M) for t in range(5, 5+640)}
    assert (len(A), len(B)) == (5184, 640)
    for distance in range(-20, 21):
        assert all((y+distance) % M not in A for y in B)
    # If one exponent is small the other is small too.
    assert 3**6 > 2**8+20 and 2**7 > 3**4+20
    assert 13*20*3**5 == 63180
    print("uncut certificate", M, len(A), len(B), "41 signed differences")


def sign(x):
    return int(x > 0)-int(x < 0)


def auxiliary_loss(rows, k, extra):
    # Row 6 writes one on the old tape, moves the timer right and targets halt.
    # After this tick keep every old read correct and omit exactly the new head.
    trace = [(6, (0, 0), ((), ()))]
    state = rows[6][1]
    for aux in [0]*(k+1)+[2]+[1]*extra+[2, 2]:
        tag, = [i for i, (u, _, ops) in enumerate(rows)
                if u == state and tuple(x for x, _, _ in ops) == (1, aux)]
        trace.append((tag, (0, -1), ((1,), (2,))))
        state = rows[tag][1]
    assert state == 3
    trace.append((len(rows), (0, -1), ((1,), (2,))))
    return trace


def rectangle(rows, trace, diff):
    height = len(trace)
    width = height+diff
    geometry = digits(width, height)
    grid = []
    for j, (tag, heads, tapes) in enumerate(trace):
        row = []
        for i in range(width):
            value = sign(i-j-diff)
            if diff == 2 and j == 0 and i < 2:
                value = i
            data = (tag, *(t[i] if i < len(t) else 0 for t in tapes),
                    *(int(x == i) for x in heads))
            row.append(Letter(i == 0, j == 0, value, geometry[j][i], data))
        grid.append(row)
    table = dict(enumerate(rows))
    table[len(rows)] = (3, None, None)
    check = rule(table)
    failures = set()
    for j in range(height):
        for i in range(width):
            try:
                check(grid[j][i], grid[j][i-1], grid[j][(i+1) % width],
                      grid[j-1][i], grid[(j+1) % height][i])
            except ValueError:
                failures.add((i, j))
    assert failures == ({(1, 0)} if diff == 2 else {(0, 0)})
    return width*height


def rectangles():
    cells = cases = 0
    for k in (1, 2, 5, 12, 50):
        rows = compile_rows(k)
        for extra in (0, 1, 17):
            for diff in (0, 1, 2):
                trace = (auxiliary_loss if diff == 2 else shortcut)(rows, k, extra)
                cells += rectangle(rows, trace, diff)
                cases += 1
    print("projected rectangles", cases, "cells", cells)


def test_signs():
    # Remove all tests at a single position of a line segment, including
    # the sign comparison to the next cell. Also test an uncut cycle.
    pairs = {(-1, -1), (-1, 0), (0, 1), (1, 1)}
    count = 0
    for n in range(1, 8):
        for word in product((-1, 0, 1), repeat=n):
            bad = {i for i in range(n-1) if word[i:i+2] not in pairs}
            cyclic = bad | ({n-1} if (word[-1], word[0]) not in pairs else set())
            cut = bad | ({0} if word[0] > 0 else set()) | ({n-1} if word[-1] < 0 else set())
            zeros = word.count(0)
            if not cut:
                assert zeros == 1
            if not cyclic:
                assert zeros == 0
            if len(cut) <= 1:
                assert zeros <= 2
            if len(cyclic) <= 1:
                assert zeros <= 1
            count += 1
    print("sign words", count)


def offsets():
    # A relaxation of the ledger, deliberately allowing residue-compatible
    # clean sums and arbitrary silent geometries. Check necessary implications.
    cases = 0
    for c in range(3, 18, 2):
        L = 4*c+1
        K = (L+1)**2
        B = (c-1)//2
        for h in range(c):
            N = c*K+h
            for m in range(K-3, K+4):
                for a in range(4*c):
                    spare = 2*N+a-2*c*m
                    if spare < 1:
                        continue
                    for z in range(1, spare+1):
                        r = spare-z
                        s = int(z == 1)
                        for f in (0, c-1, c, 2*c-2):
                            if f == 0 and (a == 0 or (m-a) % L):
                                continue
                            if (f == c-1 and a < 1) or (f == 2*c-2 and a < 2):
                                continue
                            e = N-c*m+a+f-s
                            cases += 1
                            if e > 2*c-2:
                                continue
                            assert e >= 0 and f < 2*c-2
                            if f == 0:
                                assert m == K and a == 1
                                continue
                            x = e-(c-1)
                            assert x >= 0 and r <= 2*c-2
                            assert m == K and h <= x or m == K+1 and c-h <= x
                            if h == B:
                                assert x >= B
                            if m == K+1:
                                assert 2*(c-h)+1 <= a <= x+(c-h)+1
                                assert z+r == a-2*(c-h)
                            # Cost after allocating the optimal number of isolates.
                            assert N-c*m+a+f-int(spare != 2) <= e or r == 1
    print("offset ledgers", cases)


if __name__ == "__main__":
    certificate()
    test_signs()
    rectangles()
    offsets()
