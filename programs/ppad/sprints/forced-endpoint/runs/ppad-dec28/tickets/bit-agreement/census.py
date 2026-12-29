"""Check the two-input tables of two.md on four fixed synthetic interfaces.

A Python integer is a column of bits, one bit per assignment, so we can
compare entire sets of reciprocal edges.  The three-bit calculation lets us
restrict the census to one active block (or blank) and zero guard registers.
No search oracle, graph traversal, or third-party package is used.
"""
from collections import defaultdict
from itertools import product


def guard(bad, word):
    a, u, v = word
    return bad, a & (1 - v), u


def check_guard():
    zero = (0, 0, 0)
    for bits in product(range(2), repeat=8):
        b, c, x, y = bits[0], bits[1], bits[2:5], bits[5:]
        assert (guard(b, x) == y and guard(c, y) == x) == (b == c == 0 and x == y == zero)


# A truth table is a 4-bit integer indexed by 2*x + y.
def read(q, x, y):
    return q >> (2 * x + y) & 1


def shift(q, a, b, c):
    return sum((read(q, x ^ a, y ^ b) ^ c) << (2 * x + y)
               for x, y in product((0, 1), repeat=2))


def columns(rule, values, ones):
    i, j, q = rule
    x, y = values[i], values[j]
    if x == y == 0:
        return ones if q & 1 else 0
    # The tables produced below are constant, projections, Boolean gates
    # or those gates with complemented inputs and/or output.
    z = 0
    for k in range(4):
        if q & (1 << k):
            z |= (x if k & 2 else x ^ ones) & (y if k & 1 else y ^ ones)
    return z


def interface(case):
    # Three input wires h,m,l in big-endian order.  The colour is h.
    # Integer masks refer to the table order 00,01,10,11 (low bit first).
    gates = []
    depth = [0, 0, 0]

    def gate(i, j, q):
        gates.append((i, j, q))
        depth.append(1 + max(depth[i], depth[j]))
        return len(depth) - 1

    h, m, l = range(3)
    if case == "red":
        # 000 -> 100, 110 -> 111.  Missing ports have arbitrary outputs.
        one, zero = gate(h, h, 15), gate(h, h, 0)
        f, g = [one, m, m], [m, m, zero]
        out = gate(gate(h, m, 9), l, 4)
        inc = gate(h, gate(m, l, 9), 8)
        origin = gate(out, h, 4)
        fail = []
        edges = [(0, 4), (6, 7)]
    else:
        flip = gate(l, l, 3)
        f = g = [h, m, flip]
        both_zero = gate(h, m, 1)
        origin = gate(both_zero, l, 4)
        if case == "blue":
            out, inc = gate(h, l, 1), gate(h, l, 2)
            fail = [h]  # also exercise an invalid full trace
            edges = [(0, 1), (2, 3)]
        elif case == "mixed":
            out, inc = flip, l
            fail = [m]
            edges = [(0, 1), (4, 5)]
        else:
            assert case == "cycle"
            out = gate(h, l, 13)  # h or not l
            inc = gate(h, l, 14)
            fail = [m]
            edges = [(0, 1), (4, 5), (5, 4)]

    def trace(u):
        w = [u >> i & 1 for i in (2, 1, 0)]
        for i, j, q in gates:
            w.append(read(q, w[i], w[j]))
        return w

    # Check the test interface independently against its explicit diagram.
    for u in range(8):
        t = trace(u)
        if any(t[k] for k in fail):
            assert all(u not in e for e in edges)
            continue
        assert t[origin] == (u == 0)
        for pin, outputs, index in [(out, f, 0), (inc, g, 1)]:
            other = [e[1 - index] for e in edges if e[index] == u]
            value = sum(t[k] << (2 - j) for j, k in enumerate(outputs))
            assert other == ([value] if t[pin] else [])
    return gates, depth, f, g, out, inc, origin, fail, edges, trace


def census(case):
    gates, depth, f, g, out, inc, origin, fail, edges, trace = interface(case)
    d = max(depth)
    mask = trace(0)
    shifted = {k: (i, j, shift(q, mask[i], mask[j], mask[k]))
               for k, (i, j, q) in enumerate(gates, start=3)}
    # Coordinate names are (block, register, wire).
    home, start = "B", "U"
    t = {j: f"T{j}" for j in range(-1, d + 1)}
    e = {j: f"E{j}" for j in range(-1, d + 1)}
    path = [home, *t.values(), *reversed(e.values()), home]
    blocks = [start] + path[:-1]
    a = {s: (s, "active", 0) for s in blocks}
    z = (home, "marker", 0)
    full = {s: ("R" if s.startswith("E") else "L") for s in path}
    data = defaultdict(list)
    data[home].append(z)
    cap = {(home, "L"): d}
    for j in t:
        cap[t[j], "L"], cap[t[j], "R"] = d, j
        cap[e[j], "L"], cap[e[j], "R"] = j, d
    for (s, side), limit in cap.items():
        data[s].extend((s, side, i) for i, layer in enumerate(depth) if layer <= limit)
    names = list(a.values()) + [key for s in blocks for key in data[s]]

    def wire(s, k):
        return s, full[s], k

    def copy(key):
        return key, key, 12

    forward = {a[v]: copy(a[u]) for u, v in zip(path, path[1:])}
    backward = {a[u]: copy(a[v]) for u, v in zip(path, path[1:])}
    forward[a[start]] = (a[start], a[start], 0)
    forward[a[home]] = (a[start], a[e[-1]], 14)
    forward[z] = copy(a[start])
    forward[a[t[-1]]] = (a[home], wire(home, out), 4)
    backward[a[start]] = (a[start], z, 14)
    backward[z] = (a[t[-1]], wire(t[-1], origin), 4)
    backward[a[e[-1]]] = (a[home], wire(home, inc), 8)

    def connect(rules, u, v):
        for key in data[v]:
            if key == z:
                continue
            _, side, k = key
            old = full[u] if home in (u, v) else side
            if k >= 3:
                i, j, q = shifted[k]
                rules[key] = (u, old, i), (u, old, j), q
            elif old == full[u]:
                rules[key] = copy((u, old, k))
            else:
                # Also covers the middle, where the two sides exchange roles.
                pin = (f if old == "R" else g)[k]
                rules[key] = a[u], wire(u, pin), (4 if mask[pin] else 8)

    for x, y in zip(path, path[1:]):
        connect(forward, x, y)
        connect(backward, y, x)
    assert set(forward) == set(backward) == set(names)
    bad = [(a[s], a[r], 8) for j, s in enumerate(blocks) for r in blocks[:j]]
    bad += [(key, a[s], 4) for s in blocks for key in data[s]]
    bad += [(a[s], wire(s, k), 8) for s in path[:-1] for k in fail]
    bad += [(a[s], wire(s, out), 8) for s in t.values()]
    bad += [(a[s], wire(s, inc), 4) for s in e.values()]
    bad += [(z, wire(home, origin), 8)]

    # Build expected edges independently of the update and failure rules.
    expected = defaultdict(list)

    def word(s, left=0, right=0):
        bits = {a[s]}
        for key in data[s]:
            _, side, i = key
            u = left if side == "L" else right
            if (left == 0 if key == z else trace(u)[i] ^ mask[i]):
                bits.add(key)
        return bits

    expected[None].append((set(), set()))  # blank loop before conjugation
    expected[start].append((word(start), word(home, 0)))
    for u, v in edges:
        states = [word(home, u), *(word(s, u, v) for s in path[1:-1]), word(home, v)]
        for block, x, y in zip(path, states, states[1:]):
            expected[block].append((x, y))

    # A mutation of one writer on the red instance must create a blue
    # endpoint. Check membership of these concrete words without relying
    # on the expected diagram. Inactive columns remain zero.
    if case == "red":
        broken = forward.copy()
        broken[wire(t[0], origin)] = copy(a[t[-1]])

        def apply(rules, bits):
            return {k for k, (i, j, q) in rules.items()
                    if read(q, i in bits, j in bits)}

        def legal(bits):
            return not any(read(q, i in bits, j in bits) for i, j, q in bad)

        x = word(t[-1], 0, 4)
        y = word(t[0], 0, 4) ^ {wire(t[0], origin)}
        assert legal(x) and legal(y)
        assert apply(broken, x) == y and apply(backward, y) == x
        assert apply(backward, apply(broken, y)) != y
        assert wire(home, 0) not in y and y != word(start)
        print("mutated red writer produced a blue non-hub sink")

    assignments = 0
    for s in [None, *blocks]:
        # Enumerate *all* data assignments, including inconsistent values.
        count = 1 << len(data[s])
        assignments += count
        ones = (1 << count) - 1
        x = dict.fromkeys(names, 0)
        if s is not None:
            x[a[s]] = ones
        for i, key in enumerate(data[s]):
            stride = 1 << i
            x[key] = (ones // ((1 << stride) + 1)) << stride
        y = {key: columns(rule, x, ones) for key, rule in forward.items()}
        reject = 0
        for rule in bad:
            reject |= columns(rule, x, ones) | columns(rule, y, ones)
        for key, rule in backward.items():
            reject |= x[key] ^ columns(rule, y, ones)
        actual = ones ^ reject
        for before, after in expected[s]:
            idx = sum(1 << i for i, key in enumerate(data[s]) if key in before)
            assert actual >> idx & 1, (case, s, "missing edge")
            assert {key for key in names if y[key] >> idx & 1} == after
            actual ^= 1 << idx
        assert not actual, (case, s, "extra edge", actual.bit_count())

    print(case, "width", len(names) + 3 * len(bad), "assignments", assignments,
          "mutual edges", sum(map(len, expected.values())))


if __name__ == "__main__":
    check_guard()
    for name in ("blue", "red", "mixed", "cycle"):
        census(name)
