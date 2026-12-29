"""Finite checks of the printed layers, graph components and two counting arguments."""
from itertools import product

T, U, V, R = range(4)


def tables(n, k, data, padded, mixed):
    """Truth tables on vertex coordinates. Bit 0 in the vertex is the colour."""
    length = n + 2
    last = (length, R)
    g, h = "g", "h"
    cols = [last] + [(i, a) for i in range(1, length+1) for a in range(4)
                     if (i, a) != last] + ([g, h] if padded else [])
    spec = []

    def record(*args):
        *names, func = args
        wires = tuple(cols.index(c) for c in names if c in cols)
        assert len(set(wires)) == len(wires) <= (4 if padded else 2)
        vals = []
        for pattern in range(1 << len(wires)):
            row = {cols[w]: (pattern >> j) & 1 for j, w in enumerate(wires)}
            row[0, T] = 1
            vals.append(func(*(row.get(c, 0) for c in names)))
        spec.append((wires, tuple(vals)))

    for back in (False, True):
        for c in cols:
            if c in (g, h):
                record(c, lambda z: z)
                continue
            i, a = c
            inv = int(c == last)
            if back:
                record(g, h, c, (i+1, T), lambda cycle, extra, z, nxt:
                       z ^ inv if cycle else
                       (int(i < length) if a == T else z ^ (inv * mixed))
                       if extra else z & nxt)
            elif a == T:
                record(g, h, c, (i-1, T), lambda cycle, extra, z, prev:
                       z if cycle else extra | prev)
            elif a == U:
                record(g, c if padded else None, (i-1, T), lambda cycle, z, prev:
                       z if cycle else prev & data[2*i-2] if i <= n else 0)
            elif a == V:
                record(g, c if padded else None, (i-1, T), (i-1, U), lambda cycle, z, prev, u:
                       z if cycle else prev & (u ^ data[2*i-3]) if 2 <= i <= n+1 else 0)
            else:
                record(g, c if padded else None, (i-1, R), (i-1, V), lambda cycle, z, acc, v:
                       z ^ inv if cycle else 0 if i <= 2 else
                       acc ^ v if i <= k+2 else acc & v)
    return cols, spec


def columns(m):
    """Bit j of column i is coordinate i of vertex j."""
    out = []
    for i in range(m):
        block = 1 << i
        mask = ((1 << block) - 1) << block
        for j in range(i+1, m):
            mask |= mask << (1 << j)
        out.append(mask)
    return out


def apply(spec, cols, full):
    def lookup(wires, vals):
        out = 0
        for j, bit in enumerate(vals):
            if bit:
                mask = full
                for i, w in enumerate(wires):
                    mask &= cols[w] if j >> i & 1 else full ^ cols[w]
                out |= mask
        return out
    return [lookup(*entry) for entry in spec]


def graph(n, k, data, padded, mixed, names, spec, c):
    size = len(c)
    full = (1 << (1 << size)) - 1
    s, p = spec[:size], spec[size:]
    sc, pc = apply(s, c, full), apply(p, c, full)

    def fixed(cols):
        ok = full
        for x, y in zip(c, cols):
            ok &= full ^ (x ^ y)
        return ok

    out = fixed(apply(p, sc, full))
    inc = fixed(apply(s, pc, full))

    def at(cols, vertex):
        return sum(((z >> vertex) & 1) << i for i, z in enumerate(cols))

    def word(nonzero):
        return sum(1 << i for i, name in enumerate(names) if name in nonzero)

    length = n + 2
    rows = [{(i, T)} for i in range(1, length+1)]
    acc = 0
    for i, (x, y) in enumerate(zip(data[::2], data[1::2]), 1):
        if x:
            rows[i-1].add((i, U))
        if x != y:
            rows[i].add((i+1, V))
        acc = acc ^ (x ^ y) if i <= k else acc & (x ^ y)
        if acc:
            rows[i+1].add((i+2, R))
    b = (sum(data[:2*k]) % 2) * all(x != y for x, y in zip(data[2*k::2], data[2*k+1::2]))
    path = [word(set().union(*rows[:j])) for j in range(length+1)]
    assert path[-1] % 2 == b and at(pc, 0) == 0 and at(sc, 0) != 0
    arcs = list(zip(path, path[1:]))
    cycles = 0
    if padded:
        end = path[-1] | word({'h'})
        arcs.append((end ^ word({(length, T)}) ^ mixed, end))
        cycles = c[names.index('g')]
        for proposal in (sc, pc):
            for i, z in enumerate(proposal):
                assert (z ^ c[i]) & cycles == (cycles if i == 0 else 0)
    assert out == cycles + sum(1 << a for a, _ in arcs)
    assert inc == cycles + sum(1 << a for _, a in arcs)
    for a, dest in arcs:
        assert at(sc, a) == dest and at(pc, dest) == a
    red = c[0]
    ends = (inc ^ out) ^ 1
    assert ends.bit_count() == (3 if padded else 1)
    assert bool(ends & red) == (b or mixed)
    assert bool(ends & ~red) == (1-b or mixed)
    br = (out & ~red & sc[0]).bit_count()
    rb = (out & red & ~sc[0]).bit_count()
    assert br - rb == (b if not mixed else 3*b-1)
    assert (ends & red).bit_count() % 2 == (br-rb) % 2
    if not mixed:
        assert rb == (1 << (size-2) if padded else 0)
        assert (out & ~inc & red).bit_count() == padded * b


def family(n, k, padded, mixed):
    records = []
    checked = 0
    for j, data in enumerate(product((0, 1), repeat=2*n)):
        names, spec = tables(n, k, data, padded, mixed)
        if j == 0:
            wires = [w for w, _ in spec]
            c = columns(len(names))
        assert wires == [w for w, _ in spec]
        records.append((data, tuple(v for _, t in spec for v in t)))
        if n <= 2 or j in (0, 22, 26, 37, 63):
            graph(n, k, data, padded, mixed, names, spec, c)
            checked += 1
    data_cols = set(zip(*(d for d, _ in records)))
    cells = set(zip(*(r for _, r in records)))
    allowed = data_cols | {tuple(1-b for b in d) for d in data_cols}
    assert data_cols <= cells
    assert all(col in allowed or len(set(col)) == 1 for col in cells)
    return checked, checked << len(names)


def costs(n, k):
    q, r = 2*k, n-k
    ans, signed = 0, 0
    for data in product((0, 1), repeat=2*n):
        z = data[:q]
        x, y = data[q::2], data[q+1::2]
        b = (sum(z) & 1) * all(a != c for a, c in zip(x, y))
        # Evaluate all 2k * 2^r proposed terms in characteristic two.
        count = sum(bit * (x == pat and y == tuple(1-t for t in pat))
                    for bit in z for pat in product((0, 1), repeat=r))
        assert b == count % 2
        ans += b
        signed += b * (-1)**(sum(data) + r + 1)
    assert signed == ans == 1 << (n+k-1)


def faces(q):
    words = list(product((0, 1), repeat=q))
    cubes = list(product((0, 1, 2), repeat=q))
    masks = [sum((1 << j) for j, x in enumerate(words)
                 if all(t == 2 or t == u for t, u in zip(cube, x))) for cube in cubes]
    odd = sum(1 << j for j, x in enumerate(words) if sum(x) % 2)
    assert sum(bool(m & odd) for m in masks) == 3**q - 2**(q-1)
    for a in masks:
        # A nonempty face intersection has nonzero alternating sum iff a point.
        assert sum((a & b).bit_count() == 1 for b in masks) == 2**q
        cut = sum(1 - ((a >> (j ^ (1 << i))) & 1) for j in range(1 << q)
                  if a >> j & 1 for i in range(q))
        assert cut <= 1 << (q-1)


if __name__ == '__main__':
    assert __debug__
    inputs = positions = 0
    for n in range(1, 4):
        faces(2*n)
        for k in range(1, n+1):
            costs(n, k)
            for pad, mix in [(False, False), (True, False), (True, True)]:
                cases, vertices = family(n, k, pad, mix)
                inputs += cases
                positions += vertices
                print(n, k, "mixed" if mix else "padded" if pad else "base", cases, vertices)
    print(f"{inputs} graphs, {positions} vertices checked")
