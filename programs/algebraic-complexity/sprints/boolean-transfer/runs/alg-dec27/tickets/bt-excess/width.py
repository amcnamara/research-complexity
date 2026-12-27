"""Finite tests of width.md with explicit polynomials, small cuts and long runs."""
from collections import Counter
from functools import cache
from itertools import product
from random import Random

import correction as c


@cache
def shapes(t):
    if t == 1:
        return (None,)
    return tuple((left, right) for i in range(1, t)
                 for left in shapes(i) for right in shapes(t-i))


def nodes(tree):
    # Postorder indices. Children are always numbered below their parent.
    result = []

    def visit(branch):
        children = () if branch is None else tuple(map(visit, branch))
        result.append(children)
        return len(result)-1

    visit(tree)
    return result


def partition(children, limit):
    open_at, pieces = {}, []
    for v, kids in enumerate(children):
        piece, cuts = [v], 0
        for u in kids:
            if u in open_at:
                cells, k = open_at.pop(u)
                piece.extend(cells)
                cuts += k
            else:
                cuts += 1
        if len(piece) >= limit or cuts == 2:
            pieces.append(piece)
        else:
            open_at[v] = piece, cuts
    pieces.extend(cells for cells, _ in open_at.values())
    assert sorted(v for a in pieces for v in a) == list(range(len(children)))
    assert len(pieces) <= 2*(len(children)//limit)+1
    assert max(map(len, pieces)) < 2*limit
    group = {v: i for i, cells in enumerate(pieces) for v in cells}
    crossing, touch = [], Counter()
    for v, kids in enumerate(children):
        for side, u in enumerate(kids):
            if group[v] != group[u]:
                crossing.append((v, side, u))
                touch.update((group[v], group[u]))
    assert max(touch.values(), default=0) <= 3
    assert len(crossing) == len(pieces)-1
    return pieces, crossing, group


def path_table(dag):
    value = [c.words(dag[:i+1], 0).get((), {}) for i in range(len(dag))]
    table = []
    for i, (op, *args) in enumerate(dag):
        row = [{} for _ in dag]
        row[i] = c.ONE
        if op in "*+-":
            for side, child in enumerate(args):
                if op == "*":
                    weight = value[args[1-side]]
                else:
                    weight = c.scale(c.ONE, -1 if op == "-" and side else 1)
                for j, val in enumerate(table[child]):
                    row[j] = c.add(row[j], c.mul(val, weight))
        table.append(row)
    return table


def component_sum(dag, path, children, pieces, crossing, word):
    # Explicitly sum all fixed cut states, using a DP only within each piece.
    labels = dict(zip((v for v, kids in enumerate(children) if not kids), word, strict=True))
    states = {v: [i for i, gate in enumerate(dag)
                  if (gate[0] == "*" if kids else gate == ("x", labels[v]))]
              for v, kids in enumerate(children)}
    fixed = sorted({k for a, _, b in crossing for k in (a, b)})
    result = {}
    for values in product(*(states[v] for v in fixed)):
        known = dict(zip(fixed, values))
        total = c.ONE
        for cells in pieces:
            partial = {}
            root = max(cells)
            for v in sorted(cells):
                row = {}
                for a in states[v]:
                    if known.get(v, a) != a:
                        continue
                    val = path[-1][a] if v == len(children)-1 else c.ONE
                    for side, u in enumerate(children[v]):
                        start = dag[a][side+1]
                        if u in partial:
                            edge = {}
                            for b, w in partial[u].items():
                                edge = c.add(edge, c.mul(path[start][b], w))
                        else:
                            edge = path[start][known[u]]
                        val = c.mul(val, edge)
                    row[a] = val
                partial[v] = row
            local = {}
            for weight in partial[root].values():
                local = c.add(local, weight)
            total = c.mul(total, local)
            if not total:
                break
        result = c.add(result, total)
    return result


def scan(word, source, r):
    # Recover the unique lists from endpoint ranks and source positions.
    keys = sorted((i, j) for j, i in enumerate(word))
    t, b = len(keys), min(len(keys), r)
    ranks = [(j+1)*t//b for j in range(b)]
    ends = [keys[u-1] for u in ranks]
    lists = {}
    for j, i in enumerate(word):
        dest = next(v for v, top in enumerate(ends) if (i, j) <= top)
        lists.setdefault((source[j], dest), []).append((i, j))
    out = []
    last, count = None, 0
    for v, top in enumerate(ends):
        block = sorted(pair for (s, k), vals in lists.items() if k == v for pair in vals)
        assert block[-1] == top and len(block) == ranks[v]-v*t//b
        if v:
            assert block[0] > ends[v-1] and last == ends[v-1][0]
        for i, _ in block:
            if last != i:
                if count:
                    out.append((last, count))
                last, count = i, 0
            count += 1
    out.append((last, count))
    assert out == sorted(Counter(word).items())
    return out


def check_dags():
    x, y = ("x", 0), ("x", 1)
    dags = [
        [x, y, ("+", 0, 1), ("*", 2, 2), ("*", 3, 3)],
        [x, x, y, ("*", 0, 2), ("+", 3, 1), ("*", 4, 4)],
        [x, y, ("*", 0, 1), ("*", 1, 0), ("-", 2, 3)],
        [x, y, ("c", 2), ("-", 0, 1), ("*", 3, 2), ("*", 4, 3), ("+", 5, 0)],
    ]
    cases = nonempty = 0
    for c.p in (2, 3):
        for dag in dags:
            path = path_table(dag)
            expected = c.words(dag, 4)
            for t in range(1, 5):
                for limit in (1, 2, 3, 20):
                    actual, weighted = {}, {}
                    for shape in shapes(t):
                        children = nodes(shape)
                        pieces, cross, group = partition(children, limit)
                        src = [group[v] for v, kids in enumerate(children) if not kids]
                        for w in product(range(2), repeat=t):
                            term = component_sum(dag, path, children, pieces, cross, w)
                            cases += 1
                            nonempty += bool(term)
                            c.accumulate(actual, w, term)
                            for i, count in scan(w, src, len(pieces)):
                                term = c.mul(term, c.weight(i, count))
                            weighted = c.add(weighted, term)
                    assert actual == {w: val for w, val in expected.items() if len(w) == t}
                    assert weighted == c.hasse(expected.get((), {}), t)
    print("shape-word computations", cases, "nonzero", nonempty)


def check_large():
    rng = Random(746)
    count = 0
    for t in range(1, 10):
        for tree in shapes(t):
            for limit in range(1, 2*t+1):
                partition(nodes(tree), limit)
                count += 1
    print("small partitions", count)
    count = 0
    for h in (8, 27, 128, 256):
        for mode in ("left", "right", "balanced", "mixed"):
            def split(size):
                if size == 1:
                    return None
                left = {"left": 1, "right": size-1, "balanced": size//2,
                        "mixed": rng.randrange(1, size)}[mode]
                return (split(left), split(size-left))
            children = nodes(split(2*h))
            for r in (3, 9, 16, 32, 64, 128):
                pieces, _, _ = partition(children, (16*h+r-1)//r)
                assert len(pieces) <= r
                count += 1
    print("larger partitions", count)
    count = 0
    for t in range(1, 8):
        for w in product(range(3), repeat=t):
            for r in range(1, t+3):
                scan(w, [rng.randrange(r) for _ in w], r)
                count += 1
    for r in (3, 7, 16, 41, 128):
        assert scan([2]*128, [j % r for j in range(128)], r) == [(2, 128)]
    print("run scans", count+5)


if __name__ == "__main__":
    check_dags()
    check_large()
