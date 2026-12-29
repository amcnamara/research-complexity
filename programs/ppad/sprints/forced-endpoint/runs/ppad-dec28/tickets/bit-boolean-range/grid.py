"""Check the grid construction on synthetic lists.

The long-graph circuit is a literal list of two-input gates.  During the
check each wire is one Python integer, with one bit per test word.  We
check the slot re-evaluations on corresponding registers in parallel.
"""
from itertools import combinations, permutations, product

# Truth tables read at 2*a + b.
ZERO, NOT, AND, OR, XOR, COPY = 0, 3, 8, 14, 6, 12
OPS = {
    ZERO: lambda a, b, mask: 0,
    NOT: lambda a, b, mask: a ^ mask,
    AND: lambda a, b, mask: a & b,
    OR: lambda a, b, mask: a | b,
    XOR: lambda a, b, mask: a ^ b,
    COPY: lambda a, b, mask: a,
}


class Net:
    def __init__(self, width):
        self.width = width
        self.gates = []
        self.depth = [0]*width

    def wire(self, a, b, op):
        i = len(self.depth)
        assert 0 <= a < i and 0 <= b < i
        self.gates.append((a, b, op))
        self.depth.append(1+max(self.depth[a], self.depth[b]))
        return i

    def trace(self, inputs, mask=1):
        out = list(inputs)
        assert len(out) == self.width
        for i, j, op in self.gates:
            out.append(OPS[op](out[i], out[j], mask))
        return out


def code(r, cell):
    a, b = divmod(cell, r)
    words = []
    for v, n in ((a, 3*r), (b, r)):
        words.extend(int(i == v) for i in range(n))
        words.extend(int(i >= v) for i in range(n))
    return words + [int(a >= 2*r)]


def swap_net(r, pairs):
    """The involution. Each directed hit is used in only two grouped ORs."""
    net = Net(8*r+1)
    add = net.wire
    zero = add(0, 0, ZERO)
    flags = []
    row = [zero]*(3*r)
    col = [zero]*r
    for a, b in pairs:
        for u, v in ((a, b), (b, a)):
            hit = add(u//r, 6*r + u % r, AND)
            flags.append(hit)
            row[v//r] = add(row[v//r], hit, OR)
            col[v % r] = add(col[v % r], hit, OR)
    some = zero
    for h in flags:
        some = add(some, h, OR)
    keep = add(some, some, NOT)
    pins = []
    for offset, group in ((0, row), (6*r, col)):
        prefix = []
        acc = zero
        for i, hit in enumerate(group):
            bit = add(hit, add(offset+i, keep, AND), OR)
            pins.append(bit)
            acc = add(acc, bit, OR)
            prefix.append(acc)
        pins.extend(prefix)
    pins.append(add(pins[5*r-1], pins[5*r-1], NOT))
    while len(net.gates) < 24*r:
        add(0, 0, ZERO)
    assert len(net.gates) == 24*r
    return net, pins


def local_circuit(r, pairs):
    """One step each way, root test and separate failure bits of the diagram."""
    lookup, pins = swap_net(r, pairs)
    q, D = lookup.width, len(lookup.gates)
    w = 5+D+q+2*(q+D)
    net = Net(w)
    add = net.wire
    neg = lambda a: add(a, a, NOT)
    both = lambda a, b: add(a, b, AND)
    either = lambda a, b: add(a, b, OR)
    diff = lambda a, b: add(a, b, XOR)
    root = [1, 0, 0, 0, 0] + [0]*D + code(r, 0) + [0]*(2*(q+D))
    raw = [add(i, i, NOT if b else COPY) for i, b in enumerate(root)]
    H, L, M, N, R = tags = raw[:5]
    clk = raw[5:5+D]
    hub = raw[5+D:5+D+q]
    left = raw[5+D+q:5+2*D+2*q]
    right = raw[-(q+D):]
    zero = add(H, H, ZERO)
    one = neg(zero)
    Z = both(H, both(hub[0], hub[6*r]))
    bad = []
    seen = zero
    for bit in tags:
        bad.append(both(seen, bit))
        seen = either(seen, bit)
    bad.append(neg(seen))
    bad += [both(a, neg(b)) for a, b in zip(clk[1:], clk)]
    bad.append(both(H, clk[0]))

    def code_checks(word, enable):
        for start, length in ((0, 3*r), (6*r, r)):
            prev = zero
            for i in range(start, start+length):
                x, acc = word[i], word[i+length]
                bad.append(both(enable, both(x, prev)))
                bad.append(both(enable, diff(acc, either(prev, x))))
                prev = acc
            bad.append(both(enable, neg(prev)))
        bad.append(both(enable, diff(word[8*r], neg(word[5*r-1]))))

    def tests(word, active, full, skip):
        code_checks(word, active)
        bad.extend(both(neg(active), x) for x in word)
        for z in skip:
            bad.append(both(active, both(word[z//r], word[6*r+z % r])))
        for i, (a, b, op) in enumerate(lookup.gates):
            value = add(word[a], word[b], op)
            enabled = both(active, either(full, clk[i]))
            bad.append(diff(word[q+i], both(enabled, value)))

    code_checks(hub, H)
    bad.extend(both(neg(H), x) for x in hub)
    tests(left, either(L, either(M, N)), M, [b for _, b in pairs])
    tests(right, either(R, either(M, N)), N, [a for a, _ in pairs])
    for i, pin in enumerate(pins):
        bad.append(both(M, diff(right[i], left[pin])))
        bad.append(both(N, diff(left[i], right[pin])))

    # Each tag branch makes a fixed contribution. Selected addresses
    # occur only in non-hub fields. The clocks have a single layer shift.
    blank = [zero]*(D+q)
    clear = [zero]*D
    up, down = [one]+clk[:-1], clk[1:]+[zero]
    forward, backward = [], []

    def move(dst, enabled, tag, clock, a, b, h=None):
        raw_out = [one if i == tag else zero for i in range(5)]
        raw_out += clock + (h if h is not None else [zero]*q) + a + b
        assert len(raw_out) == w
        dst.append([both(enabled, x) for x in raw_out])

    def stage(word, clock):
        return word[:q] + [both(c, add(word[i], word[j], op))
                            for c, (i, j, op) in zip(clock, lookup.gates, strict=True)]

    def start(word):
        return [word[i] for i in pins]+clear

    move(forward, H, 1, clear, hub+clear, blank)
    move(backward, H, 4, clear, blank, hub+clear)
    move(forward, both(L, neg(clk[-1])), 1, up, stage(left, up), blank)
    move(forward, both(L, clk[-1]), 2, clear, left, start(left))
    move(backward, both(L, clk[0]), 1, down, stage(left, down), blank)
    move(backward, both(L, neg(clk[0])), 0, clear, blank, blank, left[:q])
    move(forward, both(M, neg(clk[-1])), 2, up, left, stage(right, up))
    move(forward, both(M, clk[-1]), 3, clk, left, right)
    move(backward, both(M, clk[0]), 2, down, left, stage(right, down))
    move(backward, both(M, neg(clk[0])), 1, [one]*D, left, blank)
    move(forward, both(N, clk[0]), 3, down, stage(left, down), right)
    move(forward, both(N, neg(clk[0])), 4, [one]*D, blank, right)
    move(backward, both(N, neg(clk[-1])), 3, up, stage(left, up), right)
    move(backward, both(N, clk[-1]), 2, clk, left, right)
    move(forward, both(R, clk[0]), 4, down, blank, stage(right, down))
    move(forward, both(R, neg(clk[0])), 0, clear, blank, blank, right[:q])
    move(backward, both(R, neg(clk[-1])), 4, up, blank, stage(right, up))
    move(backward, both(R, clk[-1]), 3, clear, start(right), right)

    def combine(rows):
        result = []
        for col, mask in zip(zip(*rows, strict=True), root, strict=True):
            layer = list(col)
            while len(layer) > 1:
                if len(layer) % 2:
                    layer.append(zero)
                layer = [either(i, j) for i, j in zip(layer[::2], layer[1::2])]
            result.append(neg(layer[0]) if mask else layer[0])
        return result

    return net, combine(forward), combine(backward), Z, bad, root, lookup, pins


def expected(r, pairs, root, lookup, pins):
    """Reference paths. All missing ports are left unspecified."""
    D, q = len(lookup.gates), lookup.width
    words, edges = [], []
    perm = {a: b for a, b in pairs} | {b: a for a, b in pairs}
    stop = {b for _, b in pairs}
    blank, clear = [0]*(q+D), [0]*q
    cells = range(3*r*r)
    trace = [lookup.trace(code(r, x)) for x in cells]
    for x in cells:
        assert [trace[x][i] for i in pins] == code(r, perm.get(x, x))
    for x in cells:
        words.append([1, 0, 0, 0, 0]+[0]*D+code(r, x)+blank+blank)
    for x in cells:
        if x in stop:
            continue
        y = perm.get(x, x)
        prev = x
        for tag in (1, 2, 3, 4):
            for j in (range(D+1) if tag <= 2 else range(D, -1, -1)):
                clk = [int(i < j) for i in range(D)]
                a_len = [0, q+j, q+D, q+j, 0][tag]
                b_len = [0, 0, q+j, q+D, q+j][tag]
                a = trace[x][:a_len]+blank[a_len:]
                b = trace[y][:b_len]+blank[b_len:]
                edges.append((prev, len(words)))
                prev = len(words)
                words.append([int(i == tag) for i in range(5)]+clk+clear+a+b)
        edges.append((prev, y))
    assert len({bytes(w) for w in words}) == len(words)
    return [bytes(x ^ y for x, y in zip(w, root, strict=True)) for w in words], edges


def columns(words, rows):
    # Pack one bit per row for each wire.
    batch = [words[i] for i in rows]
    return [int.from_bytes(bytes(bits), "little") for bits in zip(*batch, strict=True)]


def check_one(r, pairs, old):
    net, f, g, z, bad, root, lookup, pins = local_circuit(r, pairs)
    words, edges = expected(r, pairs, root, lookup, pins)
    assert len(set(u for u, _ in edges)) == len(set(v for _, v in edges)) == len(edges)
    src, dst = set(u for u, _ in edges), set(v for _, v in edges)
    assert set(range(len(words))) - src == {b for _, b in pairs}
    assert set(range(len(words))) - dst == {a for a, _ in pairs}
    assert max(net.depth) <= 16
    origin = net.trace(words[0])
    cells = 3*r*r
    hmask = int.from_bytes(b"\1"*cells, "little")
    hubs = net.trace(columns(words, range(cells)), hmask)
    names = [a ^ (hmask if b else 0) for a, b in zip(hubs, origin, strict=True)]
    record = (names, net.depth, z, bad)
    if old is not None:
        assert record == old, "a shifted hub name or its position depends on the pairing"
    assert names[5+len(lookup.gates)+8*r] == int.from_bytes(
        bytes(int(i >= 2*r*r) for i in range(cells)), "little")

    # Test each missing-port guard on the full bank, both live and inactive.
    def exclusions(data, active, selected, mask=hmask):
        out = 0
        for v in selected:
            if v == 0:
                out |= active & (data[z] ^ mask)
            else:
                i = 5+len(lookup.gates)+v//r
                j = 5+len(lookup.gates)+6*r+v % r
                out |= (data[i] ^ (mask if root[i] else 0)) & (
                    data[j] ^ (mask if root[j] else 0))
        return out

    for selected in zip(*pairs):
        assert exclusions(names, hmask, selected) == int.from_bytes(
            bytes(int(i in selected) for i in range(cells)), "little")
        assert exclusions([0]*len(names), 0, selected) == 0

    # Check the proposed neighbours even at the two kinds of missing port.
    for pins, skip in ((f, {b for _, b in pairs}), (g, {a for a, _ in pairs})):
        proposal = net.trace([hubs[i] for i in pins], hmask)
        faults = 0
        for i in bad:
            faults |= proposal[i]
        assert faults == int.from_bytes(bytes(int(i in skip) for i in range(cells)), "little")

    def check_edges(batch):
        mask = int.from_bytes(b"\1"*len(batch), "little")
        x, y = (columns(words, inds) for inds in zip(*batch))
        left, right = net.trace(x, mask), net.trace(y, mask)
        assert not any(W[i] for W in (left, right) for i in bad)
        assert [left[i] for i in f] == y
        assert [right[i] for i in g] == x
        assert left[z] == int.from_bytes(bytes(int(i == 0) for i, _ in batch), "little")
        assert right[z] == 0

        # Both sides of every intended crossing. Every gate at a retained
        # level has the same two old parents, so check once per gate.
        for W, selected in ((left, [b for _, b in pairs]), (right, [a for a, _ in pairs])):
            J = [v ^ (mask if b else 0) for v, b in zip(W, origin, strict=True)]
            assert exclusions(J, mask, selected, mask) == 0
            for a, (i, j, op) in enumerate(net.gates, net.width):
                assert net.depth[a] > max(net.depth[i], net.depth[j])
                p = J[i] ^ (mask if origin[i] else 0)
                q = J[j] ^ (mask if origin[j] else 0)
                assert OPS[op](p, q, mask) ^ (mask if origin[a] else 0) == J[a]
    for start in range(0, len(edges), 2048):
        check_edges(edges[start:start+2048])
    return record, len(edges)


def activities(depth):
    """Project both updates to activities and marker after the guard tests.

    Enumerate the blank and every one-hot state with either possible V
    marker. At T[-1] both readings of the root flag must be considered.
    The data check is separate, so the flag here is an independent input.
    """
    blocks = 2*depth+6
    U, V, T, E = 0, 1, 2, blocks-1

    def states():
        for i in range(-1, blocks):
            for z in range(1+(i == V)):
                bits = tuple(int(i == j) for j in range(blocks))
                yield i, (bits, z)

    def forward(state):
        a, _ = state
        return (0, a[U] | a[E]) + a[V:E], a[U]

    def backward(state, shifted):
        a, z = state
        return ((a[U] | z,) + a[T:] + (a[V] & (1-z),),
                a[T] & (1-shifted))

    count = 0
    for i, x in states():
        for j, y in states():
            for shifted in range(1+(j == T)):
                mutual = forward(x) == y and backward(y, shifted) == x
                allowed = ((i == j == -1) or (i == U and j == V and y[1] == 1)
                           or (i == V and j == T and x[1] == 1-shifted)
                           or (T <= i < E and j == i+1)
                           or (i == E and j == V and y[1] == 0))
                assert mutual == allowed
                count += 1
        if i == U:
            assert backward(x, 0) == x
    return count


def checks():
    # Truth-table and guard controls, including arbitrary three-bit states.
    for op, fun in OPS.items():
        for a, b in product(range(2), repeat=2):
            assert fun(a, b, 1) == (op >> (2*a+b)) & 1

    def guard(e, data):
        a, b, c = data
        return e, a & (1-c), b
    for e, e2, a, b, c in product(range(2), repeat=5):
        u = a, b, c
        assert (guard(e2, guard(e, u)) == u) == (e == e2 == a == b == c == 0)
    print("32 guard cases,", sum(activities(d) for d in range(17)), "activity cases")

    r, count, steps, old = 2, 0, 0, None
    for k in range(1, r+1):
        for A in combinations(range(1, r*r), k-1):
            for B in permutations(range(r*r, 3*r*r), k):
                pairs = list(zip((0,)+A, B, strict=True))
                pairs += [pairs[0]]*(r-k)
                old, length = check_one(r, pairs, old)
                count += 1
                steps += length
    print(f"r={r}, {count} lists with pairings, {steps} diagram edges, "
          f"{len(old[0])} trace bits, depth {max(old[1])}")
    for r in (3, 4, 5):
        old = None
        for k in (1, r):
            many = [(i, r*r+i*r) for i in range(k)]
            many += [many[0]]*(r-k)
            old, length = check_one(r, many, old)
        print(f"r={r}, root alone and common-column checks passed, "
              f"{len(old[0])} trace bits, depth {max(old[1])}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    checks()
