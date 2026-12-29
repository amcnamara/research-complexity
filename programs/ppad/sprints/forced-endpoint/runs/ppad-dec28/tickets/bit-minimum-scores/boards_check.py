"""Finite word, sign, size, layer-mean and full-face checks for boards.md."""

from fractions import Fraction as Q
from itertools import product
from math import prod
from pathlib import Path
from subprocess import check_output
from types import ModuleType


def constant(x):
    return max(0, x), max(0, -x)


def add(*parts):
    return tuple(map(sum, zip(*parts)))


def multiply(*parts):
    a, b = 1, 0
    for c, d in parts:
        a, b = a*c+b*d, a*d+b*c
    return a, b


def signed(pair):
    return pair[0]-pair[1]


def word_tests():
    # Two blocks, M=n. First component counts positive active words,
    # second counts negative active words. Retain cancellations.
    n = 8
    centers = (3, 4, 5, 6)
    count = 0
    for N in range(1, 7):
        R = n*n*N
        for i, j in product(range(N+1), repeat=2):
            L = add(multiply(constant(n), (i, N-i)), (j, N-j))
            square = multiply(L, L)
            l = N*(n+1)
            J = (n*(2*i-N)+2*j-N)**2
            assert (signed(square), sum(square)) == (J, l*l)
            C = add(constant(1), multiply(constant(8), square), constant(-10*R))
            G = add(constant(1+14*R), multiply(constant(-2), square))
            W = add(constant(1), multiply(constant(2), square))
            B = [add(constant(1+2*x*x*R), multiply(constant(-2), square))
                 for x in centers]
            f = multiply(constant(-1), C, *B[:2])
            g = multiply(W, C, G, *B[2:])
            assert signed(f) == -(1+8*J-10*R)*prod(
                1+2*(x*x*R-J) for x in centers[:2])
            assert signed(g) == (1+2*J)*(1+8*J-10*R)*(1+14*R-2*J)*prod(
                1+2*(x*x*R-J) for x in centers[2:])
            c = 1+8*l*l+10*R
            V = [1+2*x*x*R+2*l*l for x in centers]
            assert sum(f) == c*prod(V[:2])
            assert sum(g) == (1+2*l*l)*c*(1+14*R+2*l*l)*prod(V[2:])
            for mask, r in product(range(1 << (n//2+1)), range(n+1)):
                sizes = [a for a in range(0, n+1, 2) if mask >> (a//2) & 1]
                A = multiply(*[(r, a) for a in sizes for _ in range(2)])
                P = [multiply(A, v) for v in (f, g)]
                assert signed(A) == prod((r-a)**2 for a in sizes)
                assert sum(A) == prod((r+a)**2 for a in sizes)
                for p, v in zip(P, (f, g)):
                    assert sum(p) == sum(A)*sum(v)
                assert all(1+2*signed(p) > 0 for p in P) == (r in sizes)
                count += 1
    return count


def sign_tests():
    count = 0
    for R in range(1, 13):
        for J in range(70*R+1):
            y = Q(J, R)
            C, G = 1+8*J-10*R, 1+14*R-2*J
            a, b, c, d = (1+2*(x*x*R-J) for x in (3, 4, 5, 6))
            f, g = -C*a*b, (1+2*J)*C*G*c*d
            assert (f > 0) == (y < Q(5, 4) or 9 < y <= 16)
            assert (g > 0) == (Q(5, 4) <= y <= 7 or 25 < y <= 36)
            assert f*g and not (f > 0 and g > 0)
            count += 1
    return count


def mean_tests():
    # Normal even moments by pairing. Coefficients are in y = Z^2.
    def times(a, b):
        z = [0]*(len(a)+len(b)-1)
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                z[i+j] += x*y
        return z

    def mean(a):
        return sum(c*prod(range(1, 2*i, 2)) for i, c in enumerate(a))

    f = [Q(5, 4), -1]
    g = times([0, -Q(5, 4), 1], [7, -1])
    values = [mean(p) for p in (f, g, times(f, g))]
    assert values == [Q(1, 4), 1, Q(35, 4)]
    return values


def geometry():
    rev = "a86f577887c6d02b338950c60c9ac9fdab2d8405"
    path = ("programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/"
            "tickets/bit-few-faces/faces.py")
    source = check_output(["git", "show", rev+":"+path],
                          cwd=Path(__file__).resolve().parent)
    board = ModuleType("geometry")
    exec(compile(source, path, "exec"), board.__dict__)
    return board


def seam_tests():
    board = geometry()
    seen = []
    for words in product((-1, 0, 1), repeat=4):
        grid = board.empty(len(words))
        w = len(grid)-1
        expected = {(w-1, 0, 0): 1}
        for i, sign in enumerate(words*3+(1, 1)):
            if sign:
                y = 4*i+2
                bit = int(sign > 0)
                grid[y][w], grid[y+1][w] = bit, 1-bit
                expected[w-1, y, 0] = -sign
                expected[w, y, 1] = sign
        faces, boxes, ports = board.inspect(grid)
        assert faces == expected
        assert set(boxes) == {(1, 0), (2, 0)}
        assert len(faces) == 6*sum(map(abs, words))+5 == ports[1, 0]+ports[2, 0]
        assert boxes[2, 0] == 3*sum(words)+2 == 1-boxes[1, 0]
        for x, y, _ in faces:
            assert ((x >= w) == (boxes[x//(w//2), y//(w//2)] > 0)) == (sum(words) >= 0)
        seen.append((boxes[2, 0] > 0, sum(words)))
    for (first, x), (second, y) in product(seen, repeat=2):
        assert (first and second) == (1+2*x > 0 and 1+2*y > 0)
    return len(seen), len(seen)**2


if __name__ == "__main__":
    print("active words and sizes", word_tests())
    print("signs and ties", sign_tests())
    print("limiting means", mean_tests())
    print("full boards and pairs", seam_tests())
