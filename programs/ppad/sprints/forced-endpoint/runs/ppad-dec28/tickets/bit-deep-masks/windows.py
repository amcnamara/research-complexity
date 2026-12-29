"""Finite checks of grouped query assembly. No graph construction or endpoint search."""

from collections import defaultdict
from itertools import product
from random import Random


S = tuple(range(5))  # P0 P1 P2 N0 N1
D = [frozenset(S) - {e, 3 + e % 2} for e in range(3)] + [frozenset(S)]
MIX = (0, 1, 2, 0, 1)
RARE = (1, 0, 0, 2, 0)
LEFT = (1, 0, 0, 0, 0)
RIGHT = (0, 0, 0, 1, 0)


def row(pair, v):
    p, t = pair
    return D[t if p is None else t[v[p]]]


def legal(inst, v, n):
    return all(v[j] in row(inst[j], v) for j in range(n))


def varying(available, target):
    return len({target[a] for a in available}) > 1


def paths(start, rules):
    if not rules:
        yield (), start
        return
    for digit in sorted(start):
        for tail, allowed in paths(D[rules[0][digit]], rules[1:]):
            yield (digit,) + tail, allowed


def plan(inst, length):
    # The receiver of this record gets no parent indices except in "direct".
    depth, reach, incoming = [], [], []
    direct, grouped = {}, defaultdict(list)
    for j, (k, table) in enumerate(inst):
        depth.append(0 if k is None else 1 + depth[k])
        states = {table} if k is None else {table[a] for a in reach[k]}
        incoming.append(states)
        reach.append(set().union(*(D[e] for e in states)))
        if len(states) == 1:
            direct[j] = None, min(states)
            continue
        trail = [k]
        while len(trail) <= length and inst[trail[-1]][0] is not None:
            trail.append(inst[trail[-1]][0])
        u = trail[-1]
        rules = tuple(inst[a][1] for a in trail[-2::-1])
        if any(not any(varying(allowed, table) for _, allowed in paths(D[e], rules))
               for e in incoming[u]):
            direct[j] = k, table
            continue
        grouped[depth[k] % (length + 3), rules, table].append((j, trail[::-1]))

    templates = []
    for (_, rules, table), targets in grouped.items():
        # "marked" is temporary preprocessing information.
        marked, starts, choices, z = {}, {}, [], {}
        for _, trail in targets:
            for step, node in enumerate(trail):
                assert marked.setdefault(node, (trail[0], step)) == (trail[0], step)
        tx, rx = {}, {}
        for j, (p, rule) in enumerate(inst):
            options = [D[rule]] if p is None else [D[rule[x]] for x in choices[p]]
            if j in marked:
                assert len(options) == 1
                u, step = marked[j]
                if step == 0:
                    starts[u] = next((trail, allowed)
                                     for trail, allowed in paths(options[0], rules)
                                     if varying(allowed, table))
                trail, allowed = starts[u]
                if step < len(trail):
                    choices.append((trail[step],))
                else:
                    assert allowed == options[0]
                    a, b = next((a, b) for a, b in product(sorted(allowed), repeat=2)
                                if table[a] != table[b])
                    test = min(D[table[a]] ^ D[table[b]])
                    z[j] = test
                    tx[j] = (a, b) if test in D[table[b]] else (b, a)
                    choices.append(tx[j])
            else:
                common = min(frozenset.intersection(*options))
                if p in tx and rule == table and any(t == j for t, _ in targets):
                    rx[j] = common, z[p]
                    choices.append(rx[j])
                else:
                    choices.append((common,))
        assert set(rx) == {j for j, _ in targets}
        templates.append((table, [q[0] for q in choices], tx, rx))
    return direct, templates


def probe(template, c, v, n):
    table, default, tx, rx = template
    q = default.copy()
    for k, alternatives in tx.items():
        q[k] = alternatives[c in D[table[v[k]]]]
    for j, pair in rx.items():
        q[j] = pair[j < n and v[j] == c]
    return q


def check(inst, length, cases, expected=0):
    direct, templates = plan(inst, length)
    bad = sum(t is not None for t, _ in direct.values())
    if expected is not None:
        assert bad == expected, (bad, expected)
    total = queries = 0
    for v, n in cases:
        total += 1
        ok = all(v[j] in row(record, v) for j, record in direct.items() if j < n)
        for witness in templates:
            for c in S:
                q = probe(witness, c, v, n)
                # One entire word reply. Independently check even irrelevant groups.
                reply = legal(inst, q, len(inst))
                queries += 1
                expected_reply = all(c in row(inst[j], v) for j in witness[3]
                                     if j < n and v[j] == c)
                assert reply == expected_reply
                ok &= reply
        assert ok == legal(inst, v, n)
    return total, queries, len(templates), bad


def cases(inst, count, rng):
    for i in range(count):
        v = []
        for edge in inst:
            v.append(rng.choice(sorted(row(edge, v))))
        n = rng.randrange(len(inst) + 1)
        if i % 3 and n:
            k = rng.randrange(n)
            v[k] = rng.choice(S)
        if i % 3 == 2:
            for k in range(n, len(inst)):
                v[k] = rng.choice(S)
        yield v, n


def binary(d):
    internal = [(None, 1)]
    for i in range(1, 2 ** (d + 1) - 1):
        internal.append(((i - 1) // 2, LEFT if i % 2 else RIGHT))
    first = 2 ** d - 1
    n = len(internal)
    return internal + [(i, RARE) for i in range(n - 1, first - 1, -1)] * 2


def main():
    rng = Random(1007)
    small = [(None, 1), (0, LEFT), (1, RARE), (1, RARE), (3, MIX)]
    for length in (0, 1):
        print("exhaustive", length, check(
            small, length, ((v, n) for v in product(S, repeat=5)
                            for n in range(6)), 2 if length == 0 else 0))

    # Unbounded depth at fixed L. Two spines, shared parents and short windows.
    chain = [(None, 3)] + [(i - 1, MIX) for i in range(1, 256)]
    print("chain", check(chain, 0, cases(chain, 240, rng)))
    deep = [(None, 1), (None, 2)]
    for j in range(2, 122):
        deep.append((j - 2, MIX))
    for i in range(116):
        deep.append((rng.randrange(6, 122), RARE))
    print("branches", check(deep, 2, cases(deep, 240, rng)))
    for length in range(3):
        counts = []
        for _ in range(35):
            inst = [(None, rng.randrange(4))]
            for j in range(1, 24):
                table = tuple(rng.randrange(4) for _ in S)
                inst.append((rng.randrange(j), table))
            counts.append(check(inst, length, cases(inst, 25, rng), None))
        print("random", length, tuple(map(sum, zip(*counts))))

    comb = [(None, 1)] + [(i - 1, LEFT) for i in range(1, 15)]
    comb += [(i, RARE) for i in range(15)]
    print("comb", check(comb, 2, cases(comb, 90, rng), None))
    tree = binary(5)
    print("tree", check(tree, 2, cases(tree, 90, rng), None))

    # All possible active sets on the branching core, by extension one level
    # at a time. Inactive parents cannot activate any child.
    patterns = {(0,)}
    for depth in range(1, 10):
        patterns = {child for pat in patterns
                    for child in product(*[(None, 2*k + 1, 2*k + 2) for k in pat])}
        patterns = {tuple(x for x in children if x is not None) for children in patterns}
        assert max(map(len, patterns)) == 1 and len(patterns) == 2**depth + 1
    print("branching", depth, len(patterns) - 1, max(map(len, patterns)))


if __name__ == "__main__":
    main()
