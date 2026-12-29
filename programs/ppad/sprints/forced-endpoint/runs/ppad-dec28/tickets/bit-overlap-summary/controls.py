"""Switch-order and bank checks on five symbols with prefix dependence."""
from collections import Counter
from itertools import product

D = tuple(range(5))  # P0,P1,P2,N0,N1
FREE = [set(D)-{e, 3 + e % 2} for e in range(3)] + [set(D)]
DEFAULT = [2, 2, 0, 0]
MATE = [{1: 4, 4: 1, 0: 3, 3: 0}]*2 + [{1: 4, 4: 1, 2: 3, 3: 2}]*2


def sign(v):
    return (-1)**sum(c >= 3 for c in v)


def switch(v, i, c):
    return v[:i]+(c,)+v[i+1:]


def ordered():
    fail = [0, 0]
    rebuilt = 0
    for a in range(4):
        for table in product(range(4), repeat=5):
            same = len({t // 2 for t in table}) == 1
            valid = {(u, v) for u in FREE[a] for v in FREE[table[u]]}
            assert sum(map(sign, valid)) == 1

            def move(w, first, repair):
                out = w
                for i in ((0, 1) if first else (1, 0)):
                    s = a if i == 0 else table[w[0]]
                    if w[i] != DEFAULT[s]:
                        out = switch(w, i, MATE[s][w[i]])
                        if repair and i == 0:
                            out = out[0], DEFAULT[table[out[0]]]
                        return out
                return None

            if same:
                for k in (0, 1):
                    fail[k] += any(move(w, k == 0, False) not in valid | {None} for w in valid)
            for repair in ([False, True] if same else [True]):
                holes = 0
                for w in valid:
                    v = move(w, False, repair)
                    if v is None:
                        assert sign(w) == 1
                        holes += 1
                    else:
                        assert v in valid and sign(v) == -sign(w)
                        assert move(v, False, repair) == w
                assert holes == 1
                rebuilt += int(repair)
    assert fail == [144, 0] and rebuilt == 4096
    print("first failures, last failures, rebuilt tables", *fail, rebuilt)


def bank(parent, tables):
    r = len(parent)
    w = tuple(min(set.intersection(*(FREE[e] for e in row)) & {0, 1, 2}) for row in tables)
    words = list(product(D, repeat=r))

    def allowed(v, i):
        x = 0 if parent[i] is None else v[parent[i]]
        return FREE[tables[i][x]]

    legal = {v for v in words if all(c in allowed(v, i) for i, c in enumerate(v))}
    assert w in legal

    def prefix(v, i):
        return v[:i]+w[i:] in legal

    def base(v):
        i = next(i for i in range(r) if v[i] != w[i])
        a, b = sorted({0, 1, 2} - {w[i]})
        return switch(v, i, {a: 3, b: 4, 3: a, 4: b}[v[i]])

    def proposal(key):
        k, v, i = key
        if k == "old":
            return None if v == w else ("t", v, r)
        if v == w or not prefix(v, i-1):
            return ("s" if k == "t" else "t", v, i)
        if k == "s":
            return ("s", base(v), 1) if i == 1 else ("t", v, i-1)
        if prefix(v, i):
            return ("old", v, 0) if i == r else ("s", v, i+1)
        bad = [d for d in D if not prefix(switch(v, i-1, d), i)]
        assert len(bad) == 2 and v[i-1] in bad
        d = bad[0] if bad[1] == v[i-1] else bad[1]
        return ("t", switch(v, i-1, d), i)

    nodes = {(k, v, i): sign(v) * (1 if k == "s" else -1)
             for k, v, i in product(("s", "t"), words, range(1, r+1))}
    nodes.update({("old", v, 0): sign(v) for v in legal})
    edges = {z: proposal(z) for z in nodes}
    assert sum(nodes.values()) == 1 and [z for z in nodes if edges[z] is None] == [("old", w, 0)]
    for z, p in edges.items():
        if p is not None:
            assert nodes[z] == -nodes[p] and edges[p] == z
    return len(nodes)


if __name__ == "__main__":
    ordered()
    checks = Counter()
    for a in range(4):
        for row in product((0, 2), repeat=5):
            checks["tables"] += 1
            checks["names"] += bank((None, 0), ((a,)*5, row))
            for i in (0, 1):
                checks["tables"] += 1
                checks["names"] += bank((None, 0, i), ((a,)*5, row, row[::-1]))
    print(dict(checks))
