"""Check initial segments and the two-variable sentence on supplied histories."""
from unittest.mock import patch
from inputrow import UnaryGate, parity, power
import witness


def run(T, side, count):
    assert 1 <= count < side
    tape = [1]*count+[0]*(side-count)
    head, state = 0, T.initial
    rows = []
    for _ in range(side):
        rule, = [r for r in T.rules if r[:2] == (state, tape[head])]
        cells = [None]+[(s, None) for s in tape]+[None]
        cells[head+1] = (tape[head], rule)
        rows.append([T.ids[tuple(cells[i:i+3])] for i in range(side)])
        tape[head], head, state = rule[2], head+rule[3], rule[4]
    assert (state == T.accept) == (count % 2 == 0)
    return rows


def graph_test(gate, m, count, every):
    a = gate.layout
    k = m+3
    rows = run(a.tiles, m**a.a, count)
    # Only the supplied history changes. The graph builder, role placement,
    # inferred order and relabelling are the pinned routines.
    with patch.object(witness, "history", return_value=rows):
        g, key, _ = witness.build(a, m)
    assert max(map(len, g)) == k
    edges, labels = witness.relabel(g, len(g)+3, 19+m)
    fixed = [key["arm", 0, a.p-1], key["arm", 0, a.p+1], key["fixed"]]
    selectors = [key["I", i] for i in range(m)]
    samples = selectors+fixed+[key["center"], key[()], len(g)] if every else selectors[:1]
    ok = (count == k and count % 2 == 0)
    votes = 0

    def positions(stop):
        return sum(1 << labels[key[tuple((x//m**i) % m for i in range(a.a))+(0,)*a.a]]
                   for x in range(stop))

    for old in samples:
        vals = gate.m.read(edges, labels[old])
        passed = bool(vals[gate.root])
        assert passed == (old in fixed or (old in selectors and ok))
        votes += passed
        if old in selectors:
            assert all(vals[z] for z in (gate.frame, gate.shape, gate.letter))
            assert vals[gate.row] == positions(m**a.a)
            assert vals[gate.segment] == positions(m)
            assert vals[gate.marked] == positions(k)
            assert vals[gate.origin] == positions(1)
            assert bool(vals[gate.initial]) == (count == k)
            assert bool(vals[gate.other_grid]) == (count % 2 == 0)
        del vals
    print("k, marks supplied, live, tested, votes", k, count, len(g),
          len(samples), votes, flush=True)


def counts():
    examples = 0
    for m in range(2, 66):
        for a in range(2, 10):
            side = m**a
            # Each new image is clipped by the absence of a step at the boundary.
            marked = set(range(m))
            for j in range(1, 4):
                marked |= {x+1 for x in marked if x+1 < side}
                assert marked == set(range(min(side, m+j)))
            assert (len(marked) < side) == (m+3 < side)
            examples += 1
    print("prefixes with boundary clipping", examples)
    cases = 0
    for c in range(1, 25):
        for e in range(0, 10):
            a = power(c, e)
            for m in range(4, 65):
                assert c*(m+4)**e < m**a
                cases += 1
    print("clock inequalities", cases)
    gate = UnaryGate(parity(), 2)
    start = gate.layout.onset()
    for m in range(start, start+128):
        limit = gate.layout.bound(m)
        k = m+3
        for n in (2**(k-1), 2**k-1):
            assert n.bit_length() == k and limit <= n and n-k >= k
            assert (m % 2 == 1) == (k % 2 == 0)
            assert (n+1).bit_length() == (k+1 if n == 2**k-1 else k)
    print("alternating block endpoints from k", start+3, 256)
    return gate


if __name__ == "__main__":
    p = counts()
    for m in (4, 5, 6):
        graph_test(p, m, m+3, True)
    # The alternate tapes are accepting and the initial segment alone fails.
    for m, count in [(4, 4), (4, 6), (4, 8), (5, 6)]:
        graph_test(p, m, count, False)
