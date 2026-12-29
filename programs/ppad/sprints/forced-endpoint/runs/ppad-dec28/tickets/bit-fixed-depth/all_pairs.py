"""Exercise the same fixed gates on every source-valid pair of two-bit maps."""
from functools import reduce
from itertools import product
from operator import and_, or_

from wider import moves, Trace
from layout import description
from checks import Probe
from check_layout import row


def pairs():
    maps = list(product(range(4), repeat=4))
    for s in maps:
        if s[0]:
            for p in maps:
                if p[0] == p[s[0]] == 0:
                    yield s, p


def parameters(s, p):
    # Both name orders, but the selected row still implements the given map.
    rows = []
    for f in (s, p):
        for i in (1, 0):
            if f[1] >> i & 1:
                rows.append(row((1, 0), lambda b, a: f[2*a+b] >> i & 1))
            else:
                rows.append(row((0, 1), lambda a, b: f[2*a+b] >> i & 1))
    return description(2, 2, rows)


def plane(bs):
    return int(''.join('1' if b else '0' for b in bs), 2)


def evaluate(net, mask, inputs):
    vals = [0, mask]+inputs
    assert len(vals) == net.start
    for op, src in net.gates:
        vals.append(mask ^ vals[src[0]] if op == "not"
                    else reduce(and_ if op == "and" else or_, map(vals.__getitem__, src)))
    return vals


def all_pairs():
    cases = list(pairs())
    assert len(cases) == 3072
    mask = (1 << len(cases))-1
    data = list(map(plane, zip(*(parameters(s, p) for s, p in cases))))
    assert all(0 < data[6*i+j] < mask for i in range(1, 4) for j in (0, 1))
    h = Trace(2)
    q = h.length
    g = Probe(h.n+4*q+1)
    outputs = moves(g, h, list(range(h.first, g.start)),
                    [g.neg(g.neg(i)) for i in range(2, h.first)])
    tape = {}
    for x in range(4):
        inputs = [mask if x >> i & 1 else 0 for i in (1, 0)]
        tape[x] = evaluate(h, mask, data+inputs)[h.first:]

    def check(address, fwd, back):
        vals = evaluate(g, mask, data+address)
        for (flag, ids), (predicate, proposal) in zip(outputs, [fwd, back]):
            assert vals[flag] == predicate
            assert len(ids) == len(address) == len(proposal)
            assert all(vals[i] == ((new & predicate) | (old & (mask ^ predicate)))
                       for i, new, old in zip(ids, proposal, address))

    z, ones = [0]*q, [mask]*q
    for x in range(4):
        at = tape[x]+3*z+[mask]
        out = plane(s[x] != x and p[s[x]] == x for s, p in cases)
        inc = plane(p[x] != x and s[p[x]] == x for s, p in cases)
        first = plane(s[x] >> 1 for s, _ in cases)
        nxt = tape[x]+[first]+z[1:]+[mask]+(2*z)[1:]+[mask]
        prev = (inc, z+tape[x]+2*ones+[mask]) if x else (mask, tape[x]+z+ones+z+[0])
        check(at, (out, nxt), prev)
        bad = at[:]
        bad[q-1] ^= mask
        check(bad, (0, bad), (0, bad))
        for y in range(4):
            join = tape[x]+tape[y]+ones+z+[mask]
            valid = plane(x != y and s[x] == y and p[y] == x for s, p in cases)
            # Grow the counter and erase the last A bit, or shrink it and erase B.
            nxt = tape[x][:-1]+[0]+tape[y]+ones+[mask]+z[1:]+[mask]
            prev = tape[x]+tape[y][:-1]+[0]+ones[:-1]+[0]+z+[mask]
            check(join, (valid, nxt), (valid, prev))
    print(len(cases), "map pairs,", 4*len(cases), "bases and as many corruptions,",
          16*len(cases), "joins")


if __name__ == "__main__":
    all_pairs()
