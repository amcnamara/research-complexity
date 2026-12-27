"""A unit-move emulator for a correction query, with literal finite block centers.

The program from readpair to evaluate uses only head.cell, head.step and
head.take. Integer counters and indexing belong to preparation and testing.
"""

from dataclasses import dataclass, replace
from itertools import chain, product
from random import Random

from profile import a, m, c, active, table, describe, bit


@dataclass(slots=True)
class Cell:
    kind: str
    u: int = 0
    v: int = 0
    mark: bool = False
    cursor: bool = False


def prepare(A, B):
    cells = [Cell("left")] + [Cell("payload") for _ in range(m)]
    for start in (0, 32):
        rows = list(describe(A, B, start, start+32))
        centers = rows[0][0]
        cells.append(Cell("header"))
        width = c.bit_length()
        for z in range(c):
            if z in active:
                j = z-active.start
                cells.append(Cell("slot", bit(centers[0], j), bit(centers[1], j)))
            else:
                cells.append(Cell("fixed"))
            cells.extend(Cell("id", bit(z, j)) for j in range(width))
        cells.append(Cell("rows"))
        for _, changed, flip, errors in rows:
            cells.append(Cell("row", int(changed), flip))
            for side, z in errors:
                cells.append(Cell("error", side))
                cells.extend(Cell("test", bit(z, j)) for j in range(width))
            cells.append(Cell("stop"))
    cells.append(Cell("right"))
    return cells


class Reject(Exception):
    pass


class Head:
    def __init__(self, cells, bits):
        self.cells = [replace(x) for x in cells]
        self.p = 0
        self.moves = 0
        self.bits = iter(bits)

    @property
    def cell(self):
        return self.cells[self.p]

    def step(self, d):
        assert d in (-1, 1)
        self.p += d
        self.moves += 1
        assert 0 <= self.p < len(self.cells)

    def take(self):
        return next(self.bits, None)


def readpair(head):
    b = head.take()
    if b is None or b != head.take():
        raise Reject
    return b


def compare(head):
    # Start on an error header to the right of the selected slot.
    head.step(1)
    head.cell.cursor = True
    while not (head.cell.kind == "slot" and head.cell.mark):
        head.step(-1)
    head.step(1)
    same = True
    while head.cell.kind == "id":
        b = head.cell.u
        head.step(1)
        head.cell.mark = True
        while not head.cell.cursor:
            head.step(1)
        assert head.cell.kind == "test"
        same &= (head.cell.u == b)
        head.cell.cursor = False
        head.step(1)
        head.cell.cursor = True
        head.step(-1)
        while not head.cell.mark:
            head.step(-1)
        head.cell.mark = False
    while not head.cell.cursor:
        head.step(1)
    head.cell.cursor = False
    return same


def evaluate(head):
    seen = False
    alpha = 0
    while head.cell.kind != "right":
        if head.cell.kind == "row":
            for sign in (0, 1):
                if readpair(head):
                    if seen:
                        raise Reject
                    seen, alpha, head.cell.mark = True, sign, True
        head.step(1)
    if not seen:
        raise Reject
    while not head.cell.mark:
        head.step(-1)
    changed, flip = head.cell.u, head.cell.v
    head.cell.mark = False
    head.cell.cursor = True
    while head.cell.kind != "header":
        head.step(-1)
    seen = False
    beta = 0
    query = False
    u = v = 0
    while head.cell.kind != "rows":
        if head.cell.kind in ("slot", "fixed"):
            for sign in (0, 1):
                if readpair(head):
                    if seen:
                        raise Reject
                    seen, beta = True, sign
                    query = bool(changed) and head.cell.kind == "slot"
                    if query:
                        head.cell.mark = True
                        u, v = head.cell.u, head.cell.v
                        if flip:
                            u, v = v, u
        head.step(1)
    if not seen:
        raise Reject
    while not head.cell.cursor:
        head.step(1)
    head.cell.cursor = False
    head.step(1)
    if query:
        while head.cell.kind == "error":
            side = head.cell.u
            if compare(head):
                if side:
                    v ^= 1
                else:
                    u ^= 1
        assert head.cell.kind == "stop"
    while head.cell.kind != "payload":
        head.step(-1)
    parity = 0
    while head.cell.kind == "payload":
        p = head.take()
        if p is None:
            raise Reject
        parity ^= p
        head.step(-1)
    if head.take() is not None:
        raise Reject
    # Decide the signed XOR table. Return individual bits only when available.
    return parity == (u ^ v ^ alpha ^ beta), ((u, v) if query else None)


def query(cells, word):
    head = Head(cells, word)
    try:
        answer, endpoints = evaluate(head)
    except Reject:
        answer, endpoints = False, None
    return answer, endpoints, head.moves


def signed_word(x, z, sign, column_sign, parity):
    bits = [0]*(5*m+4*c)
    for offset, addr, s in ((0, x, sign), (4*m, z, column_sign)):
        p = offset+4*addr+2*s
        bits[p] = bits[p+1] = 1
    bits[-1] = parity
    return bits


def trials():
    A = table((0, 0, 0, 0), True)
    B = table((1, 2, 2, 1), True)
    cells = prepare(A, B)
    low, high, count, both = 10**9, 0, 0, 0
    rng = Random(44)
    for x, z in product(range(m), range(c)):
        sign, beta = rng.randrange(2), rng.randrange(2)
        p, q = bit(A[z], x), bit(B[z], x)
        check = z in active and any(bit(A[t] ^ B[t], x) for t in active)
        for parity in (0, 1):
            word = signed_word(x, z, sign, beta, parity)
            answer, values, moves = query(cells, word)
            assert answer == (parity == sign ^ beta ^ p ^ q)
            assert values == ((p, q) if check else None)
            count += 1
            both += int(check)
            low, high = min(low, moves), max(high, moves)
    print("cells, signed queries, endpoint pairs, min/max moves",
          len(cells), count, both, low, high)
    failures = 0
    for x, z in ((0, 0), (1, active.start), (35, active.stop-1), (63, c-1)):
        p = bit(A[z] ^ B[z], x)
        word = signed_word(x, z, 1, 1, p)
        assert query(cells, word)[0]
        for j in range(4*m+4*c):
            bad = word.copy()
            bad[j] ^= 1
            assert not query(cells, bad)[0]
            failures += 1
        for bad in chain((word[:i] for i in range(len(word))),
                         [word+[0], word+[1], word+[1]*m, [0]*len(word)]):
            assert not query(cells, bad)[0]
            failures += 1
    print("rejections of invalid inputs", failures)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    trials()
