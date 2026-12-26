"""Logspace circuit stream. Input wires 0..N-1 precede gates in emission order.

Each record is (operation, *predecessors). The last gate is the output.
At length one use a direct wire instead. Use count() at schedule scale.
"""
from dataclasses import dataclass

from palette import core_edges, seed_pairs


@dataclass(frozen=True)
class Shape:
    n: int
    e: int
    copies: int
    width: int
    bits: int

    @property
    def m(self):
        return self.e * self.copies

    @property
    def bands(self):
        return 1 << self.bits

    @property
    def vertices(self):
        return 2 * self.copies * seed_pairs(self.e)


def schedule(n):
    """None selects the initial AND, including the one-bit wire."""
    if n <= 0:
        raise ValueError("use a positive input length")
    length = n.bit_length() - 1
    p = length.bit_length() - 1
    if p < 10:
        return None
    k = 1 << p
    copies = 6 * (k - 1) + 1
    width = length // (8 * (p + 1))
    return Shape(n, (k * k * width - 1) // copies, copies, width, 2 * p)


def node_cost(m, v, leaf):
    return 2 * m**2 + (1 if leaf else 4 * v**3 + 6 * v**2 + v + 2)


def tree_cost(m, v, width):
    return (m**width * node_cost(m, v, True)
            + sum(m**j for j in range(width)) * node_cost(m, v, False))


def count(shape):
    m, v, b = shape.m, shape.vertices, shape.bands
    cost = 2 + b * tree_cost(m, v, shape.width)
    cost += 2 * m**2 + 4 * (b - 1) + shape.bits + 2 * b
    return cost + shape.n - m


def present(code, depth, m, i):
    """Leading zero digits are significant. A repeated erasure is harmless."""
    for _ in range(depth):
        code, erased = divmod(code, m)
        if erased == i:
            return False
    return True


def threshold(start, rows, m, j, zero):
    if j <= 0:
        return zero + 1
    if j > rows:
        return zero
    return start + 2 * ((rows - 1) * m + j - 1) + 1


def table(start, m, zero, depth=0, code=0):
    """Emit a rectangular threshold table with 2m² gates."""
    for i in range(m):
        bit = i if present(code, depth, m, i) else zero
        for j in range(1, m + 1):
            here = start + 2 * (i * m + j - 1)
            yield "and", bit, threshold(start, i, m, j - 1, zero)
            yield "or", here, threshold(start, i, m, j, zero)


def signed(start, shape, v, depth, code, children, stride):
    """Two rails for each reachability and parity value. All gates are positive."""
    m, zero, one = shape.m, shape.n, shape.n + 1

    def reach(k, i, j):
        if k:
            first = start + 4 * ((k - 1) * v**2 + i * v + j) + 2
            return first, first + 1
        if i == j:
            return one, zero
        if i > j:
            i, j = j, i
        if i < v // 2 <= j:
            for r, (x, y) in enumerate(core_edges(shape.e, shape.copies)):
                if x == i and y + v // 2 == j:
                    direct = r if present(code, depth, m, r) else zero
                    child = children + (m * code + r + 1) * stride - 1
                    return direct, child
        return zero, one

    # Floyd-Warshall, including the reflexive diagonal.
    cur = start
    for k in range(v):
        for i in range(v):
            for j in range(v):
                a, na = reach(k, i, k)
                b, nb = reach(k, k, j)
                c, nc = reach(k, i, j)
                yield "and", a, b
                yield "or", na, nb
                yield "or", c, cur
                yield "and", nc, cur + 1
                cur += 4

    # Parity of every final row, starting at even.
    parity = cur
    for i in range(v):
        odd, even = zero, one
        for j in range(v):
            b, nb = reach(v, i, j)
            yield "and", odd, nb
            yield "and", even, b
            yield "or", cur, cur + 1
            yield "and", odd, b
            yield "and", even, nb
            yield "or", cur + 3, cur + 4
            odd, even = cur + 2, cur + 5
            cur += 6
    all_even = one
    for i in range(v):
        yield "and", all_even, parity + 6 * (i + 1) * v - 1
        all_even = cur
        cur += 1


def tree(start, shape, v, lower):
    m, zero, width = shape.m, shape.n, shape.width
    children = stride = 0
    cur = start
    for depth in range(width, -1, -1):
        level = cur
        step = node_cost(m, v, depth == width)
        for code in range(m**depth):
            yield from table(cur, m, zero, depth, code)
            lo = threshold(cur, m, m, lower, zero)
            if depth == width:
                yield "or", lo, zero
            else:
                yield from signed(cur + 2 * m**2, shape, v, depth, code, children, stride)
                hi = threshold(cur, m, m, lower + width - depth, zero)
                yield "and", lo, cur + step - 3
                yield "or", hi, cur + step - 2
            cur += step
        children, stride = level, step

def compiled(shape):
    """Used both at the real schedule and at tiny independent test dimensions."""
    m, v, b = shape.m, shape.vertices, shape.bands
    assert 1 <= m <= shape.n and m < b * shape.width
    zero, one = shape.n, shape.n + 1
    yield "zero",
    yield "one",
    base = one + 1
    block = tree_cost(m, v, shape.width)
    for j in range(b):
        yield from tree(base + j * block, shape, v, j * shape.width)

    weights = base + b * block
    yield from table(weights, m, zero)
    cur = weights + 2 * m**2
    active = one
    for t in range(shape.bits):
        prefixes = 1 << t
        half = b // (2 * prefixes)
        answer = zero
        for j in range(prefixes):
            split = (2 * j + 1) * half * shape.width
            yield "and", active + j, threshold(weights, m, m, split, zero)
            yield "or", answer, cur
            answer = cur + 1
            cur += 2
        yield "not", answer
        negative = cur
        cur += 1
        following = cur
        for j in range(prefixes):
            yield "and", active + j, negative
            yield "and", active + j, answer
            cur += 2
        active = following
    out = zero
    for j in range(b):
        yield "and", active + j, base + (j + 1) * block - 1
        yield "or", out, cur
        out = cur + 1
        cur += 2
    for i in range(m, shape.n):
        yield "and", out, i
        out = cur
        cur += 1
    assert cur - shape.n == count(shape)


def gates(n):
    shape = schedule(n)
    if shape is None:
        out = 0
        for i in range(1, n):
            yield "and", out, i
            out = n + i - 1
    else:
        yield from compiled(shape)


def graph(n):
    """Yield (left, right) for the edge inputs in order, with shores separate."""
    shape = schedule(n)
    if shape is None:
        for i in range(n):
            yield i, i
        return
    yield from core_edges(shape.e, shape.copies)
    base = shape.vertices // 2
    for i in range(n - shape.m):
        yield base + i, base + i


def unary_length(stream):
    """Count a unary input without buffering it."""
    n = 0
    for block in iter(lambda: stream.read(65536), b""):
        n += block.count(b"1")
        if block.translate(None, b"1\n\r"):
            raise ValueError("expected unary length")
    return n


def printable(value):
    if isinstance(value, int) and value.bit_length() > 2048:
        return hex(value)
    return value


if __name__ == "__main__":
    import argparse
    import sys

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("n", help="integer or - for a unary length on stdin")
    parser.add_argument("--emit", choices=["graph", "gates"])
    args = parser.parse_args()
    n = unary_length(sys.stdin.buffer) if args.n == "-" else int(args.n, 0)
    if args.emit:
        stream = graph(n) if args.emit == "graph" else gates(n)
        for i, item in enumerate(stream):
            print(printable(i + (n if args.emit == "gates" else 0)), *map(printable, item))
    else:
        plan = schedule(n)
        if plan is None:
            print(n - 1, "AND gates")
        else:
            print("core inputs", plan.m, "bands", plan.bands, "width", plan.width,
                  "NOT gates", plan.bits, "all gates", printable(count(plan)))
