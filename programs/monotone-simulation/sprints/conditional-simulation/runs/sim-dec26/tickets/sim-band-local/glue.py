"""Truth-table circuit checks and order-only stress tests for the gluing lemma."""

from itertools import combinations, product


def falls(labels):
    return sum(x > y for x, y in zip(labels, labels[1:]))


def profile(words):
    # Cost of the best segmentation into weakly increasing label lists,
    # counting segments directly, independent of the recursive decoder.
    labels = sum(words, ())
    cost = [0]
    for b in range(1, len(labels)+1):
        cost.append(1+min(cost[a] for a in range(b)
                          if tuple(sorted(labels[a:b])) == labels[a:b]))
    d = falls(labels)
    assert cost[-1] == 1+d
    assert d == (sum(map(falls, words)) +
                 sum(left[-1] > right[0] for left, right in zip(words, words[1:])))
    for cap in range(1+max(map(falls, words)), 2+d):
        groups = []
        for part in words:
            if groups and falls(groups[-1]+part) < cap:
                groups[-1] += part
            else:
                groups.append(part)
        assert all(1+falls(g) <= cap for g in groups)
        assert cap*(len(groups)//2) <= d
        assert sum(1+falls(g) for g in groups) <= 3*d+1


def order_tests():
    # At each boundary either append to this block or start the next one.
    cases = 0
    for length in range(1, 9):
        for labels in product((0, 1), repeat=length):
            for split in product((0, 1), repeat=length-1):
                starts = [0] + [j+1 for j, end in enumerate(split) if end] + [length]
                profile([labels[a:b] for a, b in zip(starts, starts[1:])])
                cases += 1
    print("ordered profiles", cases)


class Dag:
    """Bits of a Python integer are the simultaneous values on all words."""

    def __init__(self, n):
        self.n = n
        self.ones = (1 << (1 << n))-1
        self.x = [sum(1 << w for w in range(1 << n) if w >> j & 1) for j in range(n)]
        self.gates = self.nots = 0

    def both(self, a, b):
        self.gates += 1
        return a & b

    def either(self, a, b):
        self.gates += 1
        return a | b

    def inv(self, a):
        self.gates += 1
        self.nots += 1
        return self.ones ^ a

    def union(self, xs):
        v = xs[0]
        for x in xs[1:]:
            v = self.either(v, x)
        return v

    def weights(self):
        levels = [self.ones, self.x[0]]
        for bit in self.x[1:]:
            levels = [self.ones, self.either(levels[1], bit)] + [
                self.either(y, self.both(z, bit)) for z, y in zip(levels[1:], levels[2:])
            ] + [self.both(levels[-1], bit)]
        assert self.gates == self.n*(self.n-1)
        return levels+[0]

    def masks(self, cuts):
        if len(cuts) == 1:
            return cuts
        parents = self.masks(cuts[::2])
        right = [self.both(p, c) for p, c in zip(parents, cuts[1::2])]
        neg = self.inv(self.union(right))
        leaves = []
        for p, r in zip(parents, right):
            leaves.extend([self.both(p, neg), r])
        return leaves + parents[len(right):]


def source(table, inp, n, guess=None, routed=None):
    # Gate tuples (op, inputs...) with zero-based wire numbers.
    # Replace all NOT outputs consistently, even if used in later NOT inputs.
    wires = inp.x+[0, inp.ones]
    transcript = []
    for op, *args in table:
        if op == '~':
            p = wires[args[0]]
            if routed is not None:
                v = routed[len(transcript)]
            elif guess is None:
                v = inp.inv(p)
            else:
                v = 0 if guess[len(transcript)] else inp.ones
            transcript.append(p)
        else:
            f = inp.both if op == '&' else inp.either
            v = f(wires[args[0]], wires[args[1]])
        wires.append(v)
    assert len(wires) == n+2+len(table)
    return wires[-1], transcript


def compact(n, blocks, tables, starts, answers):
    """One signed-address sweep per requested block at a level."""
    dag = Dag(n)
    levels = dag.weights()
    k = len(starts)
    p = (k-1).bit_length()
    pad = 1 << p
    negatives = [sum(t[0] == '~' for t in table) for table in tables]

    def ask(flags, requests, even):
        grouped = {}
        for flag, req in zip(flags, requests):
            if req is not None:
                i, bits, y = req
                assert y == int(not even)
                grouped.setdefault(i, []).append((flag, bits))
        reply = []
        for i, group in grouped.items():
            active = dag.union([f for f, bits in group])
            z = []
            for j in range(negatives[i]):
                parts = [f for f, bits in group if not bits[j]]
                z.append(dag.union(parts) if parts else 0)
            out, ins = source(tables[i], dag, n, routed=z)
            v = dag.ones if even else out
            for bit, frozen in reversed(list(zip(ins, z))):
                v = dag.either(dag.both(bit, frozen), dag.both(dag.either(bit, frozen), v))
            a, b = blocks[i]
            clipped = dag.either(levels[b+1], dag.both(levels[a], v))
            reply.append(dag.both(active, clipped))
        return dag.union(reply) if reply else 0

    flags = [levels[1]]
    step = pad
    while step > 1:
        mids = range(step//2, pad, step)
        result = ask(flags, [starts[m] if m < k else None for m in mids], True)
        neg = dag.inv(result)
        flags = [dag.both(f, d) for f in flags for d in (neg, result)]
        step //= 2
    out = ask(flags, answers+[None]*(pad-k), False)
    assert dag.nots == p
    bound = n*(n-1) + (p+1)*sum(len(t)+3*q+4 for t, q in zip(tables, negatives))
    bound += (2*pad-1)*(1+max(negatives)) + 2*(pad-1) + p
    assert dag.gates <= bound
    return out


def trial(n, blocks, tables):
    words = range(1 << n)
    live = [None]*(1 << n)
    target = 0
    for i, ((a, b), table) in enumerate(zip(blocks, tables)):
        out, bits = source(table, Dag(n), n)
        for w in words:
            if a <= w.bit_count() <= b:
                record = tuple(t >> w & 1 for t in bits)
                live[w] = (i, record, out >> w & 1)
                target |= (out >> w & 1) << w
    rows = sorted(set(live[1:]))
    assert all(live[w] for w in words if w)
    # Identify the exact suffix wired into each comparison.
    dag = Dag(n)
    levels = dag.weights()
    cuts = [levels[1]]
    data = [0]
    starts, answers = [None], [None]
    source_price = 0
    for j, row in enumerate(rows):
        i, record, y = row
        a, b = blocks[i]
        price = dag.gates
        frozen, ins = source(tables[i], dag, n, record)
        v = frozen if y else dag.ones
        for p, digit in reversed(list(zip(ins, record))):
            v = dag.both(v, p) if digit else dag.either(v, p)
        assert dag.gates-price == len(tables[i])
        suffix = dag.either(levels[b+1], dag.both(levels[a], v))
        assert suffix == sum(1 << w for w in words if w and live[w] >= row)
        # The trial makes all cuts for validation. Only run boundaries and
        # run answers need to be retained and billed in a selected circuit.
        if j and rows[j-1][2] > y:
            cuts.append(suffix)
            data.append(0)
            starts.append(row)
            answers.append(None)
            source_price += len(tables[i])+2
        if y and not data[-1]:
            data[-1] = suffix
            answers[-1] = row
            source_price += len(tables[i])+2
    k = len(cuts)
    assert k == 1+falls([row[2] for row in rows])
    before = dag.gates
    assert dag.nots == 0
    masks = dag.masks(cuts)
    result = dag.union([dag.both(p, v) for p, v in zip(masks, data)])
    assert dag.gates-before == 5*k-4
    assert dag.nots == (k-1).bit_length()
    assert result == target
    assert compact(n, blocks, tables, starts, answers) == target
    assert source_price <= (2*k-1)*(max(map(len, tables))+2)
    return k, len(set(x[:2] for x in rows))


def circuits():
    n = 5
    # Input numbers 0,...,4, then zero and one. Shared intermediate gates,
    # nested NOTs, missed ranks and arbitrary behavior outside each interval.
    menus = [
        [('&', 0, 1)],
        [('~', 0), ('|', 7, 1), ('&', 8, 2)],
        [('~', 0), ('&', 7, 2), ('~', 8), ('|', 9, 7), ('&', 10, 3)],
        [('~', 3), ('~', 7), ('~', 2), ('&', 9, 8), ('|', 10, 4)],
        [('~', 2), ('&', 7, 2), ('|', 8, 1)],
    ]
    cases = saved = 0
    for j in range(n):
        for internal in combinations(range(2, n+1), j):
            starts = (1,)+internal+(n+1,)
            intervals = list(zip(starts, (v-1 for v in starts[1:])))
            for tables in product(menus, repeat=j+1):
                runs, count = trial(n, intervals, tables)
                cases += 1
                saved += (runs-1).bit_length() < (count-1).bit_length()
    print("complete circuits", cases, "NOT improvement over attained slots", saved)


if __name__ == "__main__":
    order_tests()
    circuits()
