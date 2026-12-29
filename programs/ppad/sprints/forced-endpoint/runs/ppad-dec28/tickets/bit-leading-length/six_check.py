"""Assemble and evaluate a small ordered source from the six-edge proof."""
from itertools import product
from random import Random


def truth(fn):
    return tuple(int(fn(x, y)) for x, y in product(range(2), repeat=2))


AND = truth(lambda x, y: x & y)
OR = truth(lambda x, y: x | y)
PASS = truth(lambda x, y: x)
XOR = truth(lambda x, y: x ^ y)
SAME = truth(lambda x, y: x == y)
IMPLIES = truth(lambda x, y: x <= y)
MASK = truth(lambda x, y: x & (1-y))
ROLE = (1, 0, 2, 1, 1, 2, 2, 2)
PATH = {
    (1, 1, 1): (0, 3, 5, 6, 7, 1, 4),
    (0, 1, 1): (0, 3, 5, 6, 7, 1, 2),
    (1, 0, 1): (0, 4, 3, 5, 6, 7, 1),
    (1, 1, 0): (0, 3, 5, 7, 1, 4, 2),
}


def bits(x, n):
    return tuple((x >> i) & 1 for i in reversed(range(n)))


def outputs(x, flag):
    a, b, c = flag, flag, flag  # only the appropriate flag is used at x
    f = [3 if b else 4, 4 if a else 2, 0, 5, 2 if b else 3,
         6 if c else 7, 7, 1]
    g = [0, 7, 1 if c else 4, 0 if b else 4, 1 if b else 0, 3, 5, 6 if c else 5]
    return bits(f[x], 3) + bits(g[x], 3)


def fixture():
    t, s = 4, 2048
    block, mid = 192*t, 256*t
    gates = [None]*3

    def wire(x, y, tab):
        n = len(gates)
        assert 0 <= x < n and 0 <= y < n and n < s
        gates.append((x, y, tab))
        return n

    def pad(stop):
        assert len(gates) <= stop
        while len(gates) < stop:
            wire(0, 0, (0,)*4)

    def mux(z, x, y):
        return wire(wire(x, z, MASK), wire(y, z, AND), OR)

    def decode(inputs, values):
        if not inputs:
            return t+int(values[0])
        half = len(values)//2
        return mux(inputs[0], decode(inputs[1:], values[:half]),
                   decode(inputs[1:], values[half:]))

    pad(t)
    zero = wire(0, 0, (0,)*4)
    one = wire(0, 0, (1,)*4)
    wire(1, 2, (1,)*4)
    pad(2*t)
    pool = [wire(zero, zero, PASS) for _ in range(6*t)]
    high, low = [decode((0, 1, 2), [bits(r, 2)[j] for r in ROLE]) for j in range(2)]
    forms = [[decode((0, 1, 2), [outputs(x, h)[j] for x in range(8)])
              for h in (0, 1)] for j in range(6)]
    pad(block-5*t)
    preps = []
    for i in range(t):
        a, b, c = pool[3*i:3*i+3]
        ab = mux(low, a, b)
        preps.append((wire(ab, high, MASK), wire(c, high, AND)))
    table = [wire(x, y, OR) for x, y in preps]
    assert table == list(range(block, block+t))
    pad(mid)
    ordinary = [wire(block, block, XOR) for _ in range(s-17*t-mid)]
    selectors = []
    for i in range(t):
        selectors.append(wire(ordinary[i], one, PASS) if i % 2 else
                         wire(one, ordinary[i], truth(lambda x, y: y)))
    pad(s-16*t)
    flag = one
    for i in range(t):
        h, l, d = pool[3*t+3*i:3*t+3*i+3]
        match = wire(wire(h, high, SAME), wire(l, low, SAME), AND)
        test = wire(selectors[i], d, SAME)
        flag = wire(flag, wire(match, test, IMPLIES), AND)
    vals = [mux(flag, x, y) for x, y in forms]
    pad(s-6)
    for v in vals:
        wire(v, zero, PASS)
    assert len(gates) == s
    assert all(x < n and y < n for n, (x, y, _) in enumerate(gates[3:], 3))

    def instantiate(data, addr, other, roles, wanted):
        controls = [b for cell in data for b in cell]
        for i, r in enumerate(roles):
            controls.extend((*bits(r, 2), wanted[i] ^ data[other[i]][r]))
        assert len(controls) == 6*t
        for j, control in enumerate(controls):
            gates[pool[j]] = (t + (control << (j % 2)), zero, PASS)
        for i in range(t):
            a, b = block+addr[i], block+other[i]
            gates[ordinary[i]] = (a, b, XOR) if i % 2 else (b, a, XOR)
        return gates

    return instantiate


def proposals(gates, x):
    result = list(bits(x, 3))
    for i, j, tab in gates[3:]:
        result.append(tab[2*result[i]+result[j]])
    f, g = result[-6:-3], result[-3:]
    return 4*f[0]+2*f[1]+f[2], 4*g[0]+2*g[1]+g[2]


def replay():
    instantiate = fixture()
    rng = Random(23)
    tests = paths = 0
    seen = set()
    for _ in range(48):
        data = [bits(rng.randrange(8), 3) for _ in range(4)]
        addr, other = [[rng.randrange(4) for _ in range(4)] for _ in range(2)]
        roles = [0, 1, 2, rng.randrange(3)]
        rng.shuffle(roles)
        for wanted in product((0, 1), repeat=4):
            gates = instantiate(data, addr, other, roles, wanted)
            fg = [proposals(gates, x) for x in range(8)]
            flags = tuple(all(data[addr[j]][r] == wanted[j]
                              for j in range(4) if roles[j] == r) for r in range(3))
            assert fg[0][0] and fg[0][1] == 0 and fg[fg[0][0]][1] == 0
            for x, (f, g) in enumerate(fg):
                assert bits(f, 3)+bits(g, 3) == outputs(x, flags[ROLE[x]])
            seen.add(flags)
            tests += 1
            if flags in PATH:
                seq = PATH[flags]
                assert len(set(seq)) == 7 and seq[0] == 0
                edges = {(x, f) for x, (f, _) in enumerate(fg) if fg[f][1] == x}
                assert edges == set(zip(seq, seq[1:]))
                assert (seq[-1] >= 4) == all(flags)
                paths += 1
    assert len(seen) == 8
    print(tests, "ordered arrays,", paths, "single-role or correct arrays")


if __name__ == "__main__":
    replay()
