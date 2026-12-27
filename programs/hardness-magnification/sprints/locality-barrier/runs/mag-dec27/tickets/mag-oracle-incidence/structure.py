"""Small structural checks of affine reduction and forced occurrences."""

from collections import Counter, defaultdict
from functools import reduce
from itertools import product
from operator import xor
from random import Random


def bits(x):
    while x:
        b = x & -x
        yield b.bit_length() - 1
        x ^= b


def parity(rows):
    return reduce(xor, rows, 0)


def affine():
    rng = Random(271227)
    m = 7
    formal = 2
    # Source numbers 0,...,6 are raw. The next two are formal pins.
    # Every test is an actual signed XOR DAG before paths are compressed.
    tests = Counter()
    for trial in range(500):
        first = m + formal
        if trial == 0:
            gates = [(0, 1), (9, 2), (9, 10), (10, 7), (11, 11), (12, 8)]
            terminals = [13, 14, 0, 0]
        else:
            gates = [(rng.randrange(i), rng.randrange(i))
                     for i in range(first, first + rng.randint(5, 16))]
            terminals = rng.choices(range(first + len(gates)), k=rng.randint(2, 5))
        last = first + len(gates)
        sinks = list(range(last, last + len(terminals)))
        sources = {i: [] for i in range(first)}
        sources.update({first + j: list(pair) for j, pair in enumerate(gates)})
        sources.update({i: [u] for i, u in zip(sinks, terminals)})
        relevant = set(sinks)
        outgoing = defaultdict(list)
        for i in reversed(range(last + len(terminals))):
            if i in relevant:
                for pred in sources[i]:
                    outgoing[pred].append(i)
                    relevant.add(pred)
        branches = {i for i in relevant if len(outgoing[i]) >= 2 and i not in (m, m+1)}
        kept = branches | set(sinks)

        def stop(i):
            while i not in kept:
                assert len(outgoing[i]) == 1
                i = outgoing[i][0]
            return i

        # Symbolic raw input masks independently evaluate the uncompressed DAG.
        linear = [1 << i for i in range(m)] + [0] * formal
        for i in range(first, last + len(terminals)):
            linear.append(parity(linear[u] for u in sources[i]))
        own, dest, incoming = defaultdict(list), {}, defaultdict(list)
        for i in range(m):
            if i in relevant:
                own[stop(i)].append(i)
            else:
                assert all(not (linear[u] >> i & 1) for u in sinks)
        for v in sorted(branches):
            dest[v] = [stop(u) for u in outgoing[v]]
            if len(set(dest[v])) < len(dest[v]):
                tests["repeated successors"] += 1
            for u in dest[v]:
                incoming[u].append(v)
        for u in kept:
            assert linear[u] == (parity(1 << j for j in own[u])
                                 ^ parity(linear[j] for j in incoming[u]))
            if len(own[u]) > 1:
                tests["private merges"] += 1
                assert all((linear[v] >> own[u][0] ^ linear[v] >> x) & 1 == 0
                           for x in own[u][1:] for v in sinks)
        light = {v for v in branches if len(own[v]) == 1 and len(dest[v]) == 2}
        degree = Counter(u for v in light for u in dest[v])
        k, high = (1, 2) if trial % 2 else (2, 3)
        low = {v for v in light if degree[v] <= high}
        selected = sorted(v for v in low if all(not k < degree[u] <= high
                                                for u in dest[v]))
        if not selected:
            continue
        tests["nonempty"] += 1
        mask = {v: 1 << i for i, v in enumerate(selected)}
        raw = [0] * m
        side = []
        for v in sorted(kept):
            y = parity(mask.get(j, 0) for j in incoming[v])
            if v in low:
                raw[own[v][0]] = y ^ mask.get(v, 0)
                if y:
                    tests["rewritten"] += 1
            else:
                side.append(y)
        assert all(c.bit_count() <= k + 1 for c in raw)
        assert all(sum(c >> i & 1 for c in raw) <= 3 for i in range(len(selected)))
        assert all(sum(c >> i & 1 for c in side) <= 2 for i in range(len(selected)))

        def apply(rows, z):
            return sum(((a & z).bit_count() % 2) << i for i, a in enumerate(rows))

        seen, outputs = set(), {}
        for z in range(1 << len(selected)):
            x, r = apply(raw, z), apply(side, z)
            assert x not in seen
            seen.add(x)
            for f in range(1 << formal):
                vals = [x >> i & 1 for i in range(m)] + [f & 1, f >> 1]
                for j, (a, b) in enumerate(gates):
                    vals.append(vals[a] ^ vals[b] ^ (j % 2))
                result = tuple(vals[u] for u in terminals)
                assert outputs.setdefault((r, f), result) == result
                tests["evaluations"] += 1
        tests["side collisions"] += len(seen) - len(outputs) // (1 << formal)
    assert all(tests[name] for name in ("rewritten", "side collisions", "private merges",
                                         "repeated successors", "nonempty"))
    print("affine checks", dict(tests))


def bit(op, a, b):
    return op >> (2*a + b) & 1


def force_tables():
    ops = {}
    for op in range(16):
        if not all(any(bit(op, i, j) != bit(op, 1-i, j)
                       if h == 0 else bit(op, j, i) != bit(op, j, 1-i)
                       for i, j in product(range(2), repeat=2)) for h in range(2)):
            continue
        force = [[u for u in (0, 1)
                  if (bit(op, u, 0) == bit(op, u, 1) if h == 0
                      else bit(op, 0, u) == bit(op, 1, u))] for h in range(2)]
        if op in (6, 9):
            assert force == [[], []]
        else:
            assert all(len(s) == 1 for s in force)
            ops[op] = [s[0] for s in force]
    assert len(ops) == 8
    return ops


def forest():
    rng = Random(271228)
    forcing = force_tables()
    ops = list(forcing) + [6, 9]
    raw = 7
    formal = raw
    counts = Counter()

    def evaluate(tree, word):
        if isinstance(tree, int):
            return word >> tree & 1
        op, a, b = tree
        return bit(op, evaluate(a, word), evaluate(b, word))

    for _ in range(250):
        order = list(range(raw)) + [formal]
        rng.shuffle(order)
        candidates = []
        assigned = set()

        def build(seq):
            if len(seq) == 1:
                return seq[0], seq[0]
            j = rng.randrange(1, len(seq))
            l, a = build(seq[:j])
            r, b = build(seq[j:])
            op = rng.choice(ops)
            if 2*j >= len(seq):
                chosen, spare, small, sub, side = a, b, seq[j:], r, 1
            else:
                chosen, spare, small, sub, side = b, a, seq[:j], l, 0
            assert chosen not in assigned
            assigned.add(chosen)
            if op in forcing and formal not in small and chosen != formal:
                assert chosen not in small
                wanted = forcing[op][side]
                pattern = next(x for x in range(1 << raw) if evaluate(sub, x) == wanted)
                controls = {i: pattern >> i & 1 for i in small}
                candidates.append((chosen, controls))
            return (op, l, r), spare

        tree, unused = build(order)
        assert assigned == set(order) - {unused}
        # Simultaneous flips. A second formula may still read each raw input.
        for base in range(1 << raw):
            chosen, fixed = set(), set()
            for target, control in candidates:
                if target in fixed or chosen.intersection(control):
                    continue
                if all((base >> i & 1) == b for i, b in control.items()):
                    chosen.add(target)
                    fixed.update(control)
            if not chosen:
                continue
            counts["nonempty backgrounds"] += 1
            counts["max simultaneous"] = max(counts["max simultaneous"], len(chosen))
            variables = sorted(chosen)
            for incoming in range(2):
                x = base | (incoming << formal)
                start = evaluate(tree, x)
                for subset in range(1 << len(chosen)):
                    y = x ^ sum(1 << variables[i] for i in bits(subset))
                    assert evaluate(tree, y) == start
                    counts["comparisons"] += 1
    assert counts["max simultaneous"] >= 3
    print("forest checks", dict(counts))


if __name__ == "__main__":
    assert __debug__
    affine()
    forest()
