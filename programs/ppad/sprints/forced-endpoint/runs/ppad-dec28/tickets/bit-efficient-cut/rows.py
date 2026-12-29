"""Exercise the two-name slot construction on explicit small macro graphs.

Integer names are zero-based internally. The test checks the two-name rows,
not serialization. It does not enumerate the exponentially large output cube.
"""
from collections import defaultdict
from itertools import combinations, product


def bit(x, k):
    return (x >> k) & 1


def table(args, f):
    if len(args) == 2 and args[0] == args[1]:
        return table(args[:1], lambda x: f(x, x))
    assert len(set(args)) == len(args) <= 2
    return tuple(args), tuple(f(*(bit(i, j) for j in range(len(args))))
                              for i in range(1 << len(args)))


def apply(row, x):
    names, values = row
    index = sum(bit(x, k) << i for i, k in enumerate(names))
    return values[index]


def weighted(names, values):
    return sum(v << k for k, v in zip(names, values, strict=True))


class Map:
    def __init__(self, rows):
        self.rows = rows
        self.deps = defaultdict(set)
        for i, row in enumerate(rows):
            for name in row[0]:
                self.deps[name].add(i)

    def __call__(self, x):
        return sum(apply(r, x) << i for i, r in enumerate(self.rows))

    def update(self, base, x, changed):
        affected = set()
        for j in changed:
            affected.update(self.deps[j])
        actual = {k for k in affected if apply(self.rows[k], x) != bit(base, k)}
        return base ^ sum(1 << i for i in actual), actual


def check(c, choices):
    # On the low two bits F is 00, 01, 11, 10 in displayed bit order
    # if c=1, or the reverse cycle if c=0. An untouched high bit
    # provides a separate cycle. Cut only the edge into 000.
    F = []
    for x in range(8):
        a, b, z = (bit(x, k) for k in range(3))
        F.append((b ^ (1-c)) + 2*(a ^ c) + 4*z)
    G = [F.index(x) for x in range(8)]
    assert bit(G[0], 0) == c
    trace, level, mask = [None]*3, [0]*3, [0]*3

    def gate(parents, fn):
        at_zero = fn(*(mask[j] for j in parents))
        trace.append(table(parents, lambda *b: at_zero ^ fn(*(
            u ^ mask[k] for u, k in zip(b, parents, strict=True)))))
        level.append(1 + max(level[j] for j in parents))
        mask.append(at_zero)
        return len(trace)-1

    copy = lambda a: a
    both = lambda a, b: a & b
    either = lambda a, b: a | b
    f = [gate([1], lambda x: x ^ (1-c)), gate([0], lambda x: x ^ c), 2]
    g = [gate([1], lambda x: x ^ c), gate([0], lambda x: x ^ (1-c)), 2]
    p = gate([gate([0, 1], either), 2], either)
    d = gate([gate(f[:2], either), 2], either)
    pulses = []
    for w in (3, G[0]):
        low = gate([0, 1], lambda x, y: int(x + 2*y == w))
        pulses.append(gate([gate([low, 2], lambda u, z: u & (1-z))], copy))
    pin = gate([0], lambda x: c & x)
    D = max(level)
    R = 2*D + 5

    def Z(x):
        for i in range(3, len(trace)):
            x |= apply(trace[i], x) << i
        return x

    m = 0

    def allocate():
        nonlocal m
        m += 1
        return m-1

    def piece(limit):
        return {i: allocate() for i, k in enumerate(level) if k <= limit}

    C = piece(D)
    tag = allocate()
    U, A = allocate(), allocate()
    L = [(allocate(), piece(D), piece(j)) for j in range(-1, D+1)]
    M = [(allocate(), piece(j), piece(D)) for j in range(-1, D+1)]
    S, P = {}, {}
    forbid = []
    active = [U, A]+[slot[0] for slot in L+M]
    for i, j in combinations(active, 2):
        forbid.append(table([i, j], both))
    for u, a, b in [(A, C, {0: tag})]+L+M:
        for k in list(a.values())+list(b.values()):
            forbid.append(table([u, k], lambda h, w: (1-h) & w))
    for slots, side, flag in ((L, 1, d), (M, 2, p)):
        for slot in slots:
            forbid.append(table([slot[0], slot[side][flag]],
                                lambda h, w: h & (1-(w ^ mask[flag]))))
    for event in forbid:
        y, u, v = allocate(), allocate(), allocate()
        for rules in (S, P):
            rules[y] = event
            rules[u] = table([y, v], lambda a, b: a & (1-b))
            rules[v] = table([u], copy)

    def recompute(rules, dest, src, supply=None):
        for k, output in dest.items():
            if k >= 3:
                names, values = trace[k]
                rules[output] = tuple(src[j] for j in names), values
            elif supply is None:
                rules[output] = table([src[k]], copy)
            else:
                h, full, proposal = supply
                j = proposal[k]
                rules[output] = table([h, full[j]], lambda u, x: u & (x ^ mask[j]))

    S[U] = table([], lambda: 0)
    S[A] = table([U, M[0][0]], either)
    S[tag] = table([U], copy)
    P[U] = table([U, tag], either)
    P[A] = table([L[0][0]], copy)
    P[tag] = table([L[0][0], L[0][1][p]], lambda u, x: u & (1-x))
    recompute(S, C, M[0][2])
    recompute(P, C, L[0][1])
    for rules, first, full, flag in ((S, L[0], 1, d), (P, M[0], 2, p)):
        for a, b in [(first[0], A)]+[(k, C[j]) for j, k in first[full].items()]:
            rules[a] = table([b, C[flag]], lambda w, v: w & (v ^ mask[flag]))
    for slots, side, proposal in ((L, 1, f), (M, 2, g)):
        for rules in (S, P):
            order = slots if (rules is S) == (slots is L) else slots[::-1]
            for x, y in zip(order, order[1:]):
                rules[y[0]] = table([x[0]], copy)
                recompute(rules, y[side], x[side])
                recompute(rules, y[3-side], x[3-side], (x[0], x[side], proposal))
    for rules, x, y, side, proposal in ((S, L[-1], M[-1], 1, f),
                                        (P, M[-1], L[-1], 2, g)):
        rules[y[0]] = table([x[0]], copy)
        recompute(rules, y[side], x[side])
        recompute(rules, y[3-side], x[3-side], (x[0], x[side], proposal))
    copies = {allocate(): C[pulses[j]] for j in choices}

    def translate(rules):
        for i, j in copies.items():
            rules[i] = rules[j]
        assert set(rules) == set(range(m))
        rows = []
        for k in range(m):
            names, values = rules[k]
            toggle = (1 << names.index(U)) if U in names else 0
            rows.append((names, tuple(values[i ^ toggle] ^ int(k == U)
                                      for i in range(len(values)))))
        return Map(rows)

    S, P = translate(S), translate(P)
    assert S.rows[C[pin]][1] == (0, c)
    assert P(0) == 0

    def state(word):
        return (word ^ (1 << U)) | weighted(copies, (bit(word, k) for k in copies.values()))

    def store(slot, x):
        return weighted(slot.values(), (bit(Z(x), k) for k in slot))

    def principal(x):
        return state((1 << A) | store(C, x) | (int(x == 0) << tag))

    assert principal(G[0]) & 1 == c
    inactive = state(0)
    edges = [(0, principal(0)), (inactive, inactive)]
    for x in range(8):
        if F[x] == 0:
            continue
        sub = [principal(x)]
        for h, a, b in L+M[::-1]:
            sub.append(state((1 << h) | store(a, x) | store(b, F[x])))
        sub.append(principal(F[x]))
        assert len(sub)-1 == R
        edges.extend(zip(sub, sub[1:]))
    succ, pred = dict(edges), {y: x for x, y in edges}
    assert len(pred) == len(succ) == len(edges)
    assert succ.keys()-pred.keys() == {0}
    assert pred.keys()-succ.keys() == {principal(G[0])}
    nodes = succ.keys() | pred.keys()
    for x in nodes:
        for fwd, rev, expected in ((S, P, succ), (P, S, pred)):
            y = fwd(x)
            back = rev(y)
            assert (back == x) == (x in expected)
            assert y == expected.get(x, y)
            for k in range(m):
                changed = x ^ (1 << k)
                z, delta = fwd.update(y, changed, [k])
                rt, _ = rev.update(back, z, delta)
                assert (rt == changed) == (changed in expected)
                assert z == expected.get(changed, z)
    return m, len(edges), 2*m*len(nodes)


if __name__ == "__main__":
    cases = [check(c, a) for c, a in product(range(2), product(range(2), repeat=2))]
    print("cases", len(cases), "widths", sorted({x[0] for x in cases}),
          "edges", sum(x[1] for x in cases), "one-bit tests", sum(x[2] for x in cases))
