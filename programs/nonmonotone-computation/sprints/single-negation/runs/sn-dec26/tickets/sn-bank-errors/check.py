"""Explicit binary bank circuits and audits of their proof-context matrices."""
from functools import cache
from itertools import combinations, product


def edge(u, v):
    return tuple(sorted((u, v)))


class Circuit:
    def __init__(self):
        self.nodes = []

    def node(self, *gate):
        self.nodes.append(gate)
        return len(self.nodes) - 1

    def raw(self):
        return self.node("bit")

    def either(self, a, b):
        return self.node("|", a, b)

    def both(self, a, b):
        return self.node("&", a, b)

    def union(self, xs):
        it = iter(xs)
        i = next(it)
        for j in it:
            i = self.either(i, j)
        return i

    def evaluate(self, raw, full, z=None):
        out = raw.copy()
        for op, *args in self.nodes[len(raw):]:
            if op == "~":
                value = full ^ out[args[0]] if z is None else z
            else:
                a, b = (out[i] for i in args)
                value = a & b if op == "&" else a | b
            out.append(value)
        return out


def build(order, many):
    """Two spanning paths, with each matching pair indexed by j."""
    net = Circuit()
    AND, OR = net.both, net.either
    r = len(order)
    paths = [tuple(range(r)), tuple(order)]
    assert sorted(order) == list(paths[0]) and r >= 2
    verts = list(product(range(2), range(r)))
    vertical = [edge((0, j), (1, j)) for j in range(r)]
    horiz = [edge((i, j), (i, k)) for i, path in enumerate(paths)
             for j, k in zip(path, path[1:])]
    edges = vertical + horiz
    ports, owner, rep = {}, {}, {}
    for v in verts:
        inc = [e for e in edges if v in e]
        ports[v] = []
        for word in product(range(2), repeat=len(inc)):
            p = net.raw()
            ports[v].append(p)
            owner[p] = v
            rep[p] = dict(zip(inc, word))

    def bit(p):
        return rep[p][vertical[owner[p][1]]]

    # All unordered conflicts, including two different labels at one vertex.
    pairs = {(p, q) for p, q in combinations(rep, 2)
             if any(rep[p][e] != rep[q][e] for e in rep[p].keys() & rep[q].keys())}
    selected = set()
    for e in edges:
        menu = [(p, q) for p, q in sorted(pairs) if edge(owner[p], owner[q]) == e
                and (e in vertical or (not bit(p) and not bit(q)))]
        assert menu
        selected.update(menu if many else menu[:1])
    nports = len(rep)
    x = [net.raw() for _ in range(3)]
    a = [net.raw() for _ in range(3)]
    t = net.raw()
    S, U = [net.union(AND(p, q) for p, q in sorted(ps))
            for ps in (selected, pairs - selected)]
    z = net.node("~", OR(x[2], AND(AND(t, S), a[2])))

    def path_group(i):
        states = {}
        for j in paths[i]:
            options = [p for layer in range(2) for p in ports[layer, j]
                       if layer ^ bit(p) == i]
            # Forbid every eligible horizontal mismatch even if the guard
            # checks just one of them. Vertical mismatches cannot arise.
            def allowed(p, q):
                return bit(p) or bit(q) or tuple(sorted((p, q))) not in pairs
            states = {q: AND(q, net.union(states[p] for p in states if allowed(p, q)))
                      if states else q for q in options}
        return net.union(states.values())

    groups = [path_group(i) for i in range(2)]
    R = AND(*groups)
    M = AND(AND(a[0], a[1]), a[2])

    def seed(data, use_K=False):
        b, c, y = data
        return OR(AND(z, b if use_K else OR(b, y)), AND(y, OR(b, c)))

    def Y():
        return [OR(j, k) for j, k in zip(x, a)]

    root = AND(t, OR(AND(AND(M, R), seed(x)),
                     OR(AND(S, seed(Y())), AND(U, seed(Y(), True)))))
    assert sum(g[0] == "~" for g in net.nodes) == 1
    cost = sum(g[0] in ("&", "|") for g in net.nodes)
    assert cost <= 216 * len(verts) + 40
    return net, ports, rep, pairs, edges, selected, (S, U, R, z, root), groups, cost


def h(x, y, w):
    return x | (y & w)


def cube(instance):
    net, ports, rep, pairs, edges, selected, ids, groups, cost = instance
    S, U, R, z, root = ids
    # Each Python integer holds one column of 2^16 input evaluations.
    n = len(rep)
    assert n == 16
    full = (1 << (1 << n)) - 1
    raw = [full // ((1 << (1 << j)) + 1) << (1 << j) for j in range(n)]

    def union(masks):
        b = 0
        for word in masks:
            b |= word
        return b

    P = full
    for labels in ports.values():
        P &= union(raw[p] for p in labels)
    # Detect a conflict directly by comparing the ORs of reports on an edge.
    Q = 0
    for e in edges:
        sides = [union(raw[p] for p in rep if rep[p].get(e) == i) for i in range(2)]
        Q |= sides[0] & sides[1]
    bad = union(raw[p] & raw[q] for p, q in selected)
    count = 0
    for data in product((0, full), repeat=7):
        x = list(data[:3])
        a = list(data[3:6])
        t = data[6]
        M = a[0] & a[1] & a[2]
        Y = [i | (Q & j) for i, j in zip(x, a)]
        factor = t & ((P & M) | Q)
        target = factor & h(*Y)
        old_low = factor & Y[2] & (Y[0] | Y[1])
        old_high = factor & (Y[0] | Y[2])
        vals = [net.evaluate(raw + list(data), full, force) for force in (None, 0, full)]
        assert vals[0][root] == target and vals[1][root] == old_low
        assert vals[2][root] == ((old_high & ((full ^ Q) | bad)) | (target & Q))
        assert vals[0][S] == bad and vals[0][U] | bad == Q
        assert not ((vals[0][R] ^ P) & ~Q)
        count += 1 << n
    for p, q in pairs:
        # A single conflict, t high, X zero and just a_y in the bank.
        data = [int(j in (p, q)) for j in range(n)] + [0, 0, 0, 0, 0, 1, 1]
        assert not net.evaluate(data, 1)[root]
        assert net.evaluate(data, 1, 1)[root] == int((p, q) in selected)
    print("selected", len(selected), "of", len(pairs), "cost", cost, "cube", count,
          "all port masks", 1 << n, "consistent occupied", (P & ~Q).bit_count())


def matrices(instance):
    net, ports, rep, pairs, edges, selected, ids, groups, cost = instance
    S, U, R, z, root = ids

    @cache
    def proofs(i):
        op, *args = net.nodes[i]
        if op in ("bit", "~"):
            return [(i,)]
        if op == "|":
            return [(i, side, p) for side, j in enumerate(args) for p in proofs(j)]
        return [(i, p, q) for p in proofs(args[0]) for q in proofs(args[1])]

    @cache
    def support(p):
        op = net.nodes[p[0]][0]
        if op == "bit":
            return 1 << p[0]
        if op == "~":
            return 0
        if op == "|":
            return support(p[2])
        return support(p[1]) | support(p[2])

    incidences = {}

    def visit(p, trail, passed):
        i = p[0]
        rows, cols, ones, count = incidences.setdefault(i, (set(), set(), set(), [0]))
        rows.add(p)
        cols.add(trail)
        count[0] += 1
        if passed:
            ones.add((p, trail))
        op = net.nodes[i][0]
        if op == "|":
            visit(p[2], (i, p[1], trail), passed)
        if op == "&":
            for side in (0, 1):
                visit(p[1 + side], (i, side, p[2 - side], trail), passed)

    passed = 0
    for p in proofs(root):
        data = [(support(p) >> i) & 1 for i in range(len(rep) + 7)]
        keep = net.evaluate(data, 1)[z]
        passed += keep
        visit(p, (), keep)
    for rows, cols, ones, count in incidences.values():
        assert len(rows) * len(cols) == count[0]
        assert len({p for p, c in ones}) * len({c for p, c in ones}) == len(ones)
    # At the group cut the all-zero and all-one vertical words have a
    # crossed filling with only layer zero and with both reports there.
    vert = edges[:len(ports)//2]
    cuts = []
    for g in groups:
        cuts.append({support(p) for p in proofs(g)})
    for crossed in (0, 1):
        side = [sum(1 << p for v in ports if v[0] == crossed for p in ports[v]
                    if rep[p][vert[v[1]]] == (crossed ^ i)
                    and not any(rep[p][e] for e in rep[p] if e not in vert))
                for i in (0, 1)]
        assert all(w in cuts[i] for i, w in enumerate(side))
        data = [((side[0] | side[1]) >> i) & 1 for i in range(len(rep))] + [1,0,0,1,1,1,1]
        values = net.evaluate(data, 1)
        assert values[z] and values[U] and values[R] and values[root] and not values[S]
        assert all(not any(data[p] for p in ports[v]) for v in ports if v[0] != crossed)
    print("tagged proofs", len(proofs(root)), "pass", passed, "matrices", len(incidences),
          "entries", sum(v[3][0] for v in incidences.values()), "width 1, both swaps pass")


if __name__ == "__main__":
    for many in (False, True):
        case = build([0, 1], many)
        cube(case)
        matrices(case)
