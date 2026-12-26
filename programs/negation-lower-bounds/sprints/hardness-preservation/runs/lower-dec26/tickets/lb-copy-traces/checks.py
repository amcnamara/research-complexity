"""Finite tests of the loss records and the homogeneous-background control."""

from itertools import product
from random import Random


class DAG:
    def __init__(self, inputs):
        self.inputs = inputs
        self.gates = []

    def gate(self, op, u, v):
        index = self.inputs + len(self.gates)
        self.gates.append((op, u, v))
        return index

    def tables(self, inputs):
        values = list(inputs)
        assert len(values) == self.inputs
        for op, u, v in self.gates:
            a, b = values[u], values[v]
            values.append(a | b if op == "or" else a & b)
        return values

    def traces(self, inputs, full):
        values = list(inputs)
        traces = set()
        for op, u, v in self.gates:
            a, b = values[u], values[v]
            if op == "or":
                union = a | b
                if union != full and union != a and union != b:
                    traces.add(union)
                values.append(union)
            else:
                values.append(a & b)
        return len(traces)

    def pins(self):
        return [i for _, u, v in self.gates for i in (u, v)]


def rails(q):
    """Bit masks on the full q-bit cube, interleaved zero and one indicators."""
    full = (1 << (1 << q)) - 1
    masks = []
    for j in range(q):
        one = sum(1 << w for w in range(1 << q) if w & (1 << j))
        masks.extend([full ^ one, one])
    return full, tuple(masks)


def decoder(dag, pairs):
    nodes = pairs[0]
    for pair in pairs[1:]:
        nodes = tuple(dag.gate("or", u, v) for u in nodes for v in pair)
    return nodes


def one_block(q):
    full, inputs = rails(q)
    dag = DAG(2 * q)
    last = decoder(dag, [(2 * j, 2 * j + 1) for j in range(q)])
    values = dag.tables(inputs)
    assert len({values[g] for g in last}) == 2**q
    assert dag.traces(inputs, full) >= 2**q
    pins = dag.pins()
    for w in range(2**q):
        falls = [int((v & (1 << w)) == 0) for v in values]
        assert sum(falls[dag.inputs:]) == q - 1
        assert sum(falls[i] for i in pins) == 2**q - 2 + 2 * (q - 1)
    return q - 1, 2**q - 2 + 2 * (q - 1)


def common_dag(t, q):
    dag = DAG(2 * t * q)
    rows = []
    xor = []
    for j in range(q):
        both = parity = (2 * j, 2 * j + 1)
        for block in range(1, t):
            k = 2 * (block * q + j)
            both = (dag.gate("and", both[0], k), dag.gate("and", both[1], k + 1))
            a, b = parity
            parity = (
                dag.gate("or", dag.gate("and", a, k), dag.gate("and", b, k + 1)),
                dag.gate("or", dag.gate("and", a, k + 1), dag.gate("and", b, k)),
            )
        rows.append(both)
        xor.append(parity)
    decoder(dag, rows)
    decoder(dag, xor)
    return dag


def backgrounds(t, q):
    full, free = rails(q)
    dag = common_dag(t, q)

    def fixed(word):
        return tuple(full if v in (a, 2) else 0 for v in word for a in (0, 1))

    high = (2,) * q
    assert fixed(high) == (full,) * (2 * q)
    words = list(product(range(3), repeat=q))
    fixed_rows = {w: fixed(w) for w in words}
    minimal = {w for w in words if 2 not in w}
    kinds = {"high": [], "minimal": [], "mixed": [], "partial": []}
    for i in range(t):
        for ctx in product(words, repeat=t - 1):
            rows = [fixed_rows[w] for w in ctx]
            rows.insert(i, free)
            u = dag.traces(sum(rows, ()), full)
            if all(w == high for w in ctx):
                kind = "high"
            elif all(w in minimal for w in ctx):
                kind = "minimal"
            elif all(w == high or w in minimal for w in ctx):
                kind = "mixed"
            else:
                kind = "partial"
            kinds[kind].append(u)
    assert min(kinds["high"] + kinds["minimal"]) >= 2**q
    special = [(0,) * q, (1,) * q] + [high] * (t - 3)
    inputs = sum((fixed_rows[w] for w in special), ()) + free
    assert dag.traces(inputs, full) == 0
    print("common gates", len(dag.gates))
    for kind, counts in kinds.items():
        print(kind, "sections", len(counts), "range", min(counts), max(counts),
              "empty", counts.count(0))


def records(seed, q=4):
    """Events are computed directly from truth tables on the allowed words."""
    rng = Random(seed)
    m = 2 * q
    full, free = rails(q)
    dag = DAG(m + 2)
    for _ in range(40):
        n = dag.inputs + len(dag.gates)
        dag.gate(rng.choice(("and", "or")), rng.randrange(n), rng.randrange(n))
    start = dag.tables([1] * m + [0, 1])
    values = dag.tables(free + (0, full))
    pins = dag.pins()
    gates = range(dag.inputs, len(start))
    possible = [g for g in gates if start[g] and values[g] != full]
    assert possible
    by_word = []
    for w in range(1 << q):
        losses = {g for g, v in enumerate(values) if start[g] and not v & (1 << w)}
        by_word.append(losses)
    budget = max(sum(g in losses for g in pins) for losses in by_word)
    witnesses = [rng.choice([s for s in by_word if g in s]) for g in possible]
    n = len(witnesses)
    frequency = [sum(g in s for s in witnesses) for g in range(len(start))]
    assert sum(frequency[g] for g in pins) <= n * budget
    top = n.bit_length()
    charge = 0
    for r in range(1, top + 1):
        rare = {g for g, f in enumerate(frequency) if (f << r) <= n}
        boundary = set(range(m)) & rare
        for g, (_, u, v) in enumerate(dag.gates, dag.inputs):
            if g in rare and (u not in rare or v not in rare):
                boundary.add(g)
        seen = {}
        hits = {}
        for gate, s in zip(possible, witnesses):
            key = frozenset(s & boundary)
            assert seen.setdefault(key, s & rare) == s & rare
            if gate in rare:
                hits[key] = hits.get(key, 0) + 1
                assert hits[key] <= budget
        charge += len(boundary) << (top - r)
    assert charge <= (m + 2 * budget) << top
    return n, top, n - len({frozenset(s) for s in witnesses})


def slot_control():
    """Independent two-label components after contracting the split paths."""
    for x, y in product(range(2), repeat=2):
        flags = ((x, y), (1, 1))
        matches = sum(flags[0][j] * flags[1][1 - j] for j in range(2))
        assert bool(matches) == bool(x or y)
    q = 3
    vectors = {frozenset(2 * j + b for j, b in enumerate(word))
               for word in product(range(2), repeat=q)}
    assert len(vectors) == 2**q
    assert all(not a < b for a, b in product(vectors, repeat=2))
    print("two-label words", 4, "independent minimal vectors", len(vectors))


if __name__ == "__main__":
    for width in range(2, 10):
        counts = one_block(width)
    print("width 9 gate and pin losses", *counts)
    backgrounds(4, 3)
    slot_control()
    tests = [records(seed) for seed in range(256)]
    print("DAGs", len(tests), "labels, scales, repeated witnesses",
          *(sum(column) for column in zip(*tests)))
