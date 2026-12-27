"""Reproduce the three-row composition controls with python3 -B replay.py.

The head coordinates are used by the simulation harness and its assertions.
The two transition functions see only finite control, bit and current cell.
"""

from collections import Counter, defaultdict
from itertools import combinations, product
from random import Random

DATA = (0, 2, 3, 4, 5)
SEP = 511
LEFT, RIGHT = -1, -2
DIR = (1, -1, 1, 1)


def ports(t):
    return (t >> 6, (t >> 3) & 7, t & 7)


def valid(t):
    return all(op in DATA for op in ports(t))


def encode(rows, tail='0'):
    return ''.join(''.join(f'{t:09b}' for t in row) + '111111111' for row in rows) + tail


def mirror(row, tail='0'):
    return encode((row, row[::-1], row), tail)


# First bit, phase, buffer, have data, toggle due. Phase 3 copies literally
# once a possible toggle is discharged, or after any permanent failure.
INITIAL_P = (True, 0, '', False, False)
COPY = (False, 3, '', False, False)


def producer(st, bit, cell):
    start, row, buf, have, toggle = st
    if row == 3:
        return COPY, cell, 1, str(int(bit) ^ toggle)
    buf += bit
    if start:
        return (False, row, buf, have, False), LEFT, 1, bit
    if len(buf) < 9:
        return (False, row, buf, have, False), cell, 0, bit
    t = int(buf, 2)
    if t == SEP:
        if not have or (row == 1 and cell != LEFT) or (row == 2 and cell != RIGHT):
            return COPY, cell, 0, bit
        new = (False, row + 1, '', False, row == 2)
        return new, RIGHT if row == 0 else cell, (-1, 1, 0)[row], bit
    if not valid(t) or (row != 0 and cell != t):
        return COPY, cell, 0, bit
    return (False, row, '', True, False), t, DIR[row], bit


# Row, buffer, have data, empty, pending pop. Row 3 expects the flag,
# row 4 accepts just zero padding. A dead state drains the input.
INITIAL_D = (0, '', False, True, None)
DEAD = (-1, '', False, True, None)
PAD = (4, '', False, True, None)


def consumer(st, bit, cell):
    row, buf, have, empty, pending = st
    if row < 0:
        return DEAD, cell, 0
    if row >= 3:
        return (PAD if bit == ('1' if row == 3 else '0') else DEAD), cell, 0
    buf += bit
    if pending is not None:
        assert len(buf) == 1 and cell is not None
        if pending != cell[0]:
            return DEAD, cell, 0
        empty = cell[1]
        cell = None
    if len(buf) < 9:
        return (row, buf, have, empty, None), cell, 0
    t = int(buf, 2)
    if t == SEP:
        if not have or not empty:
            return DEAD, cell, 0
        return (row + 1, '', False, True, None), cell, 0
    if not valid(t):
        return DEAD, cell, 0
    op = ports(t)[row]
    if op == 0:
        return (row, '', True, empty, None), cell, 0
    if (op in (2, 3)) != (row == 1):
        return (row, '', True, False, None), (op & 1, empty), 1
    if empty:
        return DEAD, cell, 0
    return (row, '', True, False, op & 1), cell, -1


def run_producer(x):
    tape, st, j = {}, INITIAL_P, 0
    tracks = [defaultdict(str) for _ in DIR]
    sent = []
    for bit in x:
        phase = st[1]
        st, tape[j], step, out = producer(st, bit, tape.get(j))
        sent.append(out)
        tracks[phase][j] += out
        assert len(tracks[phase][j]) <= 9
        # A separator is emitted on the old pass and the same step turns.
        assert step in (0, DIR[phase]) or (phase < 2 and st[1] == phase+1 and step == DIR[phase+1])
        j += step
        assert j >= 0
    # Marker-only emission, deliberately sweeping the whole visited interval.
    upper = max(tape, default=0)
    assert upper <= len(x)
    replayed = ''.join(t.get(k, '') for t, direction in zip(tracks, DIR)
                       for k in (range(upper + 1) if direction == 1 else range(upper, -1, -1)))
    sent = ''.join(sent)
    assert replayed == sent and len(sent) == len(x)
    return sent


def run_consumer(y):
    tape, st, j = {}, INITIAL_D, 0
    for bit in y:
        st, tape[j], step = consumer(st, bit, tape.get(j))
        assert abs(step) <= 1
        j += step
        assert j >= 0
    return st == PAD


def stack_ok(ops):
    stack = []
    for op in ops:
        if op in (2, 3):
            stack.append(op - 2)
        if op in (4, 5) and (not stack or stack.pop() != op - 4):
            return False
    return not stack


def specification(x):
    # Whole-row parser. Reverse the middle row, without swapping opcodes.
    rows, row = [], []
    for k in range(0, len(x) - 8, 9):
        t = int(x[k:k+9], 2)
        if t == SEP:
            if not row:
                return x, False
            rows.append(row)
            row = []
            if len(rows) == 3:
                pos = k + 9
                if pos == len(x):
                    return x, False
                rows[1].reverse()
                a = rows[0] == rows[1] == rows[2]
                b = all(stack_ok(ports(t)[i] for t in r) for i, r in enumerate(rows))
                flag = int(x[pos]) ^ a
                return x[:pos] + str(flag) + x[pos+1:], bool(b and flag and '1' not in x[pos+1:])
        elif valid(t):
            row.append(t)
        else:
            return x, False
    return x, False


def check(x):
    sent = run_producer(x)
    accepted = run_consumer(sent)
    assert (sent, accepted) == specification(x)
    assert run_producer(sent) == x and sum(a != b for a, b in zip(sent, x)) <= 1
    return accepted


def lift(graph, m):
    def at(j, u):
        return j*m + (m-1-u if j % 2 else u)

    def edge(a, b):
        return min(a, b), max(a, b)

    pages = [[], [], []]
    routes = {}
    for j, matching in enumerate(graph):
        for a, b in matching:
            middle = edge(at(j, a), at(j, b))
            pages[0].append(middle)
            path = [at(t, a) for t in range(j+1)] + [at(t, b) for t in range(j, -1, -1)]
            routes[a, b] = [edge(v, w) for v, w in zip(path, path[1:])]
        if j+1 < len(graph):
            pages[1+j%2].extend((at(j, u), at(j+1, u)) for u in range(m))
    load = Counter(e for path in routes.values() for e in path)
    assert max(load.values()) <= len(graph)
    assert set(load) <= set(e for page in pages for e in page)
    for page in pages:
        assert len(set(v for e in page for v in e)) == 2 * len(page)
        for (a, b), (c, d) in combinations(sorted(page), 2):
            assert not a < c < b < d
    return pages


def fixtures():
    graph = [[(0, 1), (2, 3)], [(0, 3), (1, 2)], [(0, 2)], [(1, 3)]]
    pages = lift(graph, 4)
    edges = [(p, a, b) for p, page in enumerate(pages) for a, b in page]
    assert len(edges) == 18
    for color in product(range(2), repeat=16):
        base = sum(color[a] != color[b] for page in graph for a, b in page)
        lifted = sum(color[a] != color[b] for _, a, b in edges)
        assert base <= len(graph)*lifted
    print('4 pages to 3, 65536 cuts, 18 edge bits')

    def data(seed):
        row = [0]*16
        for i, (p, a, b) in enumerate(edges):
            bit = (seed >> i) & 1
            row[a] |= (2 + bit) << (6-3*p)
            row[b] |= (4 + bit) << (6-3*p)
        return row

    def flip(x, positions):
        return ''.join(str(1-int(b)) if i in positions else b for i, b in enumerate(x))

    count = 0
    for seed in [0, (1 << 18) - 1, 0x2AAAA] + [1 << i for i in range(18)]:
        row = data(seed)
        x = mirror(row, '0'*53)  # power of two
        assert len(x) == 512 and check(x)
        # Only one endpoint changes, in one copy or in all copies.
        for p, a, b in edges:
            for v in (a, b):
                slots = [9*(17*j + (15-v if j == 1 else v)) + 3*p + 2 for j in range(3)]
                for positions in [[u] for u in slots] + [slots]:
                    assert not check(flip(x, positions))
                    count += 1
        # Changing both endpoints in every row is another legal donor.
        assert check(mirror(data(seed ^ 1), '0'*53))
    print(f'21 donors of length 512, {count} rejected changes')


def syntax_and_order():
    rnd = Random(461)
    # Tokens containing one invalid port, internal delimiters and empty rows.
    for token in range(512):
        check(mirror([token]))
        for i in range(3):
            rows = [[0] for _ in range(3)]
            rows[i] = [token]
            check(encode(rows, '1'))
    # Exercise stack history at every page, including the reversed second row.
    for i in range(3):
        for ops in product(DATA, repeat=4):
            row = [op << (6-3*i) for op in ops]
            assert check(mirror(row)) == stack_ok(ops)
    row = [int('010'*3, 2), int('100'*3, 2)]
    x = mirror(row)
    assert check(x)
    for i in range(len(x)):
        assert not check(x[:i])
    assert check(x + '0'*400) and not check(x + '0'*400 + '1')
    assert not check(mirror(row, '1'))
    # Detect the intended b=1 branch for an unequal but balanced triple.
    assert check(encode(([0], [0, 0], [0]), '1000'))
    assert not check(encode(([0], [0, 0], [0]), '0000'))
    for _ in range(700):
        check(''.join(rnd.choices('01', k=rnd.randrange(500))))
    print('512 token values, 1875 port histories, 82 truncations, 700 binary strings and tail controls')


if __name__ == '__main__':
    syntax_and_order()
    fixtures()
