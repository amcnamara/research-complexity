"""Check the magnification bijection on every cell, including the bottom."""
from itertools import product
from random import Random


def exterior(w):
    board = [bytearray([2])*(2*w+1) for _ in range(w+1)]
    board[0][w-1:w+1] = bytes([0, 1])
    return board


def full(board):
    w = len(board)-1
    faces = {}
    for y in range(w):
        a, b = board[y], board[y+1]
        for x in range(2*w):
            u, v = a[x], b[x+1]
            if u == v:
                continue
            for side, (j, k) in enumerate(((a[x+1], v), (v, b[x]))):
                if u != k and u != j and j != k:
                    faces[x, y, side] = (1 if (j-u) % 3 == 1 else -1)
    assert sum(faces.values()) == 1
    return faces


def check(board):
    old = full(board)
    w = len(board)-1
    for scale in (2, 4, 8):
        big = exterior(w*scale)
        for y in range(1, w*scale):
            for x in range(1, 2*w*scale):
                big[y][x] = board[y//scale][x//scale]
        found = full(big)
        expected = {(scale*(x+1)-1, scale*(y+1)-1, z): c
                    for (x, y, z), c in old.items()}
        assert found == expected
        if w == 72:
            assert all((x//36, y//36) == ((scale*(x+1)-1)//(36*scale),
                                          (scale*(y+1)-1)//(36*scale))
                       for x, y, _ in old)
    return len(old)


if __name__ == "__main__":
    count = 0
    # Test the incidence lemma independently of the divisibility by 36.
    for labels in product(range(3), repeat=3):
        grid = exterior(2)
        grid[1][1:4] = bytes(labels)
        count += check(grid)
    print("tiny boards", 27, "original full faces", count)
    rng = Random(61)
    count = 0
    for mode in range(6):
        grid = exterior(72)
        if mode == 0:
            grid[1][72] = 0  # bottom edge incident to an internal triangle pair
        if mode == 1:
            grid[4][72], grid[5][72] = 1, 0
        if mode >= 2:
            for y in range(1, 72):
                for x in range(1, 144):
                    grid[y][x] = rng.randrange(3)
        count += check(grid)
    print("legal dimensions", 6, "original full faces", count)
