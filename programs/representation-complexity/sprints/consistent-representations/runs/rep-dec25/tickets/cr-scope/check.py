"""Exact controls for the tree example and for fixed projected supports."""

from fractions import Fraction
from itertools import product
from math import prod


def tree_control():
    # Three vertices, two edge labels apiece, padded to eight states per vertex.
    # Input leaves specify the bit and its required value. Each higher gate
    # stores its two children or its ordered list of weighted summands.
    gates = []

    def add(kind, args):
        gates.append((kind, args))
        return len(gates) - 1

    def block(start, size):
        if size == 1:
            return add("in", (start, 0)), [add("in", (start, 1))]
        zl, left = block(start, size // 2)
        zr, right = block(start + size // 2, size // 2)
        return (add("mul", (zl, zr)),
                [add("mul", (l, zr)) for l in left]
                + [add("mul", (zl, r)) for r in right])

    def evaluate(bits):
        vals = []
        for kind, args in gates:
            if kind == "in":
                i, b = args
                v = int(bits[i] == b)
            elif kind == "mul":
                v = vals[args[0]] * vals[args[1]]
            else:
                v = sum(w * vals[k] for w, k in args)
            vals.append(v)
        return vals

    def edges(output):
        seen = set()

        def visit(i):
            if i in seen:
                return 0
            seen.add(i)
            kind, args = gates[i]
            if kind == "in":
                return 0
            kids = args if kind == "mul" else [k for _, k in args]
            return len(kids) + sum(visit(k) for k in kids)

        return visit(output)

    blocks = [block(8 * i, 8)[1] for i in range(3)]
    root, left, right = blocks
    terms = [add("mul", (root[2*a+b], add("mul", (left[a], right[b]))))
             for a, b in product(range(2), repeat=2)]
    source = add("sum", [(Fraction(1, 4), k) for k in terms])
    amplitude = add("sum", [(Fraction(1, 2), k) for k in terms])

    # Compile all ordered pairs without pruning zero entries or cross terms.
    cache = {}

    def multiply(i, j):
        if (i, j) in cache:
            return cache[i, j]
        kind, a = gates[i]
        other, b = gates[j]
        assert kind == other  # the two operand shapes coincide in this test
        if kind == "in":
            assert a[0] == b[0]
            out = add("in", (a[0], a[1] if a[1] == b[1] else -1))
        elif kind == "mul":
            out = add("mul", tuple(multiply(x, y) for x, y in zip(a, b)))
        else:
            out = add("sum", [(w * z, multiply(x, y)) for w, x in a for z, y in b])
        cache[i, j] = out
        return out

    square = multiply(amplitude, amplitude)
    # Arbitrary bit patterns in each block induce one of nine signatures,
    # including the all-zero signature for every non-one-hot input. Check
    # the pair products as well as the original indicators on every pattern.
    words = [tuple(int(i == k) for i in range(8)) for k in range(8)]
    for bits in product((0, 1), repeat=8):
        vals = evaluate(bits * 3)
        for ids in blocks:
            for i, gate in enumerate(ids):
                assert vals[gate] == (bits == words[i])
        for (i, j), out in cache.items():
            if any(i in ids for ids in blocks):
                assert vals[out] == vals[i] * vals[j]

    words.append((0,) * 8)
    mass = 0
    for u, a, b in product(range(9), repeat=3):
        vals = evaluate(words[u] + words[a] + words[b])
        for (i, j), out in cache.items():
            assert vals[out] == vals[i] * vals[j]
        expect = Fraction(int(a < 2 and b < 2 and u == 2*a+b), 4)
        assert vals[square] == vals[amplitude] ** 2 == vals[source] == expect
        mass += expect
    assert mass == 1
    print("Tree on 24 bits, 256 block patterns, 729 signature triples")
    print("Edges in source, amplitude, compiled square:", *(edges(k)
          for k in (source, amplitude, square)))


def projection_control():
    # Test all signed rows together, including rows entirely outside the support.
    words = list(product(range(2), repeat=2))
    rows = list(product((-1, 0, 1), repeat=4))
    for p in [(0, 1, 1, 2), (1, 2, 2, 3)]:
        scaled = [v * 10**x * 100**y for (x, y), v in zip(words, p)]
        for row in rows:
            assert bool(sum(u * v for u, v in zip(row, scaled))) == any(
                u * v for u, v in zip(row, p))
    # The full-support table has nonzero determinant, so no positive product
    # rescaling of P can square back to P on all four entries.
    assert p[0] * p[3] != p[1] * p[2]
    # An allowed change of signs can introduce a zero under summation.
    assert sum([1, -1]) == 0 and sum([1, 1]) == 2
    print("Projected support:", len(rows), "signed rows on each of two tables")


if __name__ == "__main__":
    tree_control()
    projection_control()
