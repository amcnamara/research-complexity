"""Count and boundary recurrences on raw labels, including split and OR gates."""
from collections import defaultdict
from itertools import combinations
from functools import cache

from check import build, edge


def audit(owner, pairs, name, enriched):
    l = len(owner)
    m = len(set(owner.values()))
    allbits = (1 << l) - 1
    forbid = tuple((1 << p) | (1 << q) for p, q in pairs)

    @cache
    def independent(word):
        return all(word & e != e for e in forbid)

    @cache
    def boundary(part):
        mask = 0
        for e in forbid:
            if 0 < e & part < e:
                mask |= e & part
        return mask

    # One constant and one gate per leaf, followed by binary gates.
    nodes = [("leaf", 0, 0, 0)]
    nodes += [("leaf", 1 << p, 0, 0) for p in range(l)]
    width = 0

    def add(op, part, g, h):
        nodes.append((op, part, g, h))
        return len(nodes) - 1

    def either(part, ids):
        g = ids[0]
        for h in ids[1:]:
            g = add("or", part, g, h)
        return g

    def tree(labels):
        nonlocal width
        part = sum(1 << p for p in labels)
        live = boundary(part)
        width = max(width, sum(0 < e & part < e for e in forbid))
        if len(labels) == 1:
            return {(0, 0): 0, (1, live if enriched else 0): labels[0] + 1}
        mid = len(labels)//2
        left, right = tree(labels[:mid]), tree(labels[mid:])
        options = defaultdict(list)
        for (i, x), g in left.items():
            for (j, y), h in right.items():
                if not 0 < i+j <= m or not independent(x | y):
                    continue
                key = (i+j, (x | y) & live)
                options[key].append(add("and", part, g, h))
        return {(0, 0): 0, **{k: either(part, gs) for k, gs in options.items()}}

    top = tree(list(range(l)))[m, 0]

    @cache
    def proofs(i):
        op, part, g, h = nodes[i]
        if op == "leaf":
            return [(part, i, ())]
        if op == "or":
            return [(p[0], i, (p,)) for j in (g, h) for p in proofs(j)]
        return [(p[0] | q[0], i, (p, q)) for p in proofs(g) for q in proofs(h)]

    # Independent reference set, not generated from the recurrence.
    expected = {sum(1 << p for p in labels) for labels in combinations(range(l), m)}
    allowed = {word for word in expected if independent(word)}
    assert {p[0] for p in proofs(top)} == (allowed if enriched else expected)
    assert len(proofs(top)) == (len(allowed) if enriched else len(expected))

    replies, states = {}, defaultdict(set)
    occurrences = 0

    def visit(tree, outside, passed):
        nonlocal occurrences
        word, i, children = tree
        op, part, g, h = nodes[i]
        assert not (outside & part) and word & part == word
        assert independent(word | outside) == passed
        if op != "leaf":
            occurrences += 1
            if independent(word):
                state = word & boundary(part)
                states[i].add(state)
                # Equal outside supports include all replies needed here,
                # since the guard on a full threshold proof tests just S.
                key = i, state, outside
                assert replies.setdefault(key, passed) == passed
                assert len(states[i]) <= 1 << width
            else:
                assert not passed
        for child in children:
            visit(child, outside | (word ^ child[0]), passed)

    for p in proofs(top):
        visit(p, 0, independent(p[0]))
    assert nodes[top][1] == allbits
    cost = len(nodes)-1-l
    assert cost <= 6*(l*(l-1)//2)*(4**width if enriched else 1)
    print(name, "refined" if enriched else "plain", "tree width", width,
          "gates", cost, "terms", len(proofs(top)), "passing", len(allowed),
          "binary cuts", occurrences, "boundary replies", len(replies))


def cases():
    _, ports, rep, pairs, edges, selected, _, _, _ = build([0, 1], False)
    owner = {p: v for v, group in ports.items() for p in group}
    canon = {v: next(p for p in ports[v] if all(b == int(v == e[1])
                                                for e, b in rep[p].items()))
             for v in ports}
    anchored = {tuple(sorted((canon[v], canon[w]))) for v, w in edges}
    assert anchored <= pairs
    assert {edge(owner[p], owner[q]) for p, q in anchored} == set(edges)
    assert len(anchored) == len(selected)
    for tag, error in (("selected", selected), ("anchored", anchored), ("all", pairs)):
        for refined in (False, True):
            audit(owner, error, tag, refined)


if __name__ == "__main__":
    cases()
