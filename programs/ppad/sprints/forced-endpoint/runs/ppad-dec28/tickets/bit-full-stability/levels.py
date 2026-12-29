"""Check the switched core using the two proved local behaviours on E.

Use parallel bit columns. The protected readout is ordinary at every
prefix, so compute it directly. No off-domain column reclassification.
"""
from functools import reduce
from itertools import product
from operator import or_
from random import Random


def alternate(gate, leaves):
    op = "|"
    while len(leaves) > 1:
        leaves = [gate(op, a, b) for a, b in zip(leaves[::2], leaves[1::2])]
        op = "&" if op == "|" else "|"
    return leaves[0]


def crossed(gate, leaves, copies=True):
    xs = [gate("|", a, b) for a, b in zip(leaves[::2], leaves[1::2])]
    while len(xs) > 2:
        xs = [gate("&", gate("|", a, c), gate("|", b, d))
              for a, b, c, d in zip(xs[::4], xs[1::4], xs[2::4], xs[3::4])]
    if copies:
        xs = [gate("|", x, x) for x in xs]
    return gate("&", *xs)


class Circuit:
    def __init__(self, inputs):
        self.inputs = inputs
        self.ops = []
        self.needs = []
        self.flip = 0

    def gate(self, op, a, b):
        # In this core all computed signals trace to plain binaries,
        # including the sole inverter on the input to the switch.
        i = len(self.ops)
        self.ops.append((op, a, b))
        depends = 0
        for v in (a, b):
            if v >= self.inputs:
                depends |= 1 << (v-self.inputs)
        self.needs.append(depends)
        if op != "!" and depends:
            self.flip |= 1 << i
        return i+self.inputs

    def values(self, cols, frozen, full):
        values = cols.copy()
        for i, (op, a, b) in enumerate(self.ops):
            x, y = values[a], values[b]
            val = full ^ x if op == "!" else (x | y if op == "|" else x & y)
            if (self.flip & frozen) >> i & 1:
                val ^= full
            values.append(val)
        return values

    def ideals(self):
        todo = [0]
        seen = {0}
        while todo:
            mask = todo.pop()
            yield mask
            for i, pre in enumerate(self.needs):
                if not (pre & ~mask):
                    child = mask | (1 << i)
                    if child not in seen:
                        seen.add(child)
                        todo.append(child)

    def order(self, rng):
        mask = 0
        yield mask
        for _ in self.ops:
            ready = [i for i, pre in enumerate(self.needs)
                     if not (mask >> i & 1) and not (pre & ~mask)]
            mask |= 1 << rng.choice(ready)
            yield mask


def inputs(bits):
    count = 1 << bits
    return [int(("0"*(1 << i)+"1"*(1 << i))*(count >> (i+1)), 2)
            for i in range(bits)], (1 << count)-1


def test_columns():
    count = 0
    for s in (4, 16, 64, 256):
        circuit = Circuit(s)
        root = crossed(circuit.gate, list(range(s)))
        assert len(circuit.ops) == s+1
        for i, value in product(range(s), (0, 1)):
            # Highest distinct digit identifies the original sibling level.
            raw = [value if i == j else int((i ^ j).bit_length() % 2 == 0)
                   for j in range(s)]
            assert circuit.values(raw, 0, 1)[root] == value
            count += 1
        if s <= 16:
            cols, full = inputs(s)
            assert circuit.values(cols, -1, full)[root] == reduce(or_, cols)
    bad = Circuit(4)
    root = crossed(bad.gate, list(range(4)), False)
    assert bad.values([1, 0, 0, 0], -1, 1)[root] == bad.values([0]*4, -1, 1)[root]
    print(f"{count} neutral paths, exhaustive frozen columns of lengths 4 and 16, "
          "uncorrected singleton failure")


def build(side, banks, compact=False):
    # The compact fixture has one group of four cells per bank,
    # serving as both a row and a column. Use full square arrays otherwise.
    size = side if compact else side*side
    c = Circuit(len(banks)*2*size)
    before, after = [], []
    gate = c.gate
    for bank, targeted in enumerate(banks):
        start = 2*size*bank
        cells = list(range(start, start+size))
        partners = [i+size for i in cells]
        if not targeted:
            cells = [gate("|", x, y) for x, y in zip(cells, partners)]
        cols = [cells] if compact else [cells[i::side] for i in range(side)]
        late = [(crossed if targeted else alternate)(gate, col) for col in cols]
        early = []
        for i in range(0, size, side):
            row = cells[i:i+side]
            if targeted:
                ys = partners[i:i+side]
                pairs = [gate("|", a, b) for a, b in zip(ys[::2], ys[1::2])]
                partner = alternate(gate, pairs)
                late.append(gate("|", partner, partner))
                row = row + pairs
            early.append(row)
        before.append(early)
        after.append(late)
    j = reduce(lambda a, b: gate("|", a, b), sum(after, []))
    clock = gate("&", j, gate("!", j, j))
    chains = [[reduce(lambda a, b: gate("|", a, b), group, clock)
               for group in rows] for rows in before]
    groups = size//side
    assert len(c.ops) == (3*size*len(banks) + (size//2+3*groups)*sum(banks) + 1)
    return c, chains, after, clock


def verify(side, banks, compact=False, trials=1):
    c, before, after, clock = build(side, banks, compact)
    rng = Random(197)
    if compact:
        raw, full = inputs(c.inputs)
    else:
        # Dedicated singleton rows, one all-zero row and 128 random rows.
        raw = [(rng.getrandbits(128) << (c.inputs+1)) | (1 << i)
               for i in range(c.inputs)]
        full = (1 << (c.inputs+129))-1
    width = c.inputs//len(banks)
    want = [reduce(or_, raw[i:i+width]) for i in range(0, c.inputs, width)]
    count = 0
    for _ in range(trials):
        for mask in c.ideals() if compact else c.order(rng):
            values = c.values(raw, mask, full)
            choose = values[clock]
            for rows, cols, target in zip(before, after, want):
                left = reduce(or_, (values[x] for x in rows))
                right = reduce(or_, (values[x] for x in cols))
                assert (left & (full ^ choose)) | (right & choose) == target
            count += 1
    print(f"side={side} banks={banks} compact={compact} gates={len(c.ops)} "
          f"prefixes={count} parallel assignments={full.bit_length()}")


def antichains(c, raw, full, clock, v, root):
    # Compare all reachable flip patterns to the maximal frozen flips.
    ancestors = []
    for i, direct in enumerate(c.needs):
        ancestors.append(direct | reduce(or_, (ancestors[j] for j in range(i)
                                               if direct >> j & 1), 0))
    pos = [i for i in range(len(c.ops)) if c.flip >> i & 1]
    ideals = {mask & c.flip for mask in c.ideals()}
    by_front = {}
    bad = 0
    checks = 0
    for subset in range(1 << len(pos)):
        pick = [i for j, i in enumerate(pos) if subset >> j & 1]
        front = sum(1 << i for i in pick)
        past = reduce(or_, (ancestors[i] for i in pick), 0)
        if front & past:
            continue
        pattern = (past | front) & c.flip
        assert pattern not in by_front
        by_front[pattern] = front
        for fixed in product((0, full), repeat=len(pick)):
            replacements = dict(zip(pick, fixed))
            values = raw.copy()
            for i, (op, a, b) in enumerate(c.ops):
                x, y = values[a], values[b]
                val = full ^ x if op == "!" else (x | y if op == "|" else x & y)
                if past & c.flip & (1 << i):
                    val ^= full
                values.append(replacements.get(i, val))
            take = values[clock]
            out = (take & values[v]) | ((full ^ take) & values[root])
            checks += 1
            bad += int(out != reduce(or_, raw))
    assert set(by_front) == ideals
    return len(ideals), checks, bad


def split_test(delay=True, wait=True):
    """Old paired gates feed both A's column and B's chain.
    On E only B is needed before c. After c the column is read.
    A separate exact selector evaluates the current inputs.
    """
    c = Circuit(8)
    gate = c.gate
    pairs = [gate("|", i, i+1) for i in range(0, 8, 2)]
    v = alternate(gate, pairs)
    chosen = v if wait else pairs[-1]
    j = gate("|", chosen, chosen)
    clock = gate("&", j, gate("!", j, j))
    first = gate("|", pairs[0], clock) if delay else pairs[0]
    root = reduce(lambda a, b: gate("|", a, b), pairs[1:], first)
    raw, full = inputs(8)
    want = reduce(or_, raw)
    bad = 0
    count = 0
    for mask in c.ideals():
        values = c.values(raw, mask, full)
        take = values[clock]
        out = (take & values[v]) | ((full ^ take) & values[root])
        bad += int(out != want)
        count += 1
    assert (bad == 0) == (delay and wait)
    fronts, checks, wrong = antichains(c, raw, full, clock, v, root)
    assert (bad == 0) == (wrong == 0)
    print(f"delay={delay}, wait={wait}, {bad}/{count} bad prefixes over 256 assignments, "
          f"{fronts} antichains, {wrong}/{checks} bad substitutions")


if __name__ == "__main__":
    test_columns()
    split_test()
    split_test(delay=False)
    split_test(wait=False)
    verify(4, (True, False), True)
    verify(4, (True, True), True)
    for b in [(False, False), (True, False), (True, True)]:
        verify(4, b, trials=32)
    verify(16, (True, False), trials=2)
