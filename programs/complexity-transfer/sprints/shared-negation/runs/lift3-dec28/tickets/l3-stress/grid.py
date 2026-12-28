"""Check two small fixed affine layouts on the actual binary torus."""
from itertools import product

SIDE = 11
ORIGINS = [(1, 1), (1, 6)]
MATRIX = ((1, 0, 1, 0), (1, 1, 0, 0), (0, 0, 1, 1))
TARGET = (1, 0, 0)
VERTICES = tuple(product(range(SIDE), repeat=2))
EDGES = {(w, a) for w in VERTICES for a in (0, 1)}


def incident(w):
    y, x = w
    return (((y,(x-1) % SIDE), 1), (w, 1), (((y-1) % SIDE, x), 0), (w, 0))


def port(w, bits):
    """None for absent, -1 for always present, otherwise an input index."""
    left, right, up, down = bits
    for k, (y, x) in enumerate(ORIGINS):
        i, j = w[0]-y, w[1]-x
        if 0 <= j < 4 and 0 <= i <= 3:
            if i == 3:
                if left or right or down:
                    return None
                return 4*k+j if up else -1
            if (j == 0 and left) or (j == 3 and right):
                return None
            if (up != down if i else up != 0):
                return None
            return -1 if left ^ right ^ (MATRIX[i][j] & down) == (TARGET[i] if j == 3 else 0) else None
    return None if any(bits) else -1


PORTS = {w: {z: key for z in product(range(2), repeat=4)
             if (key := port(w, z)) is not None} for w in VERTICES}


def fill(k, enabled):
    """Use a specified pair of equal column coefficients."""
    y, x = ORIGINS[k]
    coefficients = (1, 1, 0, 0) if enabled[0] and enabled[1] else (0, 0, 1, 1)
    ones = set()
    for i, row in enumerate(MATRIX):
        partial = 0
        for j, z in enumerate(coefficients):
            w = y+i, x+j
            if z:
                ones.add((w, 0))
            partial ^= z & row[j]
            if j < 3 and partial:
                ones.add((w, 1))
        assert partial == TARGET[i]
    return ones


def cover(k, enabled):
    """Select equations annihilating present columns, then move the odd charge."""
    y, x = ORIGINS[k]
    choices = (1, enabled[0], enabled[2])
    slope, offset = set(), set()
    for j in range(4):
        partial = 0
        for i, take in enumerate(choices):
            w = y+i, x+j
            if take and j < 3:
                slope.add((w, 1))
            partial ^= take & MATRIX[i][j]
            if partial:
                slope.add((w, 0))
        assert not (partial and enabled[j])
    offset.update(((i, 0), 0) for i in range(y))
    offset.update(((y, j), 1) for j in range(x+3))
    assert slope | offset <= EDGES
    return {e: (int(e in offset), int((e in offset) != (e in slope))) for e in EDGES}


def check():
    assert all(len(set(incident(w))) == 4 and set(incident(w)) <= EDGES for w in VERTICES)
    num_yes = num_no = tests = 0
    for flags in product((0, 1), repeat=8):
        p = flags + (1,)
        blocks = flags[:4], flags[4:]
        ok = [a and b or c and d for a, b, c, d in blocks]
        if all(ok):
            num_yes += 1
            ones = set.union(*(fill(k, z) for k, z in enumerate(blocks)))
            for w in VERTICES:
                bits = tuple(int(e in ones) for e in incident(w))
                assert p[PORTS[w][bits]]
        for k, good in enumerate(ok):
            if good:
                continue
            num_no += 1
            tables = cover(k, blocks[k])
            for w in VERTICES:
                for bits, key in PORTS[w].items():
                    if p[key]:
                        tests += 1
                        assert sum(tables[e][b] for e, b in zip(incident(w), bits)) % 2 == (w == (0, 0))
    print("settings 256, coherent", num_yes, "covers", num_no, "enabled tuples checked", tests)
    assert (num_yes, num_no) == (49, 288)


if __name__ == "__main__":
    check()
