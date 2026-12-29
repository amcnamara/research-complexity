"""Finite checks for the variable-print construction. Run with assertions enabled.

The graph check starts with abstract reciprocal core links. It exhausts both
directions of the added seven-node program tree and its seven markers on each
kind of such link. It does not enumerate the inner circuit or its invalid words.
"""

from collections import Counter
from itertools import product


def fixed_sort(records, key):
    # The comparator locations depend on length only.
    for end in reversed(range(1, len(records))):
        for i in range(end):
            if key(records[i]) > key(records[i + 1]):
                records[i], records[i + 1] = records[i + 1], records[i]


def retrieve(array, addresses):
    """Use a data-first scan between two fixed networks."""
    rows = [(i, 0, 0, value) for i, value in enumerate(array)]
    rows.extend((a, 1, i, 0) for i, a in enumerate(addresses))
    fixed_sort(rows, lambda r: r[:2])
    carry = None
    for j, (address, request, serial, bit) in enumerate(rows):
        if request:
            assert carry is not None
            rows[j] = (address, request, serial, carry)
        else:
            carry = bit
    fixed_sort(rows, lambda r: (1 - r[1], r[2]))
    return tuple(r[3] for r in rows[:len(addresses)])


def bits(word):
    return (word >> 1, word & 1)


def lookups():
    cases = 0
    for width in (1, 2, 3):
        for addresses in product(range(width), repeat=2 * width):
            for data in product(range(2), repeat=width):
                assert retrieve(data, addresses) == tuple(data[i] for i in addresses)
                cases += 1
    print("Fixed network retrievals", cases)


def decode(values, addresses):
    # One four-bit truth table per coordinate, with the same old arities.
    tables = tuple(zip(*(bits(v) for v in values)))
    out = []
    for word in range(4):
        a, b, c, d = retrieve(bits(word), addresses)
        out.append(2 * tables[0][2 * a + b] + tables[1][2 * c + d])
    return tuple(out)


def masked(s, p):
    for x in range(4):
        n = int(x != 0)
        sv, pv = tuple(tuple(n * v for v in row) for row in (s, p))
        assert (sv[x] | ((1 - n) * s[0])) == s[x] and pv[x] == p[x]
        assert (pv[sv[x]] == x) == (p[s[x]] == x)
        assert (n and sv[pv[x]] == x) == (s[p[x]] == x)


def incidence(edges):
    f = dict(edges)
    g = {v: u for u, v in edges}
    assert len(f) == len(g) == len(edges)
    return frozenset((word, "out") for word in f.keys() - g.keys()) | frozenset(
        (word, "in") for word in g.keys() - f.keys()
    )


# H = 2, d = 4. The second field is the left label in C and T or right in E.
H, D = 2, 4
CENTRAL, IDLE = -1, -2
DEPTH = tuple((j + 1).bit_length() - 1 for j in range(2 ** (H + 1) - 1))
SIZE = len(DEPTH)
MASK = (1 << SIZE) - 1
SLOTS = tuple(sum(1 << j for j, depth in enumerate(DEPTH) if depth == level)
              for level in range(H + 1))


def forward(program, word, markers):
    result = program
    for j in range(1, SIZE):
        result |= ((word >> ((j - 1) // 2)) & 1) << j
    return result | (markers << SIZE)


def backward(word, markers):
    values = word & MASK
    return (values & ~(word >> SIZE)) | (markers << SIZE)


def extension(program, slot, label):
    ready = MASK
    marker = 0
    if label == 0 and CENTRAL <= slot <= H:
        ready = sum(SLOTS[:slot + 1])
        if slot >= 0:
            marker = SLOTS[slot]
    return program * ready | (marker << SIZE)


def markers(slot, label, delta):
    # Forward uses C or T_(l-1) and backward uses T_(l+1).
    depth = slot + delta
    return SLOTS[depth] if label == 0 and 0 <= depth <= H else 0


def tree_cost():
    uses = Counter()
    for node, depth in enumerate(DEPTH):
        # The forward root consumes one old truth position and no vertex input.
        if node:
            uses["value", (node - 1) // 2] += 1
        uses["value", node] += 1
        uses["marker", node] += 1
        if depth == H:
            uses["value", node] += 1  # one consuming AND in the core
        for side in ("forward", "backward"):
            for kind in ("activity", "zero"):
                uses[kind, node, side] += 1  # disjoint existing terminals
    assert max(uses.values()) == 3
    assert sum(uses.values()) == SIZE - 1 + 6 * SIZE + 2 ** H
    print("Tree and terminals, added argument places", sum(uses.values()))


def tree_checks(link_types):
    trials = 0
    for u, v in sorted(link_types):
        f, g = markers(*u, 1), markers(*v, -1)
        for program in range(2):
            x, y = extension(program, *u), extension(program, *v)
            assert forward(program, x, f) == y and backward(y, g) == x
            for word in range(1 << (2 * SIZE)):
                assert (backward(forward(program, word, f), g) == word) == (word == x)
                assert (forward(program, backward(word, g), f) == word) == (word == y)
                trials += 2
            if (x & SLOTS[H]) != program * SLOTS[H]:
                assert u[1] == 0 and CENTRAL <= u[0] < H
                assert v[0] < H + 3  # no growing-prefix parameter gate yet
    # Removing the delay could expose zero in place of one.
    assert extension(1, 0, 0) & SLOTS[H] == 0
    assert backward(0, markers(CENTRAL, 0, -1)) == 0
    print("Abstract link types", len(link_types), "directional trials", trials)


def fixtures():
    ordinary = (0, 1, 0, 1)
    examples = [
        ("mixed", (1, 1, 2, 2), (0, 0, 3, 3), (0, 0, 0, 0),
         {(0, 1), (3, 2)}, set()),
        ("loop", (2, 1, 2, 3), (0, 1, 0, 0), ordinary, {(0, 2), (1, 1)}, {3}),
        ("cycle", (1, 1, 3, 2), (0, 0, 3, 2), ordinary, {(0, 1), (2, 3), (3, 2)}, set()),
    ]
    idle = (IDLE, 0)
    link_types = set()
    for case, expected_s, expected_p, addresses, expected_edges, isolates in examples:
        s, p = (decode(row, addresses) for row in (expected_s, expected_p))
        assert (s, p) == (expected_s, expected_p)
        assert s[0] and p[0] == p[s[0]] == 0
        masked(s, p)
        edges = {(u, v) for u, v in enumerate(s) if p[v] == u}
        assert edges == expected_edges
        assert set(range(4)) - {x for edge in edges for x in edge} == isolates
        lifted = {(idle, idle)}
        for u, v in edges:
            chain = [(CENTRAL, u)] + [(j, u) for j in range(D + 1)]
            chain += [(D + 1 + j, v) for j in reversed(range(D + 1))] + [(CENTRAL, v)]
            lifted.update(zip(chain, chain[1:]))
        assert len(lifted) == len(edges) * (2 * D + 3) + 1
        assert incidence(lifted) == {((CENTRAL, x), direction) for x, direction in incidence(edges)}
        colours = {bits(x)[0] for x, _ in incidence(edges) if x}
        assert colours == {"mixed": {0, 1}, "loop": {1}, "cycle": {0}}[case]
        print(case, "endpoints", sorted(incidence(edges)), "isolates", sorted(isolates))
        link_types.update(((a, int(u != 0)), (b, int(v != 0))) for (a, u), (b, v) in lifted)
    tree_checks(link_types)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    lookups()
    tree_cost()
    fixtures()
