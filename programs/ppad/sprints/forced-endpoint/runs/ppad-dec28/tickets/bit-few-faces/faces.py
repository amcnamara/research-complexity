"""Small synthetic controls for counts.md. Enumerate every unit cell.

The geometry is fixed at t=2 and R=0. No input description is required.
"""
from collections import Counter
from itertools import product


def empty(m):
    s = 36*m
    w = 2*s
    board = [bytearray([2])*(2*w+1) for _ in range(w+1)]
    board[0][w-1:w+1] = bytes([0, 1])
    return board


def inspect(board):
    w = len(board)-1
    s = w//2
    assert len(board[0]) == 2*w+1
    assert board[0] == bytearray([2])*(w-1)+bytes([0, 1])+bytes([2])*w
    assert set(board[w]) == {2}
    assert all(row[0] == row[-1] == 2 for row in board)
    signs = {(0, 1, 2): 1, (1, 2, 0): 1, (2, 0, 1): 1,
             (1, 0, 2): -1, (0, 2, 1): -1, (2, 1, 0): -1}
    faces = {}
    for y in range(w):
        lo, hi = board[y:y+2]
        for x in range(2*w):
            sw, ne = lo[x], hi[x+1]
            if sw == ne:
                continue
            a = signs.get((sw, lo[x+1], ne), 0)
            b = signs.get((sw, ne, hi[x]), 0)
            if a:
                faces[x, y, 0] = a
            if b:
                faces[x, y, 1] = b

    charges = Counter()
    for (x, y, _), sign in faces.items():
        charges[x//s, y//s] += sign
    assert all(charges.values())  # every occupied box charged at radius zero
    assert sum(charges.values()) == 1
    for side in (0, 1):
        assert len({z > 0 for (a, _), z in charges.items() if a//2 == side}) <= 1

    ports = Counter()
    for i, j in product(range(4), range(2)):
        walk = ([(i*s+k, j*s) for k in range(s)]
                + [((i+1)*s, j*s+k) for k in range(s)]
                + [((i+1)*s-k, (j+1)*s) for k in range(s)]
                + [(i*s, (j+1)*s-k) for k in range(s)])
        labels = [board[y][x] for x, y in walk]
        edges = Counter(zip(labels, labels[1:]+labels[:1]))
        assert edges[0, 1]-edges[1, 0] == charges[i, j]
        ports[i, j] = edges[0, 1]+edges[1, 0]
    return faces, charges, ports


def signed(table):
    m = len(table)
    board = empty(m)
    w = len(board)-1
    mask = m-1
    expected = {(w-1, 0, 0): 1}
    for y in range(1, w):
        i = y//4
        r = table[i & mask]
        bit = 1 if r == 1 else 0
        d, t = i < 3*m, i < 3*m+1
        active = r != 0
        high = not ((y & 2) and t and (not d or active))
        low = (d and bit) ^ (y & 1)
        board[y][w] = 2 if high else low
    for i, r in enumerate(table*3+(-1,)):
        if r:
            expected[w-1, 4*i+2, 0] = -r
            expected[w, 4*i+2, 1] = r
    faces, boxes, ports = inspect(board)
    assert faces == expected
    assert len(faces) == 6*sum(map(abs, table))+3
    assert (boxes[2, 0], boxes[1, 0]) == (3*sum(table)-1, 2-3*sum(table))
    assert set(boxes) == {(1, 0), (2, 0)}
    assert ports[1, 0]+ports[2, 0] == len(faces)
    for x, y, _ in faces:
        b = (x//w == 1) == (boxes[x//(w//2), y//(w//2)] > 0)
        assert b == (sum(table) > 0)
    return len(faces)


def controls(m):
    board = empty(m)
    w = len(board)-1
    for j in range(m):
        board[4*j+3][w-5], board[4*j+4][w-4] = 0, 1
    faces, boxes, ports = inspect(board)
    assert len(faces) == 2*m+1 and boxes == {(1, 0): 1}
    assert sum(ports.values()) == 1

    board = empty(m)
    for y in range(3, 4*m+3):
        board[y][w-1:w+2] = bytes(3)
    for j in range(m):
        board[4*j+4][w] = 1
    faces, boxes, ports = inspect(board)
    assert faces == {(w-1, 0, 0): 1}
    assert ports[2, 0] == 2*m and ports[1, 0] == 2*m+1
    assert sum(ports.values()) == 4*m+1


if __name__ == "__main__":
    cases = ties = total = 0
    for n in range(3):
        for values in product((-1, 0, 1), repeat=2**n):
            total += signed(values)
            cases += 1
            ties += sum(values) == 0
    print("signed tables", cases, "ties", ties, "full triangles", total)
    for size in (1, 2, 3, 4, 7):
        controls(size)
    print("ten separate controls passed")
