"""Complete read-once layout for the two addresses and table.

The machine consists of probe(), step() and the final output lookup.
All inputs ignored by the completion can then be read in fixed order.
The harness alone tracks coverage and holds the full input.
"""

from itertools import product


def due(n, j, field):
    k, bit = field
    if k == n + 1:  # finished
        return False
    if k == 0:
        return j == 0
    length = 1 << (n - k)
    return j % (2 * length) == bit * length


def probe(n, layer, state):
    tracks, _ = state
    j = layer - sum(min(k, n) for k, _ in tracks)
    for i, field in enumerate(tracks):
        if field[0] < n and due(n, j, field):
            return i, field[0]  # next address bit, most significant first
    return 2, j


def step(n, layer, state, bit):
    tracks, parity = state
    field, position = probe(n, layer, state)
    if field < 2:
        updated = list(tracks)
        updated[field] = (position + 1, bit)
        return tuple(updated), parity
    return tuple((n + 1, bit) if due(n, position, old) else old for old in tracks), parity ^ bit


def check(n, tables):
    h = 1 << n
    variables = {(i, p) for i in range(2) for p in range(n)} | {(2, j) for j in range(h)}
    layers = [set() for _ in range(h + 2 * n)]
    count = 0
    for v, i, j in product(tables, range(h), range(h)):
        pair = (i, j)
        state = (((0, 0), (0, 0)), 0)
        seen = set()
        for layer, states in enumerate(layers):
            states.add(state)
            field, pos = probe(n, layer, state)
            assert (field, pos) not in seen
            seen.add((field, pos))
            value = v >> pos if field == 2 else pair[field] >> (n - 1 - pos)
            state = step(n, layer, state, value & 1)
        assert seen == variables
        tracks, parity = state
        assert parity == v.bit_count() % 2
        assert tracks == tuple((n + 1, (v >> a) & 1) for a in pair)
        assert tracks[parity][1] == (v >> pair[v.bit_count() % 2]) & 1
        count += 1
    width = max(map(len, layers))
    assert width <= 2 * (2 * n + 3)**2
    print(f"h={h}: {count} complete paths, peak observed width {width}")


if __name__ == "__main__":
    for bits in (1, 2, 3):
        check(bits, range(1 << (1 << bits)))
    for bits in (4, 5, 6):
        size = 1 << bits
        check(bits, [0, (1 << size) - 1, 1, 1 << (size - 1),
                     0x1020304050607080 % (1 << size), 0x6666666666666666 % (1 << size)])
