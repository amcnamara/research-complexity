"""Verify actual formula nodes on labelled layouts and edits to particular fixtures."""
from fixtures import address, build
from language import Sentence
from tiles import stationary, moving


def answer(p, edges, vertex):
    values = p.m.read(edges, vertex)
    return tuple(bool(values[i]) for i in (p.parse, p.local, p.grid, p.root))


def controls(r, m, machine, reject=False, sample=False):
    p = Sentence(r, machine)
    a = p.layout
    edges, idx = build(a, m, {0: int(reject)}, seed=m*327+r)
    selectors = [idx["I", j] for j in range(1, m+1)]
    table = [answer(p, edges, i) for i in selectors]
    assert all(ok and local for ok, local, _, _ in table)
    should = m % 2 == 0 and not reject
    assert all(row[-1] for row in table) == should
    if not should:
        assert not table[-1][-1]
    if sample:
        for v in ["center", ("arm", 3, 1), ("arm", a.d+2, 1), ("arm", a.d+3, 1),
                  ("arm", a.L, a.L), ("arm", a.L+1, 1), ("arm", a.L+1, a.L+1),
                  ("pad", 0), ("M", 1), ("R", 1), ("S", m, 0), ("A", 1, 1),
                  *((q, 1) for q in a.channels[1:])]:
            ok, _, _, truth = answer(p, edges, idx[v])
            assert ok and truth == (v in (("arm", 3, 1), ("arm", a.d+2, 1)))
    b = a.d+sum(row[-1] for row in table)
    n = len(edges)
    assert n+1 == r**(m+a.d)
    assert (n+1 <= r**min(b, n-b)) == should
    print("r, levels, size, true, qualifies", r, m, n, b, should,
          "terms, expanded chars", len(p.m.nodes), p.m.length(p.root), flush=True)


def flip(edges, idx, x, y):
    i, j = idx[x], idx[y]
    assert i != j
    edges[i] ^= {j}
    edges[j] ^= {i}


def damage():
    p = Sentence(4, stationary())
    a = p.layout
    edges, idx = build(a, 2)
    # The selector and the expected failing stage in a single-vertex evaluation.
    edits = [
        (1, 0, ("arm", a.L, 1), ("A", 1, 0)),   # forbidden guide attachment
        (1, 0, ("arm", 3, 1), ("R", 1)),         # missing common attachment
        (1, 0, ("arm", 4, 2), ("arm", 5, 2)),    # cross arm edge
        (1, 1, ("I", 1), ("Q1", 1)),              # missing channel
        (1, 1, ("I", 2), ("Q1", 1)),              # shared channel
        (2, 1, ("I", 2), ("R", 2)),               # coincident rows
        (1, 1, ("A", 2, 1), ("M", 1)),            # duplicate level
        (1, 1, ("A", 1, 1), ("B", 2, 3)),         # disagree on high channel
        (2, 1, ("A", 1, 0), ("B", 2, 8)),         # missing extension by two
        (1, 1, ("A", 1, 2), ("D3", 1, 2)),        # low bit zero, sparse copy needed
        (2, 1, ("A", 2, 4), ("B", 2, 4)),         # missing same-level copy
        (1, 1, ("Q1", 1), ("V", 2, 2)),           # wrong high bit of time copy
        (1, 2, ("S", 2, 1), ("H", 2, 0)),         # invalid digit successor
        (2, 2, ("S", 2, 1), ("H", 2, 2)),         # missing neighbor
        (2, 2, ("S", 2, 12), ("V", 2, 0)),        # time wraparound
    ]
    for i, stage, x, y in edits:
        flip(edges, idx, x, y)
        row = answer(p, edges, idx["I", i])
        assert not row[stage] and not row[-1] and all(row[:stage]), (row, i, x, y)
        flip(edges, idx, x, y)
    # A clone of a zero word preserves the conditions but crosses the threshold.
    extra = len(edges)
    edges.append(edges[idx["A", 2, 0]].copy())
    for v in edges[-1]:
        edges[v].add(extra)
    assert all(answer(p, edges, idx["I", j])[-1] for j in (1, 2))
    assert len(edges) == 4**(a.d+2)
    assert len(edges)+1 > 4**(a.d+2)
    print(len(edits), "single-edge defects and one surplus point", flush=True)

    # 11 is illegal at radix three, even beyond a word's prefix.
    p = Sentence(3, stationary())
    edges, idx = build(p.layout, 2)
    for q in ("I", "Q1"):
        flip(edges, idx, ("B", 1, 0), (q, 2))
    assert not answer(p, edges, idx["I", 2])[1]
    print("unused ternary code rejected", flush=True)


def tile_damage():
    p = Sentence(4, stationary())
    a = p.layout
    edges, idx = build(a, 2)
    blank = (0, None)
    head = (0, a.tiles.rules[0])

    def change(x, old, new, roles):
        z = address(x, 1, 4)
        for role in roles:
            bits = a.index[role, a.tiles.ids[old]] ^ a.index[role, a.tiles.ids[new]]
            for b in range(a.g-1):
                if bits >> b & 1:
                    flip(edges, idx, (role, 2, z), ("arm", b+4, 1))

    changes = [(0, (None, head, blank), (None, blank, head)),
               (1, (head, blank, blank), (blank, head, blank)),
               (2, (blank, blank, blank), (head, blank, blank))]
    change(*changes[0], "S")
    assert not answer(p, edges, idx["I", 1])[1]  # inconsistent copy
    change(*changes[0], "AHV")
    assert answer(p, edges, idx["I", 2]) == (True, True, False, False)
    for c in changes[1:]:
        change(*c, a.tiled)
    # Time one now has a consistent horizontal row with the head shifted.
    assert answer(p, edges, idx["I", 1])[-1]
    assert answer(p, edges, idx["I", 2]) == (True, True, False, False)
    print("copy mismatch, damaged overlap and impossible stationary head shift", flush=True)


def ternary_carry():
    p = Sentence(3, stationary())
    edges, idx = build(p.layout, 4)
    # Source 2 (10 in binary) must carry. Source 1 (01) must not.
    for x, y in [(2, 0), (1, 5)]:
        src, tgt = ("S", 4, address(x, 0, 3)), ("H", 4, address(y, 0, 3))
        flip(edges, idx, src, tgt)
        assert answer(p, edges, idx["I", 3]) == (True, True, False, False)
        flip(edges, idx, src, tgt)
    print("ternary carry and false carry rejected", flush=True)


def carry_and_jump():
    p = Sentence(4, stationary())
    edges, idx = build(p.layout, 4)
    at = lambda i: answer(p, edges, idx["I", i])
    assert all(at(i)[-1] for i in (1, 2, 3, 4))
    # Wrongly fail to carry 3 -> 4, both along space and along time.
    for i, x, y, role in ((3, 3, 0, "H"), (4, 0, 3, "V")):
        src = ("S", 4, address(x, y, 4))
        tgt = (role, 4, 0)
        flip(edges, idx, src, tgt)
        assert not at(i)[2]
        flip(edges, idx, src, tgt)
    # A change 1 -> 2 must not carry into the next digit.
    src, tgt = ("S", 4, 1), ("H", 4, address(6, 0, 4))
    flip(edges, idx, src, tgt)
    assert not at(3)[2]
    flip(edges, idx, src, tgt)
    # Keep just one extension of a length-one word with final digit 2.
    x = ("A", 1, 0)
    points = [("B", 4, 2*64+4*i) for i in range(16)]
    for y in points[:-1]:
        flip(edges, idx, x, y)
    assert at(4)[-1]
    flip(edges, idx, x, points[-1])
    assert not at(4)[1]
    print("65535 points, 3 wrong carries, 16 witnesses across two intervening levels", flush=True)


if __name__ == "__main__":
    controls(2, 2, stationary())
    controls(3, 4, stationary())
    controls(4, 1, stationary())
    controls(4, 2, stationary(), sample=True)
    controls(4, 2, moving())
    controls(4, 2, moving(), reject=True)
    controls(5, 2, stationary())
    damage()
    tile_damage()
    ternary_carry()
    carry_and_jump()
