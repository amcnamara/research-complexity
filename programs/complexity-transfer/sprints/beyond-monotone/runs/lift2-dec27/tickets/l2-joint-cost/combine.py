"""Sum two ranks and combine arbitrary circuits a block at a time, gate by gate."""

from random import Random
from bank import Bank, open_circuit
from bands import sorted_bits


def flags(g, ranks, cuts):
    result = []
    layer = [(0, ranks, 1)]
    while layer:
        internal = []
        for lo, hi, flag in layer:
            if hi == lo + 1:
                result.append((lo, flag))
            else:
                j = (lo + hi) // 2
                internal.append((lo, j, hi, flag, g.meet(flag, cuts(j))))
        if not internal:
            break
        left = g.gate("~", g.join(*(node[-1] for node in internal)))
        layer = []
        for lo, mid, hi, flag, right in internal:
            layer.extend([(lo, mid, g.meet(left, flag)), (mid, hi, right)])
    return [v for _, v in sorted(result)]


def fuse(g, blocks):
    # Each block supplies a monotone bank. Recover every negation output.
    all_bits = [v for cuts in blocks for v in cuts[1:-1]]
    count = g.thresholds(all_bits)
    active = flags(g, len(all_bits) + 1, count)
    outputs = []
    for j, cuts in enumerate(blocks):
        other = g.thresholds([v for i, a in enumerate(blocks) if j != i for v in a[1:-1]])
        exact = []
        for p in range(len(cuts) - 1):
            witness = g.join(*(g.meet(f, other(t - p)) for t, f in enumerate(active)))
            exact.append(g.meet(cuts[p], witness))
        bits = len(exact).bit_length() - 1
        outputs.append([g.join(*(z for p, z in enumerate(exact) if not ((p >> b) & 1)))
                        for b in reversed(range(bits))])
    return outputs


def replay_segment(g, mapping, ops, unary):
    it = iter(unary)
    for name, a, b in ops:
        if name == "~":
            mapping.append(next(it))
        else:
            mapping.append(g.gate(name, mapping[a], mapping[b]))
    assert next(it, None) is None


def batch(circuits, groups):
    g = Bank(circuits[0].n)
    positions = [[i for i, op in enumerate(c.ops) if op[0] == "~"] for c in circuits]
    k = max(map(len, positions))
    maps = [[0, 1] + g.inputs for _ in circuits]
    for stage in range(groups):
        bound = k * (stage + 1) // groups - k * stage // groups
        segments, blocks = [], []
        for negs, original, mapping in zip(positions, circuits, maps):
            stop = min(k * (stage + 1) // groups, len(negs))
            end = negs[stop - 1] + 1 if stop else 0
            segment = original.ops[len(mapping) - original.n - 2:end]
            segments.append(segment)
            temp = Bank(len(mapping) - 2)
            temp.ops = segment
            bank, cut, _ = open_circuit(temp, 0)
            clone = list(mapping)
            replay_segment(g, clone, bank.ops, [])
            blocks.append([clone[cut[i]] for i in range(len(cut))])
        start = len(g.ops)
        recovered = fuse(g, blocks)
        used = sum(op[0] == "~" for op in g.ops[start:])
        assert used <= bound + (len(circuits) - 1).bit_length()
        for mapping, segment, outputs in zip(maps, segments, recovered):
            replay_segment(g, mapping, segment, outputs)
    for c, mapping in zip(circuits, maps):
        replay_segment(g, mapping, c.ops[len(mapping) - c.n - 2:], [])
    total = sum(op[0] == "~" for op in g.ops)
    assert total <= k + groups * (len(circuits) - 1).bit_length()
    data = g.evaluate()
    checks = 0
    for c, mapping in zip(circuits, maps):
        assert [data[i] for i in mapping] == c.evaluate()
        checks += (1 << c.n) * len(c.ops)
    return checks


def rank_sum(rng, m, n):
    g = Bank(7)
    base = g.thresholds(g.inputs)
    comparisons, normalized = [], []
    for length in (m, n):
        cuts = [1] + [base(p) for p in sorted(rng.randrange(9) for _ in range(length - 1))] + [0]
        decisions = [rng.choice(g.inputs + [0, 1]) for _ in range(length)]
        comparisons += cuts[1:-1]
        normalized += [g.join(cuts[j + 1], g.meet(cuts[j], decisions[j]))
                       for j in range(length)]
    total = sorted_bits(g, comparisons)
    joint = [1] + sorted_bits(g, comparisons + normalized)
    vals = g.evaluate()
    for x in range(128):
        def bit(i):
            return (vals[i] >> x) & 1
        r = sum(map(bit, comparisons[:m - 1]))
        s = sum(map(bit, comparisons[m - 1:]))
        assert all(bit(v) == (j <= r + s) for j, v in enumerate(total, 1))
        left = bit(normalized[r])
        right = bit(normalized[m + s])
        assert bit(joint[2 * (r + s) + 2]) == (left & right)
        assert bit(joint[2 * (r + s) + 1]) == (left | right)
    return 128


def exercise():
    rng = Random(2703)
    terms = sum(rank_sum(rng, m, n) for m in range(1, 15) for n in range(1, 15))
    print("AND and OR rank pair-word checks", terms)
    checks = count = 0
    for d in (2, 3, 4):
        for k in range(7):
            for t in range(8):
                circuits = []
                for i in range(d):
                    c = Bank(5)
                    size = k if not i else rng.randrange(k + 1)
                    sched = ["~"] * size + [rng.choice("&|") for _ in range(10)]
                    rng.shuffle(sched)
                    pool = [0, 1] + c.inputs
                    for name in sched:
                        a = rng.choice(pool) if t % 2 else pool[-1]
                        b = None if name == "~" else rng.choice(pool)
                        pool.append(c.gate(name, a, b))
                    circuits.append(c)
                for groups in (1, 2, 3, 5, 8):
                    checks += batch(circuits, groups)
                    count += 1
    print("batched circuits", count, "old gate-word checks", checks)


if __name__ == "__main__":
    exercise()
