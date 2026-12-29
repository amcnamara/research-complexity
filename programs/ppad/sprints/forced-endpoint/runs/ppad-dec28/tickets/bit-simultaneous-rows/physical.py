"""Direct truth-table checks for the two fixed constructions of physical.md."""
from collections import Counter
from itertools import product


# Row entries in order 00,01,10,11. The first named input is most significant.
ZERO, COPY = "0", "01"
AND, XOR, OR_NOT = "0001", "0110", "1011"


def core(q):
    assert q >= 6 and q % 4 == 2
    a = q - 4
    first = list(range(1, 1+a))
    second = list(range(1+a, 7+a))
    f = [((), ZERO)] + [((x,), COPY) for x in first[1:]]
    f += [((second[2], second[0]), XOR)]
    f += [((x,), COPY) for x in second[1:]]
    f += [((first[0], second[4]), OR_NOT)]
    g = [((), ZERO), ((second[3], second[5]), AND)]
    g += [((x,), COPY) for x in first[:-1]]
    g += [((first[-1], second[1]), XOR)]
    g += [((x,), COPY) for x in second[:-1]]
    return f, g


def cells(n, edges):
    return sorted({(i, i) for i in range(n)} | set(edges) |
                  {(j, i) for i, j in edges})


def padding(blocks, offset):
    index = {x: i+offset for i, x in enumerate(blocks)}
    f, g = [], []
    for i, j in blocks:
        row = [v for u, v in blocks if u == i]
        successor = row[(row.index(j)+1) % len(row)]
        f.append(((index[j, i],), COPY))
        g.append(((index[successor, i],), COPY))
    return f, g


def tables(q, blocks):
    f, g = core(q)
    left, right = padding(blocks, len(f))
    f.extend(left)
    g.extend(right)
    width = len(f)
    assert len(g) == width == q+3+len(blocks)
    reads = Counter(x for row, _ in f+g for x in row)
    assert reads == Counter({x: 3 if q-2 <= x <= q+1 else 2 for x in range(1, width)})
    assert sum(reads.values()) == 2*width+2
    assert sum(len(table) for _, table in f+g) == 4*width+6
    return f, g


def apply(rows, word):
    result = []
    for names, table in rows:
        k = 0
        for name in names:
            k = 2*k+word[name]
        result.append(int(table[k]))
    return tuple(result)


def path(q, blocks):
    f, g = tables(q, blocks)
    v = (0,)*len(f)
    assert apply(g, v) == v and apply(f, v) != v
    seen = set()
    for s in range(3*q+1):
        assert v not in seen
        seen.add(v)
        assert v[0] == 0 and not any(v[q+3:])
        w = apply(f, v)
        assert (apply(g, w) == v) == (s < 3*q)
        if s == 3*q:
            assert v[1] == 1 and v[q+1] == 0
        v = w
    print("q, padding, reduced memory, length", q, len(blocks), (q+2)//2, len(seen)-1)


def constant_groups(pairs):
    values = {}
    for key, bit in pairs:
        if values.setdefault(key, bit) != bit:
            return False
    return True


def finite_graph(q, n, edges):
    blocks = cells(n, edges)
    f, g = tables(q, blocks)
    counts = Counter()
    for v in product((0, 1), repeat=len(f)):
        w, z = apply(f, v), apply(g, v)
        out, inc = apply(g, w) == v, apply(f, z) == v
        grid = v[q+3:]
        row = constant_groups((i, x) for (i, j), x in zip(blocks, grid))
        col = constant_groups((j, x) for (i, j), x in zip(blocks, grid))
        assert out == (not v[0] and v[1] <= v[q+1] and row)
        assert inc == (not v[0] and bool(v[q] or v[q+2]) and col)
        counts[out, inc] += 1
    each = 3 * 2**(q+n)
    both = 9 * 2**(q-2) * (2 if n else 1)
    assert counts[True, True] == both
    assert counts[True, False] == counts[False, True] == each - both
    print("bits, words, answer labels", len(f), sum(counts.values()), 2*(each-both)-1)


def check_padding(n, edges):
    blocks = cells(n, edges)
    f, g = padding(blocks, 0)
    kinds = Counter()
    for v in product((0, 1), repeat=len(f)):
        w, z = apply(f, v), apply(g, v)
        row = constant_groups((i, x) for (i, j), x in zip(blocks, v))
        col = constant_groups((j, x) for (i, j), x in zip(blocks, v))
        assert row == (apply(g, w) == v)
        assert col == (apply(f, z) == v)
        kinds[row, col] += 1
    assert kinds[True, True] == 2
    return kinds


def matching(n, edges):
    blocks = cells(n, edges)
    f, g = padding(blocks, 3)
    f = [((), ZERO), ((), "1"), ((2,), COPY)] + f
    g = [((), ZERO), ((), ZERO), ((2,), COPY)] + g
    width = len(f)
    assert width == len(g)
    reads = Counter(x for row, _ in f+g for x in row)
    assert reads == Counter({i: 2 for i in range(2, width)})
    assert sum(len(t) for _, t in f+g) == 4*width-4
    zero = (0,)*width
    assert apply(g, zero) == zero and apply(f, zero) != zero
    assert apply(g, apply(f, zero)) == zero
    counts = Counter()
    for v in product((0, 1), repeat=width):
        out = apply(g, apply(f, v)) == v
        inc = apply(f, apply(g, v)) == v
        assert not (out and inc)
        if out or inc:
            assert v[0] == 0 and bool(v[1]) == inc
            j = v[1]
            assert constant_groups((cell[j], bit) for cell, bit in zip(blocks, v[3:]))
        counts[out, inc] += 1
    assert counts[True, False] == counts[False, True] == 2**(n+1)
    return counts


if __name__ == "__main__":
    for length in (6, 10, 14, 50, 202):
        path(length, [])
    path(202, cells(4, [(0, 1), (0, 2), (0, 3)]))
    finite_graph(6, 0, [])
    finite_graph(10, 0, [])
    finite_graph(6, 2, [(0, 1)])
    finite_graph(6, 3, [(0, 1), (1, 2)])
    line = [(0, 1), (1, 2), (2, 3)]
    star = [(0, 1), (0, 2), (0, 3)]
    for verify in (check_padding, matching):
        counts = verify(4, line)
        assert counts == verify(4, star)
        print(verify.__name__, sorted(counts.items()))
