"""Author tests of individual simultaneous reads and of sorter certificates."""
from itertools import permutations, product

from blocks import Tape, bitonic, bits, lookup
from checks import Probe


def bank(size, block, schedule=bitonic):
    w = (size - 1).bit_length()
    t = Tape(size, size * w)
    t.block = block
    queries = [list(range(2 + i*w, 2 + (i+1)*w)) for i in range(size)]
    t.answers = lookup(t, list(range(t.first, t.first + size)), queries,
                       schedule(2 * size), block)
    return t


def certify(t):
    """Emit a fixed unit for each bit on a supplied prefix. Count all ports."""
    g = Probe(t.n + t.length)
    ids = list(range(t.first + t.m))
    checks = []
    for rule in t.rules:
        result = rule(g, ids)
        checks.append(g.same(result, len(ids)))
        ids.append(len(ids))
    assert len(ids) == g.start
    valid = g.all(*checks)
    depths = [0] * g.start
    for _, args in g.gates:
        depths.append(1 + max(depths[j] for j in args))
    return g, valid, depths[valid], 1 + sum(len(a) for _, a in g.gates)


def direct(t, names, x):
    """Independent evaluator of every checked bit using actual word swaps."""
    w = (t.m - 1).bit_length()
    a, b, switches, cuts, scan, answers = t.banks[0]
    tape = [0, 1] + [d for j in names for d in bits(j, w)] + x
    assert len(tape) == a
    records = [(j, 0, v) for j, v in enumerate(x)] + [(j, 1, 0) for j in names]
    for h, step in enumerate(switches, 1):
        for i, j, flag in step:
            assert len(tape) == flag
            swap = records[j][:2] < records[i][:2]
            tape.append(int(swap))
            if swap:
                records[i], records[j] = records[j], records[i]
        if h % t.block == 0 or h == len(switches):
            for key, tag, payload in records:
                tape.extend([tag] + bits(key, w) + [payload])
    assert len(tape) == b and records == sorted(records)
    assert len(cuts) == (len(switches) + t.block - 1) // t.block
    response = [x[key] for key, _, _ in records]
    tape += response
    assert [tape[i] for i in scan] == response
    for step in reversed(switches):
        for i, j, flag in step:
            if tape[flag]:
                response[i], response[j] = response[j], response[i]
            tape.extend((response[i], response[j]))
    assert [tape[i] for i in answers] == response == x + [x[j] for j in names]
    assert len(tape) == t.first + t.length
    return tape


def exhaustive():
    t = bank(4, 3)
    g, ok, depth, ports = certify(t)
    tests = [direct(t, names, bits(x, 4))[2:]
             for names in product(range(4), repeat=4) for x in range(16)]
    distinct = len(tests)
    for src in (tests[0], tests[1830], tests[-1]):
        for i in range(t.n + t.m, len(src)):
            tests.append(src[:i] + [1-src[i]] + src[i+1:])
    assert g.eval(tests)[ok] == (1 << distinct) - 1
    print("all four-way reads", distinct, "corruptions", len(tests) - distinct,
          "trace after x", len(t.rules), "depth", depth, "ports", ports)


def adjacent():
    p, m = 4, 16
    t = bank(m, 3)
    g, ok, depth, ports = certify(t)
    start, end, layers, cuts, _, _ = t.banks[0]
    flags = [f for step in layers for _, _, f in step]
    sites = [site for checkpoint in cuts for site in checkpoint]
    assert (end - start) == len(flags) + len(sites) * 6
    strings = []
    sizes, costs = set(), []
    for pi in permutations(range(p)):
        cases = []
        for z in range(1 << p):
            digits = bits(z, p)
            names = [2*j + d for j, d in zip(pi, digits)] + [m-1]*(m-p)
            tape = direct(t, names, [0]*m)
            cases.append(tape)
            strings.append(tape[2:])
            assert [tape[cuts[-1][3*j+1][0]] for j in pi] == [1-d for d in digits]
            assert all(v == 0 for v in tape[end:])
        toggles = []
        for h in range(p):
            pairs = [(a, cases[z ^ (1 << h)]) for z, a in enumerate(cases)]
            changed = {f for f in flags if any(a[f] != b[f] for a, b in pairs)}
            assert len(changed) == 1
            toggles.extend(changed)
        assert len(set(toggles)) == p
        sizes.add(len(toggles))
        cost = 0
        for site in sites:
            loc = {h for h in range(p) if any(
                any(a[j] != cases[z ^ (1 << h)][j] for j in site)
                for z, a in enumerate(cases))}
            assert len(loc) <= 1
            cost += len(loc)
        costs.append(cost)
    assert g.eval(strings)[ok] == (1 << len(strings)) - 1
    print("adjacent-key cases", len(strings), "variable flags", sizes, "of", len(flags),
          "affected words", min(costs), max(costs), "of", len(sites),
          "trace after x", len(t.rules), "depth", depth, "ports", ports)


if __name__ == "__main__":
    exhaustive()
    adjacent()
