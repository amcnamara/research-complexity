"""Finite tests for signals.md. No assumptions about exact large-circuit costs."""
from itertools import product
from math import comb

def apply(key, wires, mask):
    op, i, j = key
    x, y = wires[i], wires[j]
    return (x & y, x | y, x ^ mask)[op]


def gates(n):
    return [*product(range(2), range(n), range(n)),
            *((2, i, i) for i in range(n))]


def encode(inputs, trace, output, mask):
    values = list(inputs)
    for key in trace:
        values.append(apply(key, values, mask))
    positives = values[output]
    ids, dictionary, labels, args = {}, [], [], set()
    for i, word in enumerate(values):
        if i < len(inputs):
            entry = i
        else:
            op, x, y = trace[i-len(inputs)]
            entry = op, labels[x], labels[y]
            args.add(entry)
        sig = word & positives
        if sig not in ids:
            ids[sig] = len(ids)
            dictionary.append(entry)
        labels.append(ids[sig])
    sample = 0
    for pos in range(mask.bit_length()):
        if positives >> pos & 1:
            candidate = sample | 1 << pos
            if len({v & sample for v in ids}) < len({v & candidate for v in ids}):
                sample = candidate
    assert len({v & sample for v in ids}) == len(ids)
    assert sample.bit_count() <= len(ids)-1
    return positives, (dictionary, labels[:len(inputs)], labels[output], sample, sorted(args))


def decode(inputs, mask, data):
    dictionary, labels, out, sample, args = data
    rep = []
    for entry in dictionary:
        rep.append(inputs[entry] if isinstance(entry, int) else apply(entry, rep, mask))
    index = {v & sample: i for i, v in enumerate(rep)}
    passing = rep[out]
    for x, label in zip(inputs, labels, strict=True):
        passing &= ~(x ^ rep[label])
    before = passing
    for key in args:
        result = apply(key, rep, mask)
        passing &= ~(result ^ rep[index[result & sample]])
    return passing, before, rep[out]


def enumeration():
    # All ordered traces of three gates on two bits and constants.
    inputs = [0, 15, 12, 10]
    n = repeated = wrong_output_alone = need_constraints = 0
    outputs = set()
    for trace in product(gates(4), gates(5), gates(6)):
        truth, data = encode(inputs, trace, -1, 15)
        got, before, raw = decode(inputs, 15, data)
        assert truth == got
        outputs.add(truth)
        repeated += len(data[-1]) < 3
        wrong_output_alone += truth != raw
        need_constraints += before != truth
        n += 1
    assert outputs == set(range(16)) - {6, 9} and repeated and need_constraints
    print(n, "traces,", repeated, "with merged keys,", wrong_output_alone,
          "where output alone fails,", need_constraints, "needing gate equations after input checks")


def selectors():
    # 3-bit Z, two r bits, two p bits. Use three E selectors.
    # One dummy fourth spare, two selected bits. Bits within w are packed
    # as p-vectors. No field or minimum-size assumption is made.
    mask = 15
    signals = [0, mask, 12, 10, 3, 5, 6, 9]
    total = probes = 0
    for payload in range(16):
        choices = sorted({x & payload for x in signals})
        wires = [next(x for x in signals if x & payload == v) for v in choices]
        seen = set()
        for ws in product(wires, repeat=3):
            final = []
            for z, y, x, e, r in product(range(8), range(2), range(4), range(16), range(4)):
                g = payload if z == 7 else mask if z == 6 else (z*5+r*3) & mask
                h = 0
                for i, bit in enumerate(ws):
                    if e >> i & 1:
                        # The unrestricted wire can change away from the probe.
                        h |= bit ^ (0 if z == 7 and r == 0 else r ^ z)
                got = (g if x == 3 else 0) & (mask if not y else h if z == 7 else 0)
                if not y or z != 7:
                    assert got == (g if not y and x == 3 else 0)
                else:
                    final.append(got)
                    if x == 3 and r == 0 and e in (1, 2, 4):
                        assert got == ws[e.bit_length()-1] & payload
                        probes += 1
            seen.add(bytes(final))
        assert len(seen) == len(wires)**3
        total += len(seen)
    print(total, "distinct terminal blocks summed over payloads,", probes, "one-hot probes")


def parameters():
    for exponent in (4, 5, 6, 7, 8, 9, 10, 11):
        L = 1 << exponent
        k = L//16
        spare = 2*k+2
        for delta in range(1, 10*L+1):
            j = min(spare, (delta-4)//2)
            if j >= 1:
                assert 2*k+(2*j-1)+3+1+1+1 <= 2*k+1+delta
            if delta >= 2*k+2:
                assert j >= k-1
    for s in range(1, 36):
        for b in range(1, s+1):
            if 3*b*b >= 2*s:
                assert sum(comb(3*b*b, i) for i in range(s+1)) <= (s+1)*comb(3*b*b, s)
    print("Selector budgets, mismatch threshold and set count passed")


if __name__ == "__main__":
    enumeration()
    selectors()
    parameters()
