"""From the repository root use PYTHONPATH=experiments uv run --no-project
--with networkx python -B path/to/forest.py. All gates use the archived emitter.
"""
from check_optimal_shared_inversions_for_matching_by_forest_parity import (
    compile_optimal_matching, mask, pack, permutation,
)
from forced_changes_of_named_bipartite_matching_witnesses import facet_chain
from graphic_nullity_gates_for_bipartite_matching_witnesses import GateList


def reader(n):
    # First n^2 inputs are the matching incidence wires. The rest are new.
    m = n * n
    c = GateList(2*m + n)
    rows = []
    for i in range(n):
        tests = [c.both(j, m+j) for j in range(n*i, n*(i+1))]
        rows.append(c.either(2*m+i, c.fold(14, tests, 0)))
    out = c.fold(8, rows, 1)
    assert not c.inversions and len(c.ops)-2 == 2*m+n-1
    return c, out


def check(n):
    m = n*n
    p = compile_optimal_matching(n)
    c, out = reader(n)
    d = (n-1)**2
    assert len(p.circuit.inversions) == d.bit_length()

    def answer(g, a, b):
        v = p.circuit.evaluate([g >> i & 1 for i in range(m)], 1)
        w = mask(v, p.incidence, 1)
        y = w | (a << m) | (b << (2*m))
        return c.evaluate(pack([y], c.inputs), 1)[out], w

    def choice(side, g):
        bit, w = answer(g, g, 0)
        assert bit == 1
        return permutation(side, w)

    chain = [g for g, _ in facet_chain(n, choice)]
    assert len(chain) == d + 1
    for g, child in zip(chain, chain[1:]):
        assert (child & g) == child and (g ^ child).bit_count() == 1
        assert answer(g, child, 0)[0] == 0  # next diagonal is one

    # All masks and incidence words on side two. For larger sides test
    # all singleton readings on the adaptive chain, plus the empty graph.
    if n == 2:
        data = range(1 << c.inputs)
        bits = c.evaluate(pack(data, c.inputs), (1 << len(data))-1)[out]
        for x in data:
            allowed = x & (x >> m) & ((1 << m)-1)
            expected = all((x >> (2*m+i)) & 1 or
                           allowed & (((1 << n)-1) << (i*n)) for i in range(n))
            assert ((bits >> x) & 1) == expected
    graphs = list(range(1 << m)) if n <= 3 else chain + [0]
    universe = (1 << len(graphs))-1
    v = p.circuit.evaluate(pack(graphs, m), universe)
    incidence = [v[w] for w in p.incidence]
    for j in range(m):
        a = [universe * int(e == j) for e in range(m)]
        b = [universe * int(i != j//n) for i in range(n)]
        assert c.evaluate(incidence+a+b, universe)[out] == incidence[j]
    return n, d, d.bit_length(), len(c.ops)-2, len(graphs)*m


if __name__ == '__main__':
    print('side, downward 0-to-1 steps, NOTs, added gates, singleton readings')
    for size in (1, 2, 3, 4, 7):
        print(*check(size))
