"""Independent print checks. Inspect every possible head in parallel."""
from functools import lru_cache
from itertools import product


def binary(value, width):
    assert 0 <= value < 1 << width
    return format(value, f"0{width}b")


def layout(w, k):
    m = 1 << w
    arity = k.bit_length()
    block = arity + k*w + (1 << k)
    return m, arity, block, 2*w + 1 + 2*m*block


def offset(w, k, side, row, slot):
    m, arity, block, _ = layout(w, k)
    return 2*w + 1 + (side*m + row)*block + arity + slot*w


def encode(w, k, maps):
    m, arity, block, length = layout(w, k)
    bits = ["1"*w + "0" + binary(m-1, w)]
    for records in maps:
        for row in range(m):
            names, truth = records.get(row, ((), lambda: 0))
            j = len(names)
            assert j <= k and len(set(names)) == j
            args = "".join(binary(i, w) for i in names).ljust(k*w, "0")
            table = "".join(str(int(truth(*x))) for x in product((0, 1), repeat=j))
            bits.append(binary(j, arity) + args + table.ljust(1 << k, "0"))
            assert len(bits[-1]) == block
    result = "".join(bits)
    assert len(result) == length
    return result


@lru_cache(maxsize=1024)
def decode(w, k, rec):
    _, a, block, _ = layout(w, k)
    assert len(rec) == block and set(rec) <= {"0", "1"}
    j = int(rec[:a], 2)
    assert j <= k
    args = tuple(int(rec[t:t+w], 2) for t in range(a, a+j*w, w))
    assert len(set(args)) == j
    assert rec[a+j*w:a+k*w] == "0"*((k-j)*w)
    start = a+k*w
    assert rec[start+(1 << j):] == "0"*((1 << k)-(1 << j))
    return args, rec[start:start+(1 << j)]


@lru_cache(maxsize=4)
def columns(m):
    # Bit y of column i is coordinate i of y. Vertex coordinate zero is
    # stored in the low bit of the internal enumeration of vertices.
    all_rows = (1 << (1 << m)) - 1
    axes = tuple((all_rows // ((1 << (1 << i)) + 1)) << (1 << i) for i in range(m))
    return all_rows, axes


def evaluate(rec, inputs, all_rows):
    names, table = rec
    layer = [all_rows if v == "1" else 0 for v in table]
    for i in reversed(names):
        mask = inputs[i]
        layer = [x ^ (mask & (x ^ y)) for x, y in zip(layer[::2], layer[1::2])]
    return layer[0]


def graph(k, word):
    w = word.index("0")
    m, _, block, length = layout(w, k)
    assert len(word) == length and int(word[w+1:2*w+1], 2) == m-1
    rows = [decode(w, k, word[t:t+block]) for t in range(2*w+1, length, block)]
    universe, axes = columns(m)
    pred = [evaluate(rec, axes, universe) for rec in rows[m:]]
    assert not any(col & 1 for col in pred)  # P(0) = 0
    heads = universe
    first = 0
    for i, rec in enumerate(rows[:m]):
        col = evaluate(rec, pred, universe)
        first |= (col & 1) << i
        heads &= ~(axes[i] ^ col)
    assert first and heads.bit_count() in (1, 2)
    edges = set()
    while heads:
        head = (heads & -heads).bit_length()-1
        tail = sum(((col >> head) & 1) << i for i, col in enumerate(pred))
        edges.add((tail, head))
        heads &= heads-1
    assert (0, first) in edges
    edges.remove((0, first))
    if not edges:
        return 1, first & 1
    (tail, last), = edges
    assert tail == first and last not in (0, first)
    return 2, last & 1


def copy(i):
    return (i,), lambda x: x


def flips(w, k):
    m = 1 << w
    positions = set()
    for side, row, slot, bit in product(range(2), range(m), range(k), range(w)):
        step = 1 << bit
        a = max(i for i in range(m) if {i, i ^ step}.isdisjoint({0, row}))
        outside = sorted(set(range(m)) - {0, row, a, a ^ step}, reverse=True)
        names = outside[:k-1]
        names.insert(slot, a)
        test = names, lambda *args: args[slot] and sum(args) == 1
        if side == 0:
            succ = {a: ((), lambda: 1), row: test}
            if row:
                succ[0] = copy(a)
            pred = {a: copy(row)}
        else:
            pred = {row: test}
            succ = {a: copy(row)}
            if row:
                succ[row] = (), lambda: 1
                succ[0] = copy(row)
            else:
                succ[0] = (0,), lambda x: 1-x
        word = encode(w, k, (succ, pred))
        # Mutate the physical bit. Both strings go through a fresh parse.
        t = offset(w, k, side, row, slot) + w-1-bit
        alt = word[:t] + str(1-int(word[t])) + word[t+1:]
        positions.add(t)
        assert graph(k, word) == (2, int(not (side and row == 0)))
        assert graph(k, alt) == (1, int(side and row == 0))
    assert len(positions) == 2*m*k*w
    print(f"w={w} K={k} single-bit pairs: {len(positions)}")


def subcube(w, k, r):
    h, q, m = k-1, 1 << r, 1 << w
    blocks = [[b*q+i for i in range(q)] for b in range(1, h+1)]
    flags = sorted(set(range(2, m)).difference(*blocks))
    assert len(flags) == m-2-h*q > 0
    n = 2*len(flags)*h*r
    if w == 3:
        tables = list(product((0, 1), repeat=q))
        patterns = range(1 << n)
    else:
        tables = [tuple(i.bit_count() % 2 for i in range(q)),
                  tuple(int(i.bit_count() % 3 == 0) for i in range(q))]
        patterns = {0, (1 << n)-1}
        for t in range(n):
            patterns |= {1 << t, ((1 << n)-1) ^ (1 << t)}
        # Common low names across records and both sides.
        patterns.update(int(binary(i, r)*(n//r), 2) for i in range(q))

    counts = [0, 0]
    for table in tables:
        succ = {0: copy(1), 1: ((1,), lambda x: 1-x)}
        pred = {1: copy(0)}
        for block in blocks:
            for idx, coord in enumerate(block):
                succ[coord] = (), lambda v=table[idx]: v
                if table[idx]:
                    pred[coord] = copy(0)
        starts = []
        for side, records in enumerate((succ, pred)):
            for j in flags:
                args = [block[0] for block in blocks] + [j]
                records[j] = args, lambda *x, sign=side: all(x[:-1]) and x[-1] == sign
                starts.extend(offset(w, k, side, j, b) + w-r for b in range(h))
        template = encode(w, k, (succ, pred))
        free = {t+i for t in starts for i in range(r)}
        assert len(free) == n and all(template[t] == "0" for t in free)
        for pattern in patterns:
            low = binary(pattern, n)
            word = list(template)
            labels = []
            for t, i in zip(starts, range(0, n, r)):
                word[t:t+r] = low[i:i+r]
                labels.append(table[int(low[i:i+r], 2)])
            half = len(labels)//2
            red = all(not all(labels[i:i+h] + labels[half+i:half+i+h])
                      for i in range(0, half, h))
            assert graph(k, "".join(word)) == (1+red, red)
            counts[red] += 1
    print(f"w={w} K={k} r={r} n={n} paths by final bit: {counts}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions must be enabled")
    for width in (3, 4):
        for locality in (1, 2, 3, 4):
            flips(width, locality)
    for parameters in [(3, 2, 1), (3, 2, 2), (3, 3, 1),
                       (4, 2, 3), (4, 3, 2), (4, 4, 2)]:
        subcube(*parameters)
