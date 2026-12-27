"""Check the off-promise splice on the octahedral graph. No source theorem."""

from itertools import combinations, product

from serial import Circuit, compare, flatten, invert


def fold(c, op, items):
    it = iter(items)
    a = next(it)
    for b in it:
        a = c.put(op, a, b)
    return a


def packed(inputs, n):
    mask = (1 << len(inputs)) - 1
    return [sum(((x >> j) & 1) << i for i, x in enumerate(inputs))
            for j in range(n)], mask


def check():
    # Complete tripartite with three pairs. The sole charge is at zero.
    edges = [(i, j) for i, j in combinations(range(6), 2) if i // 2 != j // 2]
    stars = [[h for h, e in enumerate(edges) if i in e] for i in range(6)]
    assert len(edges) == 12 and all(len(star) == 4 for star in stars)
    n = 96
    full = (1 << n) - 1
    rows = []
    for a in range(1 << len(edges)):
        rows.append([16 * i + sum(((a >> h) & 1) << r for r, h in enumerate(star))
                     for i, star in enumerate(stars)])
    row_words = [sum(1 << j for j in row) for row in rows]
    free = list(range(17, 32))
    bottom = row_words[0] - 1 + sum(1 << j for j in (1, 2, 3))
    top = bottom + sum(1 << j for j in free)
    assert all(x & top != x for x in row_words)
    # Every two-bit table on every incident edge. Acceptance at 1,2,3
    # implies acceptance at 0, which would complete an entire address row.
    corners_checked = 0
    for b in product(range(4), repeat=4):
        def valid(t):
            return sum((u >> ((t >> i) & 1)) & 1 for i, u in enumerate(b)) % 2 == 1
        if all(valid(t) for t in (1, 2, 3)):
            assert valid(0)
            corners_checked += 1
    c = Circuit(n)
    gate = lambda op, a, b: c.put(op, a, b)
    F = fold(c, "|", (fold(c, "&", (2 + j for j in r)) for r in rows))
    G = fold(c, "|", (2 + j for j in range(n) if not (top >> j & 1)))
    T = fold(c, "&", (2 + j for j in range(n) if bottom >> j & 1))

    # Splice an actual four-serial circuit (F through four NOTs) with the
    # seven-fall example. Positive decoder wires never enter the guards.
    k = 4
    m = 2 * k - 1
    h = Circuit(n)
    xs = [2 + free[2 * j] for j in range(m)]
    ys = [2 + free[2 * j + 1] for j in range(m - 1)]
    out = invert(h, xs)
    H = fold(h, "|", [out[0]] + [h.put("&", a, b) for a, b in zip(ys, out[1:])])
    old = list(range(n + 2))
    z = F
    for _, (op, a, b) in h.ids():
        if op == "~":
            z = c.put("~", gate("|", gate("&", G, z), gate("&", T, old[a])))
            old.append(z)
        else:
            old.append(gate(op, old[a], old[b]))
    result = gate("|", gate("&", G, T),
                  gate("|", gate("&", G, z), gate("&", T, old[H])))
    assert c.edges() == [set()] + [{i} for i in range(k - 1)]
    d, table = flatten(c)

    # Closed positive and negative samples, including a raw negative
    # consisting of all ports except the block with sole charge.
    positives = row_words + [full, top | row_words[0]]
    neg = full ^ ((1 << 16) - 1)
    negatives = [0, neg] + [neg & x for x in row_words]
    words = positives + negatives
    ins, mask = packed(words, n)
    data = c.eval(ins, mask)
    assert data[result] == data[F] == (1 << len(positives)) - 1
    del data
    compare(c, d, table, ins, mask)
    chain = [bottom]
    for j in free:
        chain.append(chain[-1] | (1 << j))
    ins, mask = packed(chain, n)
    data = c.eval(ins, mask)
    assert data[G] == 0 and data[T] == mask
    assert data[result] == h.eval(ins, mask)[H]
    bits = [(data[result] >> i) & 1 for i in range(len(chain))]
    assert sum(x > y for x, y in zip(bits, bits[1:])) == m
    compare(c, d, table, ins, mask)
    print("All address rows, local column patterns, satisfying triples:",
          len(rows), 4 ** 4, corners_checked)
    print("Legal samples with multiplicities, free dimensions, chain:",
          len(words), len(free), "".join(map(str, bits)))
    print("Binary and unary gates before and after:", (c.binary(), len(c.inv)),
          (d.binary(), len(d.inv)))


if __name__ == "__main__":
    check()
