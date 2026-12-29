"""Finite controls for access.md. Only constructs and tests synthetic paths."""
from itertools import product

BITS = (0, 1)


def value(gate, data):
    if isinstance(gate, int):
        return gate
    return sum(data[p] for p in gate) % 2


def evaluate(gates):
    data = []
    for gate in gates:
        data.append(value(gate, data))
    return data


def place(g, last=()):
    # Internal indices are zero based. Only the last layer occupies the reserved names.
    assigned = {g - 1: 0, **dict(last)}
    free = iter(sorted(set(range(3*g)) - set(assigned.values())))
    d = [assigned[i] if i in assigned else next(free) for i in range(g)]
    c = [next(free) for _ in range(g)]
    z = list(free)
    assert sorted(d+c+z) == list(range(3*g))
    return d, c, z


def row(inputs, rule):
    names = sorted(set(inputs))
    assert len(names) <= 6
    full = [int(rule(dict(zip(names, x)))) for x in product(BITS, repeat=len(names))]
    essential = [v for i, v in enumerate(names)
                 if any(a != full[j ^ (1 << (len(names)-1-i))] for j, a in enumerate(full))]
    table = []
    for x in product(BITS, repeat=len(essential)):
        values = dict.fromkeys(names, 0)
        values.update(zip(essential, x))
        table.append(int(rule(values)))
    return essential, table


def print_maps(gates, positions, pad=0):
    d, c, z = positions
    m = 3*len(gates)+pad
    w = (m-1).bit_length()
    S, P = [[([], [0]) for _ in range(m)] for _ in BITS]
    for i, gate in enumerate(gates):
        parents = [] if isinstance(gate, int) else [d[j] for j in gate]
        prev = c[i-1:i] if i else []
        after = c[i+1:i+2]

        def before(a):
            return a[c[i-1]] if prev else 1

        def test(a):
            return sum(a[p] for p in parents) % 2 if parents else gate

        S[c[i]] = row(prev, before)
        P[c[i]] = row(after, lambda a: a[c[i+1]] if after else 0)
        P[d[i]] = row(after+[d[i]], lambda a: a[c[i+1]]*a[d[i]] if after else 0)
        P[z[i]] = row([z[i]], lambda a: a[z[i]])
        inputs = parents + prev + [c[i], d[i]]
        S[d[i]] = row(inputs, lambda a: a[d[i]] if a[c[i]] else before(a)*test(a))
        S[z[i]] = row(inputs+[z[i]], lambda a: a[c[i]] and not a[z[i]] and
                      (not before(a) or a[d[i]] != test(a)))
    binary = f"{m:b}"
    bits = ["1"*len(binary)+"0"+binary]
    for names, table in S+P:
        fields = "".join(f"{name:0{w}b}" for name in names)
        bits.append(f"{len(names):03b}"+fields.ljust(6*w, "0")+"".join(map(str, table)).ljust(64, "0"))
    bits = "".join(bits)
    assert len(bits) == 2*len(binary)+1+2*m*(67+6*w)
    return bits


def parse(bits):
    ell = bits.index("0")
    m = int(bits[ell+1:2*ell+1], 2)
    w = (m-1).bit_length()
    rows = []
    for offset in range(2*ell+1, len(bits), 67+6*w):
        arity = int(bits[offset:offset+3], 2)
        start = offset+3
        names = [int(bits[j:j+w], 2) for j in range(start, start+w*arity, w)]
        assert arity <= 6 and names == sorted(set(names)) and all(x < m for x in names)
        pos = start+6*w
        rows.append((names, tuple(map(int, bits[pos:pos+(1 << arity)]))))
    assert len(rows) == 2*m
    return rows[:m], rows[m:]


def apply(rows, vertex):
    output = []
    for names, table in rows:
        idx = 0
        for v in names:
            idx = 2*idx+vertex[v]
        output.append(table[idx])
    return tuple(output)


def check_path(gates, positions, pad=0, exhaustive=False):
    binary = print_maps(gates, positions, pad)
    S, P = parse(binary)
    d, c, z = positions
    y = evaluate(gates)
    state = [0]*len(S)
    vertices = [tuple(state)]
    for i, bit in enumerate(y):
        state[d[i]], state[c[i]] = bit, 1
        vertices.append(tuple(state))
    assert apply(P, vertices[0]) == vertices[0]
    assert vertices[-1][0] == y[-1]
    for v, u in zip(vertices, vertices[1:]):
        assert apply(S, v) == u and apply(P, u) == v
    assert apply(P, apply(S, vertices[-1])) != vertices[-1]
    if exhaustive:
        edges = {(v, u) for v in product(BITS, repeat=len(S))
                 if apply(P, u := apply(S, v)) == v}
        assert edges == set(zip(vertices, vertices[1:]))
    return binary, S


def parity(x):
    return x.bit_count() % 2


def sample(h, choices, interleaved):
    # Fix the copies once, varying only the two names at each pair.
    n = 1 << h
    gates = [0, 1]
    zero, one = 0, 1
    for j in range(1, h-1):
        start = len(gates)
        gates.extend([(zero,), (one,)]*(1 << j))
        zero, one = start, start+1
    group = [parity(x % n) if interleaved else x//n for x in range(2*n)]
    offsets = sorted(range(2*n), key=lambda x: group[x])
    first = len(gates)
    by_offset = {x: first+i for i, x in enumerate(offsets)}
    for x in offsets:
        bit = (x//n)*parity(x % n) if interleaved else int(x == n+1)
        gates.append((one if bit else zero,))
    pairs = list(range(len(gates), len(gates)+len(choices)))
    for u in choices:
        a, b = (u, u+n) if interleaved else (u*n, u*n+1)
        gates.append((by_offset[a], by_offset[b]))
    acc = pairs[0]
    for p in pairs[1:]:
        gates.append((acc, p))
        acc = len(gates)-1
    assert len(gates) == 3*n+2*len(choices)-3
    layout = place(len(gates), [(by_offset[x], 2*n+x) for x in offsets])
    d, c, z = layout
    code, S = check_path(gates, layout, pad=2)
    expected = [parity(x) if interleaved else x for x in choices]
    assert evaluate(gates)[-1] == sum(expected) % 2
    seen = [0]*len(choices)
    for j in range(h):
        mask = [0]*len(S)
        for v in c:
            mask[v] = 1
        for k in range(n):
            mask[d[first+n+k]] = (k >> j) & 1
        response = apply(S, mask)
        for k, p in enumerate(pairs):
            seen[k] |= response[z[p]] ^ mask[d[p]]
    assert seen == expected
    return code


def check_layouts(h, r, interleaved):
    width = h if interleaved else 1
    codes = []
    for x in range(1 << (r*width)):
        choices = [(x >> (k*width)) % (1 << width) for k in range(r)]
        codes.append(sample(h, choices, interleaved))
    # On the lower-bound subcube every printed bit is constant or one free bit.
    columns = {tuple(int(b) for b in col) for col in zip(*codes)}
    free = {tuple((x >> j) & 1 for x in range(len(codes))) for j in range(r*width)}
    assert columns - {(b,)*len(codes) for b in BITS} == free
    return len(codes)


def main():
    vertices = 0
    for a, b in product(BITS, repeat=2):
        gates = [a, b, (0, 1), (2,)]
        check_path(gates, place(4), exhaustive=True)
        vertices += 1 << 12
    # All one-round signatures at h=2, and all two-round ones at h=3, per group.
    histories = 0
    for h in (2, 3):
        n = 1 << h
        for signatures in product(range(n//2), repeat=n):
            assert max(signatures.count(x) for x in set(signatures)) >= 2
            histories += 1
    instances = sum(check_layouts(h, r, mode)
                    for h, r in [(2, 1), (2, 2), (3, 2), (4, 2)] for mode in BITS)
    print(f"{vertices} small vertices, {histories} signature arrays, {instances} printed paths")


if __name__ == "__main__":
    main()
