"""Finite checks on actual lists. Uses a pinned sibling serializer and adverse test."""
from functools import reduce
from hashlib import sha256
from itertools import combinations, product
from pathlib import Path
from random import Random
from runpy import run_path
from types import SimpleNamespace

parent = Path(__file__).resolve().parents[1] / "bit-length-space" / "printed.py"
assert sha256(parent.read_bytes()).hexdigest() == "f4f3e6cc68c36d5a0495ff9536ded76d353a1ffafbc9d3e307aa1e5904d067cf"
old = SimpleNamespace(**run_path(str(parent)))
AND, OR, XOR, CUT, NOT, NAND = 1, 7, 6, 2, 12, 14
bits = range(2)


def build(p, matrices):
    """p in {1,3}, k=1. Zero-based wire indices, ports ordered as printed."""
    t, stride = p + 2, 2*p + 2
    length = t * stride
    c, r, a, base = range(length, length + 4)
    gates = []

    # Before b is known use negative indices for gate results.
    def op(code, i, j):
        gates.append((code, i, j))
        return -len(gates)

    raw = list(range(length))
    gated = [op(AND, c, j) for j in raw]
    cr, ca = op(AND, c, r), op(AND, c, a)
    sides = [op(CUT, cr, a), op(AND, cr, a)]
    guards = [j for j in raw if j % stride < p]
    terms = [gated[j] for j in raw if j not in guards]
    terms += [op(AND, gated[j], gated[k]) for j, k in combinations(guards, 2)]
    d = reduce(lambda i, j: op(OR, i, j), terms)
    free = op(CUT, c, d)
    af = op(AND, r, free)
    ell = len(gates)
    tags = []

    def port(i):
        tag = base + len(tags)
        tags.append(tag)
        return op(XOR, i, op(AND, c, tag))

    def masked(code, i, j):
        return op(code, port(i), port(j))

    def join(code, seq):
        return reduce(lambda x, y: masked(code, x, y), seq)

    def match(xs, num):
        return join(AND, [x if num >> i & 1 else masked(CUT, c, x)
                          for i, x in enumerate(xs)])

    leaves = [[[] for _ in bits] for _ in range(p)]
    for j in range(t):
        block = gated[j*stride:(j+1)*stride]
        zero = masked(XOR, c, c)
        active = join(OR, block)
        guard = [match(block, 1 << h) for h in range(p)]
        rejects = []
        for y, z in product(range(1 << p), bits):
            side = [zero if mat >> (2*y + z) & 1 else c for mat in matrices]
            fails = masked(OR, masked(CUT, side[0], ca), masked(AND, side[1], ca))
            code = (1 + 2*y + (z << (p+1))) << p
            rejects.append(masked(AND, match(block, code), fails))
        counter = join(OR, rejects)
        other = masked(CUT, masked(CUT, active, join(OR, guard)), counter)
        for h, v in product(range(p), bits):
            ybit = block[p+1+h]
            diff = masked(CUT, c, ybit) if v else ybit
            leaves[h][v].append(join(OR, [guard[h], other, masked(AND, counter, diff)]))
    cols = [[join(OR, group) for group in pair] for pair in leaves]

    def sizes():
        return ell + 7 * (len(tags) // 2) + 7

    while (2*sizes()+2).bit_length() != (2*sizes()+2+p).bit_length():
        masked(AND, c, c)
    b, K = sizes(), len(tags)
    n = base + b
    h0 = base + K
    spad = [-j for j in range(1, len(gates)+1)]
    assert len(spad) == ell + 5*(K//2)
    sc, pc = op(NOT, c, c), op(XOR, r, free)
    hs = [op(AND, c, h0)] + [op(CUT, c, h0+j+1) for j in range(K)]
    us = [op(CUT, hs[j+1], tau) for j, tau in enumerate(tags)]
    js = [c]
    for f in range(h0+K+1, n):
        js.append(op(CUT, js[-1], f))
    ppad = hs + us + js[1:-1]
    ppad.insert(K, r)
    ls = [op(AND, control, hs[0]) for control in sides+[af]]
    spad += [js[-1]] + ls
    last = js[-1]
    for u in us:
        last = op(AND, last, u)
        spad.append(last)
    zs = [op(AND, last, l) for l in ls[:2]]
    q = op(NAND, last, ls[-1])
    spad += zs
    spad.insert(K, q)
    assert len(spad) == len(ppad) == b and len(gates) == 2*b+1

    def w(i):
        return n+1-i if i < 0 else i

    outputs = raw + [sc, r, a] + spad + raw + [pc, r, a] + ppad + [q]
    frame = old.Frame(n, [(k, w(i), w(j)) for k, i, j in gates], list(map(w, outputs)),
                      list(map(w, zs)), [list(map(w, pair)) for pair in cols], [])
    assert sorted(j for j in frame.outputs[:-1] if j > n+1) == list(range(n+2, n+2+len(gates)))
    return frame, SimpleNamespace(c=c, r=r, a=a, h0=h0, base=base, guards=guards,
                                  ls=list(map(w, ls)), K=K, stride=stride, sc=w(sc))

def execute(inputs, gates, ones):
    rows = list(inputs)
    for op, i, j in gates:
        x, y = rows[i], rows[j]
        if op == AND:
            value = x & y
        elif op == OR:
            value = x | y
        elif op == XOR:
            value = x ^ y
        elif op == CUT:
            value = x & ~y
        elif op == NAND:
            value = ones ^ (x & y)
        elif op == NOT:
            value = ones ^ x
        else:
            assert op == 4  # reversed CUT
            value = y & ~x
        rows.append(value)
    return rows


def reprint(frame, w):
    # L controls imply c, so replace H0 by h0. Reorder the first
    # independent gates, swap operands and implement NOT via NAND.
    n = frame.n
    count = w.c+2
    order = list(reversed(range(count))) + list(range(count, len(frame.gates)))
    label = list(range(n+2)) + [None] * len(order)
    gates = []
    for pos in order:
        op, i, j = frame.gates[pos]
        ref = n+2+pos
        if ref in w.ls:
            j = w.h0
        if ref == w.sc:
            op = NAND
        gates.append((4 if op == CUT else op, label[j], label[i]))
        label[ref] = n+1+len(gates)
    return old.Frame(n, gates, [label[i] for i in frame.outputs],
                     [label[i] for i in frame.select],
                     [[label[i] for i in pair] for pair in frame.columns], [])


def panels(p, n, w, wide):
    # Bit t of a wire's integer is its value on test word t.
    names = [(0, 0, 0, 0, 0)]
    target = 1 << w.K
    for c, r, a in product(bits, repeat=3):
        names.append((0, c, r, a, target))
    for a in bits:
        for block in range(p+2):
            codes = list(range(1, 1 << w.stride)) if p == 1 else (
                [1 << j for j in range(p)] +
                [(1 + 2*y + (z << (p+1))) << p for y, z in product(range(1 << p), bits)])
            for code in codes:
                names.append((code << (block*w.stride), 1, 1, a, target))
    if wide:
        names.extend((1 << i, 1, 1, 0, target) for i in range(w.c))
        names.extend(((1 << i) + (1 << j), 1, 1, 0, target)
                     for i, j in combinations(w.guards, 2))
    positions = {name: i for i, name in enumerate(dict.fromkeys(names))}
    seeds = len(positions)
    deviations = n - w.base if wide else 0
    random = 256 if wide else 0
    rng = Random(48)
    ones = (1 << (seeds + deviations + random)) - 1
    rows = [0] * n
    for (x, c, r, a, u), i in positions.items():
        value = x | (c << w.c) | (r << w.r) | (a << w.a) | (u << w.base)
        while value:
            j = (value & -value).bit_length()-1
            rows[j] |= 1 << i
            value &= value-1
    if wide:
        for j in (w.c, w.r, w.h0):
            rows[j] |= ((1 << deviations)-1) << seeds
        for j in range(w.base, n):
            rows[j] ^= 1 << (seeds+j-w.base)
        for j in range(n):
            rows[j] |= rng.getrandbits(random) << (seeds+deviations)
    return positions, rows + [0, ones], ones


def recompute(frame, w, inputs, values, ones):
    n = frame.n
    s, p, q = frame.outputs[:n], frame.outputs[n:2*n], frame.outputs[-1]

    def compose(first, last):
        rows = execute([values[j] for j in first] + [0, ones], frame.gates, ones)
        return reduce(int.__or__, [inputs[i] ^ rows[j] for i, j in enumerate(last)])

    fw, rev = compose(s, p), compose(p, s)
    assert all(values[j] & 1 == 0 for j in p)
    assert any(values[j] & 1 for j in s) and fw & 1
    assert values[q] == fw | (rev & reduce(int.__or__, inputs[:n]))
    bad = inputs[w.c] & inputs[w.r]
    for j in range(w.base, n):
        bad &= inputs[j] if j == w.h0 else ~inputs[j]
    seen = 0
    for j in range(w.c):
        if j in w.guards:
            bad &= ~(seen & inputs[j])
            seen |= inputs[j]
        else:
            bad &= ~inputs[j]
    assert bad == ones ^ values[q]


def check_coverage(p, i, w, pos, values, ones):
    # No gate roles or column labels are used in this necessity test.
    def locate(x, r):
        return pos[(x, 1, r, i, 1 << w.K)]

    center = locate(0, 1)
    changes = {mask ^ (ones if (mask >> center) & 1 else 0) for mask in values}
    witnesses = [locate(0, 0)] + [locate(1 << (j*w.stride+j), 1) for j in range(p)]
    groups = [{v for v in changes if (v >> j) & 1} for j in witnesses]
    assert all(groups) and all(s.isdisjoint(t) for s, t in combinations(groups, 2))
    goal = ones ^ (1 << center)
    return any(reduce(int.__or__, choices) == goal for choices in product(*groups))

def audit_pair(p, pair, wide):
    frame, w = build(p, pair)
    pos, inputs, ones = panels(p, frame.n, w, wide)
    vals = execute(inputs, frame.gates, ones)
    recompute(frame, w, inputs, vals, ones)
    other = reprint(frame, w)
    altered = execute(inputs, other.gates, ones)
    assert [vals[j] for j in frame.outputs] == [altered[j] for j in other.outputs]
    if wide:
        assert len(set(vals)) == len(vals)
        assert len(set(altered)) == len(altered)
    # The necessary coverage check needs only the single-block/control words.
    # Further probes are used to check gate distinction and the actual suffixes.
    small = (1 << len(pos)) - 1
    projected = [v & small for v in vals]
    assert set(projected) == {v & small for v in altered}
    results = []
    for i in bits:
        center = 1 << pos[(0, 1, 1, i, 1 << w.K)]
        positive = False
        for y in range(1 << p):
            good = (pair[i] >> (2*y)) & 3 == 3
            positive |= good
            for extra in bits:
                ext, ref = old.extension(frame, i, y, extra)
                actual = execute(vals, ext, ones)[ref]
                assert len(ext) == p+extra
                assert (actual == center) == (good or bool(extra))
                assert (actual & ~vals[frame.outputs[-1]]) == center
                new_ext, new_ref = old.extension(other, i, y, extra)
                assert execute(altered, new_ext, ones)[new_ref] == actual
        assert check_coverage(p, i, w, pos, projected, small) == positive
        results.append(positive)
    if wide:
        # Re-parse actual records using the parent's layout, with its masks
        # option disabled. All counts include one reference to verification.
        costs = []
        for f in [frame, other]:
            lengths = [old.roundtrip(f, *old.extension(f, 0, 0, extra)) for extra in bits]
            assert lengths[0] < lengths[1]
            costs.append(lengths)
        assert costs[0] == costs[1]
        n, g = frame.n, len(frame.gates)
        m = costs[0][0]
        assert length(n, g, p) == m
        assert [(u, v) for u in range(g, g+p+2) for v in range(p+2)
                if length(n, u, v) == m] == [(g, p)]
        assert length(n, g+p+1, 0) > m and length(n, g, p+1) > m
        print("p", p, "pair", pair, "width", n, "gates", g,
              "distinct wires", len(vals), "probes", ones.bit_length(),
              "bits", costs[0])
    return tuple(results)


def length(n, g, s):
    width = (n+g+s+1).bit_length()
    return sum(1+2*(i+1).bit_length() for i in (n, g, s)) + (
        (g+s)*(4+2*width) + (2*n+2)*width)


def main():
    if not __debug__:
        raise RuntimeError("assertions required")
    # The old equal-size distribution exercises both sides in both layouts.
    for p in [1, 2]:
        old.check_width(p)
    for p in [1, 3]:
        full = (1 << (2 << p))-1
        wide = [(0, 0), (full, 0), (0, full), (full, full), (full//3, full*2//3)]
        pairs = list(product(range(16), repeat=2)) if p == 1 else wide + [
            (3 << (2*y), full//3) for y in range(8)] + [
            (full//3, 3 << (2*y)) for y in range(8)]
        outcomes = [audit_pair(p, pair, pair in wide) for pair in pairs]
        print("p", p, "tests by orientation",
              {s: outcomes.count(s) for s in product(bits, repeat=2)})


if __name__ == "__main__":
    main()
