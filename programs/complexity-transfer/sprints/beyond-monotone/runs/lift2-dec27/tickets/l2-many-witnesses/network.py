"""Symbolic binary test of the two private orientations and movable charge."""
from collections import defaultdict
from functools import reduce
from itertools import combinations, product
from operator import xor


def parity(items):
    return reduce(xor, items, 0)


def check():
    logical = list(combinations(range(4), 2))
    stars = [[e for e, pair in enumerate(logical) if i in pair] for i in range(4)]
    adj, endpoints, paths, ports = [], [], {}, defaultdict(list)
    postorder, labels, top, units = [], {}, set(), {}

    def vertex():
        adj.append([])
        return len(adj)-1

    def link(u, v, label=None):
        e = len(endpoints)
        endpoints.append((u, v))
        adj[u].append(e)
        adj[v].append(e)
        if label is not None:
            labels[e] = label
        if label == "top":
            top.add(e)
        return e

    def tree(items, label):
        v = vertex()
        if len(items) == 1:
            link(v, items[0], label)
        else:
            half = len(items)//2
            for part in [items[:half], items[half:]]:
                link(v, tree(part, label), label)
        postorder.append(v)
        return v

    for u, inc in enumerate(stars):
        for address in product(range(2), repeat=3):
            names = list(zip(inc, address)) + [u]
            path = [vertex() for _ in names]
            for v, name in zip(path, names):
                ports[name].append(v)
            paths[u, address] = (path, [link(v, w) for v, w in zip(path, path[1:])], names)
    for name, leaves in ports.items():
        root = tree(leaves, name)
        if isinstance(name, int):
            units[name] = root
    global_root = tree([units[u] for u in range(4)], "top")
    assert max(map(len, adj)) <= 3
    assert len(set(map(frozenset, endpoints))) == len(endpoints)
    assert len(adj) + len(endpoints) <= 13 * 4 * 4 * 2**3

    def joint(y):
        # The joint player gets only the address word. No singleton argument.
        chosen = [(u, tuple(y[e] for e in inc)) for u, inc in enumerate(stars)]
        bits = {e: 1 for e in top}
        for name, (path, _, _) in paths.items():
            for v in path:
                for e in adj[v]:
                    bits[e] = int(name in chosen)
        for v in postorder:
            free = set(adj[v])-bits.keys()
            assert len(free) <= 1
            if free:
                bits[free.pop()] = parity(bits.get(e, 0) for e in adj[v])
        assert len(bits) == len(endpoints)
        return bits, [paths[name][0][0] for name in chosen]

    def data(e, cell):
        # Low bit is 1, other bits are independent variables.
        return 1 << (1 + 2*e + cell)

    def separate(z):
        def value(name):
            if isinstance(name, int):
                return int(z == name)
            return data(*name)

        bits = {e: value(label) for e, label in labels.items() if label != "top"}
        for _, internal, names in paths.values():
            for j, e in enumerate(internal):
                bits[e] = parity(value(n) for n in names[j+1:])
        # The path on the top tree is selected by z. At the chosen unit
        # root both child slopes are one, but only one child is used by the
        # joint input. Only products have to conserve there.
        for u, root in units.items():
            attachment, = top.intersection(adj[root])
            bits[attachment] = int(u == z)
        for v in postorder:
            free = set(adj[v])-bits.keys()
            assert len(free) <= 1
            if free:
                bits[free.pop()] = parity(bits.get(e, 0) for e in adj[v])
        assert len(bits) == len(endpoints)
        return bits

    # Fixed three-vertex odd charge. Solve the correction independently of
    # both maps. This graph includes every possible singleton unit tree.
    charge = {0, 11, 29}
    bfs, parent = [global_root], {global_root: None}
    for v in bfs:
        for e in adj[v]:
            a, b = endpoints[e]
            w = a ^ b ^ v
            if w not in parent:
                parent[w] = e
                bfs.append(w)
    assert len(bfs) == len(adj)
    mask = [0] * len(endpoints)
    for v in bfs[:0:-1]:
        mask[parent[v]] = int(v in charge) ^ parity(mask[e] for e in adj[v])

    outputs = 0
    private = [separate(z) for z in range(4)]
    for y in product(range(2), repeat=len(logical)):
        a, locations = joint(y)
        frozen = sum(data(e, bit) for e, bit in enumerate(y))
        for z, b in enumerate(private):
            expected = [0]*len(adj)
            for u, v in enumerate(locations):
                expected[v] = int(u == z) ^ parity(data(e, y[e]) for e in stars[u])
            for reverse in (False, True):
                selector, slope = (a, b) if reverse else (b, a)
                # Always multiply one symbolic bit by one concrete Boolean.
                selected = [offset ^ (selector[e]*slope[e]) for e, offset in enumerate(mask)]
                actual = [int(v in charge) ^ parity(selected[e] for e in inc)
                          for v, inc in enumerate(adj)]
                assert actual == expected
                assert [v for v, word in enumerate(actual) if word & ~frozen] == [locations[z]]
                assert actual[locations[z]] & ~frozen == 1
                outputs += 1
    print("guest vertices", len(adj), "edges", len(endpoints),
          "symbolic comparisons", outputs, "independent cells", 2*len(logical))


def isolated_base():
    # Adverse control only. Three incident letters at vertex 0 stay at base.
    # Removing these agreements leaves a triangle on 1,2,3, hence odd order.
    # On its edges retain addresses 1,2 and set cell zero to zero everywhere.
    triangle = [(1, 2), (2, 3), (3, 1)]
    addresses = list(product((1, 2), repeat=3))
    words = list(product((0, 1), repeat=6))

    def signs(row, table):
        return [1-2*table[2*e+cell-1] for e, cell in enumerate(row)]

    tests = 0
    for z in (1, 2, 3):
        for row in addresses:
            matrix_row = []
            for table in words:
                s = signs(row, table)
                terms = [s[0]*s[1]*s[2]]
                for w in (1, 2, 3):
                    away, = [s[e] for e, ends in enumerate(triangle) if w not in ends]
                    terms.append(away * (-1 if w == z else 1))
                for w in (1, 2, 3):
                    incident = [s[e] for e, ends in enumerate(triangle) if w in ends]
                    if incident[0]*incident[1] != (-1 if w == z else 1):
                        assert terms[0]+terms[w] == 0
                matrix_row.append(sum(terms))
            for other in addresses:
                top = [reduce(int.__mul__, signs(other, tab), 1) for tab in words]
                assert sum(v*w for v, w in zip(matrix_row, top)) == 64*int(row == other)
                tests += 1
    print("odd component top-character tests", tests)


if __name__ == "__main__":
    check()
    isolated_base()
