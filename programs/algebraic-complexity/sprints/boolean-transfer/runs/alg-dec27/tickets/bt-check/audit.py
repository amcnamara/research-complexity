"""Check a wire-level construction against path enumeration and finite differences.

Run with Python 3.12+ and assertions enabled. A node is 0, 1, a variable
letter, or (op, left, right) with earlier indices. A mask is a set of letters.
For a valuation mask, exactly those letters are true.
"""

from functools import cache
from itertools import combinations_with_replacement


def bit(name):
    return 1 << "xyzw".index(name)


def subsets(mask):
    sub = mask
    while sub:
        yield sub
        sub = (sub - 1) & mask
    yield 0


def scopes(nodes):
    variables, overlap = [], []
    for node in nodes:
        if isinstance(node, tuple):
            op, i, j = node
            variables.append(variables[i] | variables[j])
            overlap.append(variables[i] & variables[j] if op == "*" else 0)
        else:
            variables.append(bit(node) if isinstance(node, str) else 0)
            overlap.append(0)
    return variables, overlap


def compile_wires(nodes, variables, overlap):
    # Top-down requests. An inherited zero differs from an absent bit.
    inputs = [0, 1, *"xyzw"]
    wires = inputs.copy()
    table = {}

    def emit(op, i, j):
        wires.append((op, i, j))
        return len(wires) - 1

    def request(v, fixed, ones):
        key = (v, fixed, ones)
        if key in table:
            return table[key]
        node = nodes[v]
        if isinstance(node, tuple):
            op, i, j = node
            bound = fixed | overlap[v]

            def build(free, values):
                if free:
                    b = free & -free
                    lo = build(free ^ b, values)
                    hi = build(free ^ b, values | b)
                    delta = emit("+", lo, hi)
                    selector = inputs.index("xyzw"[b.bit_length() - 1])
                    return emit("+", lo, emit("*", selector, delta))
                left = request(i, bound & variables[i], values & variables[i])
                right = request(j, bound & variables[j], values & variables[j])
                return emit(op, left, right)

            result = build(bound ^ fixed, ones)
        elif isinstance(node, str) and fixed & bit(node):
            result = int(bool(ones & bit(node)))
        else:
            result = inputs.index(node)
        table[key] = result
        return result

    out = request(len(nodes) - 1, 0, 0)
    return wires, table, out


def audit(nodes):
    variables, overlap = scopes(nodes)
    wires, table, out = compile_wires(nodes, variables, overlap)

    # Enumerate paths without projecting away past overlaps until arrival.
    contexts = set()

    def visit(v, past):
        contexts.add((v, past & variables[v]))
        if isinstance(nodes[v], tuple):
            for u in nodes[v][1:]:
                visit(u, past | overlap[v])

    visit(len(nodes) - 1, 0)
    assert set(table) == {(v, s, a) for v, s in contexts for a in subsets(s)}
    budget = exact = 0
    for v, s in contexts:
        charge = 4 << (s | overlap[v]).bit_count()
        budget += charge
        if isinstance(nodes[v], tuple):
            exact += charge - (3 << s.bit_count())
    paid = sum(isinstance(w, tuple) for w in wires)
    assert paid == exact <= budget

    # Read back emitted wires in order. Check syntactic disjointness before
    # multiplying monomials, even if a child is identically zero.
    support, collisions = scopes(wires)
    assert not any(collisions)
    polys = []
    for wire in wires:
        if isinstance(wire, tuple):
            op, i, j = wire
            p, q = polys[i], polys[j]
            # Disjoint scopes make the monomial-pair to union map injective.
            polys.append(p ^ q if op == "+" else {a | b for a in p for b in q})
        elif isinstance(wire, str):
            polys.append({bit(wire)})
        else:
            polys.append({0} if wire else set())

    @cache
    def value(v, assignment):
        node = nodes[v]
        if isinstance(node, tuple):
            op, i, j = node
            a, b = value(i, assignment), value(j, assignment)
            return a ^ b if op == "+" else a & b
        return int(bool(assignment & bit(node))) if isinstance(node, str) else node

    for (v, fixed, ones), w in table.items():
        free = variables[v] & ~fixed
        assert not support[w] & ~free
        expected = {m for m in subsets(free)
                    if sum(value(v, ones | a) for a in subsets(m)) % 2}
        assert polys[w] == expected, (nodes, v, fixed, ones, polys[w], expected)
    return polys[out], contexts, (len(table), paid, budget)


def small_dags(nodes, left):
    # Commutative child order. Require each earlier gate to have a consumer.
    if not left:
        if set(range(4, len(nodes) - 1)) <= {i for g in nodes[4:] for i in g[1:]}:
            yield nodes
        return
    for i, j in combinations_with_replacement(range(len(nodes)), 2):
        for op in "+*":
            yield from small_dags(nodes + [(op, i, j)], left - 1)


def main():
    if not __debug__:
        raise RuntimeError("enable assertions")
    # H at index 6, followed by xH, yH, zH, (1+x)H and their sum.
    dag = ["x", "y", "z", 1, ("+", 0, 1), ("+", 1, 2), ("*", 4, 5),
           ("*", 0, 6), ("*", 1, 6), ("*", 2, 6), ("+", 3, 0), ("*", 10, 6),
           ("+", 7, 8), ("+", 9, 11), ("+", 12, 13)]
    p, contexts, counts = audit(dag)
    assert not p and {s for v, s in contexts if v == 6} == {1, 2, 4}
    print("cancellation (keys, gates, bound)", counts)
    p, contexts, counts = audit(dag + [("*", 6, 6), ("+", 14, 15)])
    assert p == {3, 5, 2, 6} and {s for v, s in contexts if v == 6} == {1, 2, 4, 7}
    print("plus H squared", counts)
    # Two simultaneous overlaps of which one is fixed by the outer product.
    partial = ["x", "y", "z", "w", ("+", 0, 1), ("+", 4, 2), ("+", 4, 3),
               ("*", 5, 6), ("*", 7, 0)]
    p, contexts, counts = audit(partial)
    assert (7, 1) in contexts and scopes(partial)[1][7] == 3
    print("partial overlap", counts)
    for gates in range(1, 4):
        cases = 0
        for graph in small_dags([0, 1, "x", "y"], gates):
            audit(graph)
            cases += 1
        print(gates, "source gates:", cases, "cases")
    for node in (0, 1, "x", "y"):
        audit([node])
    assert audit(["x", "x", ("*", 0, 1)])[0] == {1}


if __name__ == "__main__":
    main()
