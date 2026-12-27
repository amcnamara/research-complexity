"""Finite diagnostics for independent.md. Run with assertions enabled."""

from functools import cache
from itertools import combinations, product

WORDS = range(4)
# All nonconstant increasing bits on two bits, indexed by the data word.
SEEDS = ((0, 1, 1, 1), (0, 0, 0, 1), (0, 1, 0, 1), (0, 0, 1, 1))
CELLS = range(4)
MASK = (1 << 16) - 1


def chunks(y):
    a, b = y & 1, y >> 1
    return a, b, a ^ b, b + 2 * a


def inverse(i, j, u, v):
    """A fixed linear inverse on each pair, total even on corrupted labels."""
    if j == 3:
        return (v >> 1) + 2 * (v & 1)
    a, b = u & 1, v & 1
    if (i, j) == (0, 1):
        return a + 2 * b
    if (i, j) == (0, 2):
        return a + 2 * (a ^ b)
    assert (i, j) == (1, 2)
    return (a ^ b) + 2 * a


def code(i, x, y):
    raw = sum(1 << (4*c + addr) for c, addr in enumerate(chunks(y)) if x >> (c//2) & 1)
    return raw << (16*i)


@cache
def block(raw):
    slots = [(raw >> (4*c)) & 15 for c in CELLS]
    live = [c for c in CELLS if slots[c]]
    lower = sum(1 << b for b in range(2) if slots[2*b] and slots[2*b+1])
    upper = sum(1 << b for b in range(2) if slots[2*b] or slots[2*b+1])
    weight = raw.bit_count()
    collision = weight > len(live)
    labels = 0
    if not collision:
        for i, j in combinations(live, 2):
            u, v = slots[i].bit_length()-1, slots[j].bit_length()-1
            labels |= 1 << inverse(i, j, u, v)
    return weight, lower, upper, collision, labels


def output(a, b, f, p, adjacent=True, mismatch=True, gate=True):
    """Return the switched bit and both positive clips for the two blocks."""
    q = a[0] + b[0] >= 2*p
    w = q or any(f[x[1]] or x[1].bit_count() >= p for x in (a, b))
    accept = a[3] or b[3] or (not adjacent and bool(a[0] and b[0]))
    if q and not accept:
        accept = any(f[x[2]] and x[2].bit_count() >= p for x in (a, b))
        for target, supplier in ((a, b), (b, a)):
            if adjacent and (not gate or target[0]):
                for y in WORDS:
                    if supplier[4] >> y & 1 and (f[y] or (mismatch and target[1] & ~y)):
                        accept = True
    v = q and accept
    return tuple(map(int, (v or (w and not q), w, v)))


def cube():
    for y in WORDS:
        for i, j in combinations(CELLS, 2):
            assert inverse(i, j, chunks(y)[i], chunks(y)[j]) == y
    # All raw words of one block and all raw single-bit increases. Output
    # factors through block(), so crossing with every other class is exact.
    classes = {block(raw) for raw in range(MASK+1)}
    arcs = {(block(raw), block(raw | (1 << bit))) for raw in range(MASK+1)
            for bit in range(16) if not raw >> bit & 1}
    checked = 0
    for f, p, adj in product(SEEDS, (1, 2), (False, True)):
        values = {(a, b): output(a, b, f, p, adj) for a, b in product(classes, repeat=2)}
        for (a, b), (g, w, v) in values.items():
            q = a[0]+b[0] >= 2*p
            assert (w, v) == (g or q, g and q)
            assert values[b, a] == (g, w, v)
        for (a, b), c in product(arcs, classes):
            assert all(x <= y for x, y in zip(values[a, c], values[b, c]))
            checked += 1
        for x, y in product(WORDS, repeat=2):
            a, b = block(code(0, x, y)), block(code(0, y, x))
            assert values[a, block(0)][0] == f[x]
            if adj and not f[x] and not f[y]:
                assert values[a, b][0] == 0
    print("block classes, directed cover images, comparisons", len(classes), len(arcs), checked)

    f = SEEDS[2]
    a, b = block(code(0, 1, 2)), block(code(0, 2, 0))
    assert output(a, block(0), f, 2)[0] == output(a, b, f, 2)[0] == 1
    assert output(a, b, f, 2, mismatch=False)[0] == 0
    a = block(code(0, 2, 1))
    assert output(a, block(0), f, 1)[0] == 0
    assert output(a, block(0), f, 1, gate=False)[0] == 1
    print("both weakened variants fail as expected")


def isolated(e, edges, chosen):
    u, v = e
    return all((u, y) not in edges and (x, v) not in edges for x, y in chosen)


def put(state, edge, raw):
    u, v = edge
    assert state[u] == state[3+v] == 0
    result = list(state)
    result[u] = result[3+v] = raw
    return tuple(result)


def families(edges, chosen, available):
    """All ordered isolated insertions, including the empty sequence."""
    yield ()
    for e in available:
        if isolated(e, edges, chosen):
            for tail in families(edges, chosen+(e,), available-{e}):
                yield (e,)+tail


def graphs():
    marked_pool = ((0, 0), (1, 1))
    extra = sorted(set(product(range(3), repeat=2))-set(marked_pool))
    empty = (0,)*6
    samples = additions = outside = partial = 0
    for mask in range(1 << len(extra)):
        edges = set(marked_pool) | {e for i, e in enumerate(extra) if mask >> i & 1}
        adj = (0, 1) in edges or (1, 0) in edges
        for f, p in product(SEEDS, (1, 2)):
            @cache
            def read(z):
                return output(block(z & MASK), block(z >> 16), f, p, adj)

            def test(state):
                return int(any(read(state[u] | state[3+v])[2] or read(state[u] & state[3+v])[0]
                               for u, v in edges))

            negatives = [w for w in WORDS if not f[w]]
            for marks in WORDS:
                chosen = tuple(e for i, e in enumerate(marked_pool) if marks >> i & 1)
                extensions = list(families(edges, chosen, edges-set(chosen)))
                starts = list(families(edges, (), set(chosen)))
                for w in product(negatives, repeat=2):
                    payload = w[::-1] if adj else (0, 0)
                    full = empty
                    for e in chosen:
                        i = e[0]
                        full = put(full, e, code(i, w[i], payload[i]))
                    assert test(full) == 0
                    samples += 1
                    for seq in starts:
                        state = empty
                        for e in seq:
                            i = e[0]
                            row = [put(state, e, code(i, x, payload[i])) for x in WORDS]
                            assert tuple(map(test, row)) == f
                            state = row[w[i]]
                            partial += 1
                        assert all(not x & ~y for x, y in zip(state, full))
                    for seq in extensions:
                        if not seq:
                            continue
                        for prefix in product(negatives, repeat=len(seq)-1):
                            state = full
                            for e, word in zip(seq, prefix):
                                state = put(state, e, code(0, word, 0))
                            row = [put(state, seq[-1], code(0, x, 0)) for x in WORDS]
                            assert tuple(map(test, row)) == f
                            additions += 1
                            outside += seq[-1] not in marked_pool
    print("graphs, complete placements, marked prefixes, extensions, undesignated last",
          1 << len(extra), samples, partial, additions, outside)


def marks_and_crosses():
    choices = 0
    # Four-bit truth columns on the two-bit public cube, including repeats.
    columns = (0, 15, 10, 12)
    for x, y, adj in product(WORDS, WORDS, (False, True)):
        u, v = code(0, x, y if adj else 0), code(1, y, x if adj else 0)
        for a, b in product(columns, repeat=2):
            rows = [(u if a >> w & 1 else 0) | (v if b >> w & 1 else 0) for w in WORDS]
            for j in range(32):
                assert sum(((row >> j) & 1) << w for w, row in enumerate(rows)) in columns
            choices += 1
    # The two diagonal edges are disjoint but have a cross between
    # them. The union at the cross is an accepting single code.
    f = SEEDS[1]
    x, y, z = block(code(0, 1, 0)), block(code(0, 2, 0)), block(0)
    joined = block(code(0, 1, 0) | code(0, 2, 0))
    for p in (1, 2):
        assert output(x, z, f, p)[0] == output(y, z, f, p)[0] == 0
        assert output(joined, z, f, p)[2] == 1
    print("mark wirings, failing splits without isolation", choices, 2)


def rank_gap():
    strict = ties = 0
    for q in range(1, 7):
        cap = (1 << q)-1
        for yes, no in product(range(1, cap+1), repeat=2):
            if yes+no > cap:
                assert not set(range(yes, cap+1)).intersection(range(cap-no+1))
                strict += 1
            if yes+no == cap:
                assert set(range(yes, cap+1)).intersection(range(cap-no+1)) == {yes}
                ties += 1
    print("strict, exact boundary", strict, ties)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit('Run without -O')
    cube()
    graphs()
    marks_and_crosses()
    rank_gap()
