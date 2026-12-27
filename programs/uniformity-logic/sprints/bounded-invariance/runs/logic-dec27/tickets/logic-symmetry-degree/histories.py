"""Exact halts, local payload equations and disconnected witnesses."""
from itertools import product
from math import isqrt


def fixture(t):
    # A two-tape indexed computation. First head reaches the last column,
    # second turns back, revisits written cells and may wait at zero.
    w = t+1
    tapes = [[0]*w, [0]*w]
    heads = [0, 0]
    rows, table = [], {}
    for step in range(w):
        rows.append([(step, tapes[0][j], tapes[1][j], int(j == heads[0]), int(j == heads[1]))
                     for j in range(w)])
        if step == t:
            break
        moves = [1, 1 if step < t//2 else -1 if heads[1] else 0]
        ins = []
        for a in range(2):
            old = tapes[a][heads[a]]
            tapes[a][heads[a]] = 1-old
            heads[a] += moves[a]
            ins.append((old, 1-old, moves[a]))
        table[step] = (step, step+1, ins)
    table[t] = (t, None, None)
    return rows, table


def payload(rows, table):
    # Each iteration reads only a cell, its immediate horizontal neighbors
    # and the cell above it. The first and last flags come from the cuts.
    n = len(rows)
    assert all(len(row) == n for row in rows)
    for i, row in enumerate(rows):
        for j, data in enumerate(row):
            tag = data[0]
            if j and tag != row[j-1][0]:
                return False
            state, nxt, ins = table[tag]
            if i == 0 and (state != 0 or data[1:] != (0, 0, int(j == 0), int(j == 0))):
                return False
            if i+1 == n:
                if ins is not None:
                    return False
                continue
            above = rows[i+1][j]
            if ins is None or table[above[0]][0] != nxt:
                return False
            for shift, (read, write, move) in enumerate(ins):
                here = data[3+shift]
                if here and (data[1+shift] != read or not 0 <= j+move < n):
                    return False
                if above[1+shift] != (write if here else data[1+shift]):
                    return False
                src = j-move
                new = row[src][3+shift] if 0 <= src < n else 0
                if above[3+shift] != new:
                    return False
    return True


def steps():
    changed = 0
    for t in range(13):
        rows, table = fixture(t)
        assert payload(rows, table)
        for row in rows:
            for j, data in enumerate(row):
                for field in range(5):
                    if field == 0 and not t:
                        continue
                    new = list(data)
                    new[field] = (1+data[0]) % (t+1) if not field else data[field] ^ 1
                    row[j] = tuple(new)
                    assert not payload(rows, table)
                    row[j] = data
                    changed += 1
        if t:
            # Duplicate instruction index, mixed across a row or used uniformly.
            table[t+1] = table[0]
            rows[0][0] = (t+1, *rows[0][0][1:])
            assert not payload(rows, table)
            rows[0] = [(t+1, *point[1:]) for point in rows[0]]
            assert payload(rows, table)
            i = table[t+1][2]
            i[0] = (0, 1, -1)
            assert not payload(rows, table)
    print("histories", 13, "single-field changes", changed)


def tick(j, d):
    # Product control counts a turn as the same step as every relay.
    pos = [0]*d
    delta = [1]*d
    for tickno in range(1, (j+2)**d + 2):
        for h in range(d):
            to = pos[h] + delta[h]
            if 0 <= to <= j+1:
                pos[h] = to
                break
            delta[h] *= -1
        else:
            return 2*j+3+tickno
    raise AssertionError


def horizons():
    checks = 0
    for d in (1, 2, 3, 4):
        weights = [0]
        for j in range(1, 9):
            t = tick(j, d)
            assert t == 2*j+3+(j+2)**d
            weights.append((t+1)**2)
        assert all(a < b for a, b in zip(weights, weights[1:]))
        for c in (99, 107, 331):
            sizes = [2*c*x for x in weights]
            for mask in range(256):
                generators = [s for a, s in enumerate(sizes[1:]) if mask >> a & 1]
                sums = {sum(group) for length in (1, 2, 3)
                        for group in product(generators, repeat=length)}
                for j, size in enumerate(sizes):
                    for n in (size-1, size, size+1):
                        if n < 0:
                            continue
                        upto = j-int(n < size)
                        assert any(s <= n for s in sums) == bool(mask & ((1 << upto)-1))
                        checks += 1
            # Even a duplicate of the first size lies outside all single images.
            assert isqrt(2*weights[1])**2 != 2*weights[1]
    print("timers", 32, "unary bound checks", checks)


if __name__ == "__main__":
    steps()
    horizons()
