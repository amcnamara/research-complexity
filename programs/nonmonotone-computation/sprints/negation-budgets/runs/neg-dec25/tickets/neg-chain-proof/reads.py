"""Gate counts, formal reads and semantic scopes for reads.md."""
from replay import compiler, edges, matchings, o, path_test, truth, z


def reads(q, root):
    """Maximum multiplicity per raw input, over all unfolded proofs."""
    counts = [[0]*q.n, [0]*q.n]
    counts.extend([[int(i == j) for i in range(q.n)] for j in range(q.n)])
    for v, (op, u, w) in q.gates.items():
        assert v == len(counts)
        counts.append([x+y if op == "&" else max(x, y) for x, y in zip(counts[u], counts[w])])
    return max(counts[root])


def run(second):
    n = len(second)
    paths = tuple(range(n)), second
    es = edges(paths)
    colors = matchings(es)
    bits, full, d, a, _, f = truth(n, es)
    q = compiler.Positive(2*n)
    t, u = (path_test(q, p) for p in paths)
    occ = [q.add("|", z(i), o(i)) for i in range(n)]
    left = q.fold("&", occ[:n//2])
    right = q.fold("&", occ[n//2:])
    root = q.add("&", q.add("|", left, t), q.add("|", right, u))
    assert len(q.gates) == 8*n-3 and reads(q, root) == 2
    tables = q.evaluate(bits, full)
    assert tables[root] == d and (tables[t] & tables[u]) | a == f
    for i in range(1 << n):
        word = sum(1 << (2*j+(i >> j & 1)) for j in range(n))
        assert (tables[t] & tables[u] & (1 << word)) == (f & (1 << word))
        if i == 0:
            assert all(tables[v] >> word & 1 for v in (t, u, left, right))
    essential = [sum(1 << i for i, b in enumerate(bits)
                     if (val ^ (val >> (1 << i))) & (full ^ b))
                 for val in tables]
    for op, v, w in q.gates.values():
        if op == "&":
            assert essential[v] & essential[w] == 0
    _, l, r = q.gates[root]
    assert essential[l] == (1 << (2*(n//2))) - 1
    assert essential[l] | essential[r] == (1 << (2*n))-1

    def collision(circuit):
        return circuit.fold("|", (circuit.add("&", z(i), o(i)) for i in range(n)))

    answer = compiler.Positive(2*n)
    good = answer.add("&", *(path_test(answer, p) for p in paths))
    occupied = answer.fold("&", (answer.add("|", z(i), o(i)) for i in range(n)))
    out = answer.add("|", good, answer.add("&", occupied, collision(answer)))
    assert len(answer.gates) == 10*n-3 and reads(answer, out) == 2
    assert answer.evaluate(bits, full)[out] == f

    dual = compiler.Positive(2*n)
    alts = [collision(dual)]
    ds = [dual.add("|", z(i), o(i)) for i in range(n)]
    for color in colors:
        order = [i for edge in color for i in edge]
        order += sorted(set(range(n)) - set(order))
        prefix = [1, ds[order[0]]]
        suffix = [ds[order[-1]], 1]
        for i in range(1, n):
            prefix.append(dual.add("&", prefix[-1], ds[order[i]]))
            suffix.insert(0, dual.add("&", ds[order[-i-1]], suffix[0]))
        for i, (v, w) in enumerate(color):
            alts.append(dual.fold("&", (prefix[2*i], z(v), z(w), suffix[2*i+2])))
    result = dual.fold("|", alts)
    assert reads(dual, result) == 1
    assert len(dual.gates) == 3*n-1 + 2*len(colors)*(n-1) + 4*len(es)
    assert dual.evaluate([full ^ b for b in bits], full)[result] == (full ^ f)
    print(n, "tagged producer", len(q.gates), "answer", len(answer.gates),
          "dual", len(dual.gates))


if __name__ == "__main__":
    for path in [(2, 0, 3, 1), (1, 3, 0, 4, 2), (2, 5, 1, 3, 0, 4),
                 (3, 0, 5, 2, 6, 1, 4)]:
        run(path)
