"""Exhaustive checks on small cubes and graphs. No external packages."""
from itertools import combinations, product
from functools import cache

BITS = range(4)
WORDS = range(16)
PAIRS = tuple(combinations(BITS, 2))


def bit(w, i):
    return (w >> i) & 1


def word(values):
    return sum(int(v) << i for i, v in enumerate(values))


def where(x):
    while x:
        low = x & -x
        yield low.bit_length() - 1
        x -= low


def pins(t, up=0, down=0):
    assert not up & down
    return word(bit(t, (x | up) & ~down) for x in WORDS)


@cache
def tables(n):
    if n == 0:
        return (0, 1)
    return tuple(a | (b << (1 << (n - 1)))
                 for a, b in product(tables(n - 1), repeat=2) if not a & ~b)


def replacement(x, pair, outputs):
    return (x & ~pair) | (pair & ~outputs)


def graph_cases():
    # Start at one edge. Add an edge between two seen vertices or
    # attach one fresh vertex. Every connected graph has such a labeling.
    layer = {frozenset([(0, 1)])}
    counts = []
    for size in range(1, 6):
        next_layer = set()
        unusual = 0
        for graph in layer:
            n = max(max(e) for e in graph) + 1
            assert len(graph) == size and n <= size + 1
            if n >= size:
                # Each edge has one of its endpoints to itself.
                assert any(len(set(heads)) == size for heads in product(*graph))
            else:
                assert size == 5 and n == 4
                assert len(set(PAIRS) - graph) == 1
                unusual += 1
            for e in combinations(range(n + 1), 2):
                if e not in graph:
                    next_layer.add(graph | {e})
        counts.append((len(layer), unusual))
        layer = next_layer
    print("connected growth cases (all, exceptional)", counts)


def scan_sources():
    # Tables use bit x for the value on the word of support x. Treat
    # all guard tables in parallel with a second independent bit index.
    mono = frozenset(tables(4))
    assert len(mono) == 168
    guards = sorted(mono)
    values = [word(bit(g, x) for g in guards) for x in WORDS]
    cofactors = valid = changes = empty = checked = 0
    # Centers 0,1 and tips 2,3. The missing edge is 23.
    edges = [sum(1 << i for i in e) for e in PAIRS if e != (2, 3)]
    for a, d in product(mono, repeat=2):
        if a & ~d:
            continue
        cofactors += 1
        pivot = d ^ a
        eligible = word((a | (d & ~g)) in mono for g in guards)
        count = eligible.bit_count()
        valid += count
        if not pivot:
            empty += count
        hi = [pins(a, up=m) for m in WORDS]
        lo = [pins(d, down=m) for m in WORDS]
        t = [lo[1] & hi[3], lo[2] & (hi[2] | word(bit(x, 0) for x in WORDS))]
        for i in (4, 8):
            t.append(lo[i] & (hi[i | 1] | (hi[i | 2] & lo[i | 1])))
        assert all(out in mono for out in t)
        for x in where(pivot):
            original = values[x]
            output = word(bit(out, x) for out in t)
            for pair in edges:
                y = replacement(x, pair, output)
                assert not (original ^ values[y]) & eligible
                checked += count
                if y != x:
                    changes += count

            # The assigned endpoint rule for edge 01 must work with
            # any other endpoint value between that vertex's two pins.
            for other in range(bit(hi[2], x), bit(lo[2], x) + 1):
                y = replacement(x, 3, bit(lo[1] & hi[3], x) | (other << 1))
                assert not (original ^ values[y]) & eligible
    print("cofactor pairs, increasing sources, empty pivots", cofactors, valid, empty)
    print("diamond pivot-edge tests, changed words", checked, changes)


def guard(g, w):
    return w.bit_count() >= 3 or (g and w != 0)


def threshold_gates(w):
    a, b, c, d = [bit(w, i) for i in BITS]
    p, q, r, s = a | b, c | d, a & b, c & d
    return (r & q) | (p & s), p | q


def live_check():
    tests = 0
    for a, d, g in product(range(2), repeat=3):
        if a > d:
            continue
        f = a | (d & (1 - g))
        for w in WORDS:
            k, l = threshold_gates(w)
            assert k == (w.bit_count() >= 3) and l == (w.bit_count() >= 1)
            hg = k | (g & l)
            assert hg == guard(g, w)
            ha, hd = a | k, a | k | (d & l)
            out = ha | (d & l & (1 - hg))
            assert out == [a, f, f, 1, 1][w.bit_count()]
            assert (ha != hd) == (a != d and w.bit_count() in (1, 2))
            if ha != hd:
                for i, j in PAIRS:
                    y = replacement(w, (1 << i) | (1 << j), 15 * f)
                    assert guard(g, y) == hg
                    tests += 1
    print("lifted local states, common-output tests", 96, tests)


def off_diagonal():
    live = [w for w in WORDS if w.bit_count() in (1, 2)]
    edges = [(1 << i) | (1 << j) for i, j in PAIRS]
    off = [(i, j) for i, j in product(BITS, repeat=2) if i != j]
    counts = [0, 0]
    for matrix in range(1 << 12):
        rows = [0] * 4
        for k, (i, j) in enumerate(off):
            rows[i] |= bit(matrix, k) << j
        enough = all(r.bit_count() >= 2 for r in rows)
        oriented = all(not (bit(rows[i], j) and bit(rows[j], i)) for i, j in PAIRS)
        assert not (enough and oriented)

        # Check attainability at each guard label. The diagonal is free.
        # Low guard: set outputs high from layer two onward.
        # High guard: take the least increasing extension of the rows.
        for g, can in enumerate((enough, oriented)):
            vector = []
            for w in WORDS:
                out = 0
                for i in where(w):
                    out |= rows[i]
                vector.append(15 if not g and w.bit_count() >= 2 else out)
            assert all(not vector[w] & ~vector[w | (1 << i)] for w in WORDS for i in BITS)
            ok = all(guard(g, replacement(w, pair, vector[w])) == g
                     for w in live for pair in edges)
            assert ok == can
            if ok:
                assert enough == (not g)
                counts[g] += 1
    assert counts == [256, 729]
    print("off-diagonal patterns, realizable with low and high guard", 4096, counts)

    # Separating the two pin tests would miss the joint error.
    assert all(not guard(0, replacement(1, i, 0)) for i in (2, 4))
    assert guard(0, replacement(1, 6, 0))
    # If monotonicity is dropped, the identity update passes both labels.
    identity = [15 ^ w for w in WORDS]
    assert all(replacement(w, e, identity[w]) == w for e in edges for w in live)
    assert identity[1] & ~identity[3]


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    graph_cases()
    scan_sources()
    live_check()
    off_diagonal()
