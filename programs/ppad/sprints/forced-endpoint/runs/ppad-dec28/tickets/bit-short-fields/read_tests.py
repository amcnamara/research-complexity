"""Finite checks of exact and ambiguous certificates, using prescribed inputs."""
from collections import Counter
from itertools import product, permutations
from random import Random

from stagger import bank, bitonic, odd_even, bits, decision, keys
from checks import Probe


def verifier(t, relax):
    g = Probe(t.n + t.length + t.m)
    ids = list(range(t.first + t.m))
    tests = []
    for r in t.rules:
        expected = r(g, ids)
        same = g.same(len(ids), expected)
        if relax and r.func is decision:
            left, right = keys(*r.args, g, ids)
            same = g.any(same, g.eq(left, right))
        tests.append(same)
        ids.append(len(ids))
    tests.extend(g.same(v, len(ids)+j) for j, v in enumerate(t.answers))
    out = g.all(*tests)
    levels = [0] * g.start
    hits = Counter([out])
    for _, args in g.gates:
        levels.append(1 + max(levels[j] for j in args))
        hits.update(args)
    return g, out, (levels[out], sum(hits.values()), max(hits.values()))


def reference(t, names, x, exchange_equal=False):
    """Move records explicitly and assemble every claimed bit independently."""
    w = (t.m - 1).bit_length()
    start, end, switches, cuts, scan, replies = t.banks[0]
    trace = [0, 1] + [d for i in names for d in bits(i, w)] + x
    assert len(trace) == start
    packets = [(i, 0, d) for i, d in enumerate(x)] + [(i, 1, 0) for i in names]
    for step, fields in zip(switches, cuts, strict=True):
        for i, j, f in step:
            assert f == len(trace)
            a, b = packets[i][:2], packets[j][:2]
            switch = a > b or (a == b and exchange_equal)
            trace.append(int(switch))
            if switch:
                packets[i], packets[j] = packets[j], packets[i]
        for pos, wires in fields.items():
            assert len(trace) == wires[0]
            for a, tag, d in packets:
                trace.append(([tag]+bits(a, w)+[d])[pos])
    assert len(trace) == end and packets == sorted(packets)
    values = [x[a] for a, _, _ in packets]
    trace.extend(values)
    assert values == [trace[i] for i in scan]
    for step in reversed(switches):
        for i, j, f in step:
            if trace[f]:
                values[i], values[j] = values[j], values[i]
            trace.extend((values[i], values[j]))
    y = [x[a] for a in names]
    assert [trace[i] for i in replies] == values == x + y
    assert len(trace) == t.first+t.length and [trace[i] for i in t.answers] == y
    return trace[2:] + y


def check(g, out, samples, expected):
    assert len(samples) == len(expected)
    observed = g.eval(samples)[out]
    assert observed == sum(int(v) << j for j, v in enumerate(expected))


def exhaustive(schedule):
    size = 4
    t = bank(size, schedule)
    valid, ties, repeated = [], [], 0
    for names in product(range(size), repeat=size):
        for x in range(1 << size):
            a = reference(t, names, bits(x, size))
            b = reference(t, names, bits(x, size), True)
            valid.append(a)
            if a != b:
                ties.append(b)
            if len(set(names)) < size:
                repeated += 1
    # All data bits equal, every name differs, same replies, different routes.
    left = reference(t, [0]*size, [1]*size)
    right = reference(t, [3]*size, [1]*size)
    assert left[-size:] == right[-size:] and left[t.n:-size] != right[t.n:-size]
    hybrids = [a[:t.n] + b[t.n:] for a, b in ((left, right), (right, left))]
    bad_claims = []
    for a in (left, right, valid[1825], valid[-2]):
        for i in range(t.n+size, len(a)):
            bad_claims.append(a[:i] + [1-a[i]] + a[i+1:])
    false_reports = []
    for a in valid:
        i = len(a)-size+len(false_reports) % size
        false_reports.append(a[:i]+[1-a[i]]+a[i+1:])
    for relax in (False, True):
        g, out, cost = verifier(t, relax)
        check(g, out, valid, [True]*len(valid))
        check(g, out, ties, [relax]*len(ties))
        check(g, out, hybrids + false_reports, [False]*(len(hybrids)+len(false_reports)))
        if not relax:
            check(g, out, bad_claims, [False]*len(bad_claims))
        print(schedule.__name__, "relaxed", relax, "valid", len(valid), "repeats", repeated,
              "distinct ties", len(ties), "bad reports", len(false_reports),
              "splices", len(hybrids), "other corruptions", 0 if relax else len(bad_claims),
              "depth/ports/maxfan", cost, "aux", len(t.rules))


def groups(schedule):
    b = 4
    size = b*b
    t = bank(size, schedule)
    g, ok, cost = verifier(t, False)
    rng = Random(127)
    layouts = []
    for _ in range(6):
        half = list(range(b))*(b//2)
        layouts.append(rng.sample(half, len(half)) + rng.sample(half, len(half)))
    largest = 0
    for high in layouts:
        def inputs(groups):
            z, x = [-1]*size, []
            for a, (first, second, data) in enumerate(groups):
                locs = [i for i, j in enumerate(high) if j == a]
                for i, j in zip(locs, first+second, strict=True):
                    z[i] = b*a + j
                x.extend(bits(data, b))
            assert Counter(z) == {b*a+j: 2 for a in range(b) for j in range(b//2)}
            return reference(t, z, x)

        options = list(product(permutations(range(b//2)), permutations(range(b//2)),
                               range(1 << b)))
        base = [rng.choice(options) for _ in range(b)]
        rows, active = [], Counter()
        for a in range(b):
            fiber = [inputs(base[:a] + [v] + base[a+1:]) for v in options]
            rows.extend(fiber)
            for j in range(t.n+size, t.n+t.length):
                if len({sample[j] for sample in fiber}) > 1:
                    active[j] += 1
        assert max(active.values()) == 1
        largest = max(largest, len(active))
        check(g, ok, rows, [True]*len(rows))
    print(schedule.__name__, "two-half cases", len(layouts)*len(rows), "depth/ports/maxfan", cost,
          "max variable bits", largest, "of", len(t.rules), "max active groups", 1)


def widths():
    for n in (2, 4, 8):
        for period in (3, None):
            t = bank(n, period=period)
            g, ok, cost = verifier(t, False)
            samples = [reference(t, z, bits(data, n)) for z in (
                [0]*n, list(range(n)), list(reversed(range(n)))) for data in (0, 1, 85)]
            check(g, ok, samples, [True]*len(samples))
            print("bitonic", n, period, "aux", len(t.rules), "depth/ports/maxfan", cost)


if __name__ == "__main__":
    for s in (bitonic, odd_even):
        exhaustive(s)
        groups(s)
    widths()
