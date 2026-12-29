"""Joint replay for occupancy.md, adapted from bit-blind-padding/slots.py
at 098bfedf2764c27977cc3dcb255f67dc614680d4.  Changes are the interval
fields, guard, source mask, mutual-edge reconstruction and expected list.
"""
from itertools import product, combinations

ZERO = lambda a, b: 0
COPY = lambda a, b: a
AND = lambda a, b: a & b
ANDNOT = lambda a, b: a & (1-b)
OR = lambda a, b: a | b
XOR = lambda a, b: a ^ b


def bits(x, r):
    return tuple(map(int, f"{x:0{r}b}"))


def circuit(r, fixtures):
    """Binary gates for the interface. Only t is external (number -1)."""
    gates, depth, shift = {}, [0]*r, [0]*r

    def gate(a, b, op):
        i = len(depth)
        za = shift[a]
        zb = shift[b] if b >= 0 else 0
        z = op(za, zb)
        shift.append(z)
        depth.append(1 + max(depth[a], depth[b] if b >= 0 else 0))
        gates[i] = a, b, lambda x, y: op(x ^ za, y ^ zb) ^ z
        return i

    phase = gate(0, 1, OR)
    if r == 3:
        phase = gate(phase, 2, OR)
    load = gate(phase, -1, AND)

    def fixed(word):
        if r == 2:
            return gate(0, 1, lambda a, b: word[2*a+b])
        u = gate(1, 2, lambda a, b: word[2*a+b])
        v = gate(1, 2, lambda a, b: word[4+2*a+b])
        return gate(gate(u, 0, ANDNOT), gate(v, 0, AND), OR)

    def row(spec, x):
        edges, bad = spec
        # Invalid labels can advertise both ports of a loop.
        f = dict(edges + [(i, i) for i in bad])
        g = {y: z for z, y in f.items()}
        y, z = f.get(x, 0), g.get(x, 0)
        return (*bits(y, r), *bits(z, r), int(x in f), int(x in g),
                int(x in bad), (x ^ y) >> (r-1), (x ^ z) >> (r-1))

    assert row(fixtures[0], 0) == row(fixtures[1], 0)
    out = []
    for i in range(2*r + 5):
        a, b = [fixed([row(spec, x)[i] for x in range(1 << r)]) for spec in fixtures]
        out.append(gate(a, gate(load, gate(a, b, XOR), AND), XOR))
    return gates, depth, shift, phase, out


def experiment(r, fixtures):
    gates, dep, sh, phase, out = circuit(r, fixtures)
    f, g = out[:r], out[r:2*r]
    o, i, bad, up, down = out[-5:]
    d = max(dep)
    assert sh[o] == 1 and sh[i] == sh[up] == sh[down] == sh[bad] == 0
    # The labels C and U are whole slots. l, m follow the forward path.
    left = [("L", j) for j in range(-1, d+1)]
    right = [("M", j) for j in reversed(range(-1, d+1))]
    path = ["C", *left, *right, "C"]
    slots = ["U", *path[:-1]]
    S, P = [], []

    def alloc():
        z = len(S)
        S.append(None)
        P.append(None)
        return z

    colour, t, zero, pad, marker = [alloc() for _ in range(5)]
    act = {s: alloc() for s in slots}
    U, C = act["U"], act["C"]
    rail = {s: alloc() for s in left+right}
    # Register k in slot s, side 0 or 1. C has only side 0.
    reg = {}
    for s in path[:-1]:
        for side in (0, 1):
            cut = (d if side == 0 else -1) if s == "C" else (
                d if side == int(s in right) else s[1])
            reg[s, side] = {j: alloc() for j, level in enumerate(dep) if level <= cut}

    def put(dest, v, a, b=None, op=COPY):
        if b is None:
            b = pad if a == zero else zero
        assert dest[v] is None and a != b
        dest[v] = (a, b, tuple(op(x, y) for x,y in product(range(2), repeat=2)))

    for dest in S, P:
        for v in zero, pad:
            put(dest, v, zero, pad, ZERO)
    put(S, t, zero, pad, ZERO)  # row 00 filled upon printing
    put(P, t, t, marker, ANDNOT)
    put(S, U, zero, pad, ZERO)
    put(P, U, U, marker, OR)
    put(S, C, U, act[right[-1]], OR)
    put(P, C, act[left[0]])
    put(S, marker, U)
    put(P, marker, act[left[0]], reg[left[0], 0][phase], ANDNOT)
    put(S, colour, colour, reg[left[-1], 0][up], XOR)
    put(P, colour, colour, reg[right[0], 1][down], XOR)

    def transfer(dest, sender, receiver):
        if receiver != "C":
            main = int(receiver in right)
            if sender != "C":
                put(dest, act[receiver], act[sender])
                put(dest, rail[receiver], act[sender], reg[sender, main][0], ANDNOT)
            else:
                flag = i if main else o
                put(dest, act[receiver], C, reg["C", 0][flag],
                    lambda a,b: a & (b ^ sh[flag]))
                # I(O)=0 is essential on the backward step from C(O).
                use = reg["C", 0][i] if main else C
                put(dest, rail[receiver], use, reg["C", 0][0], ANDNOT)
        for side in (0, 1):
            source_side = 0 if sender == "C" else (int(sender in right)
                                                   if receiver == "C" else side)
            old = reg[sender, source_side]
            for k, z in reg[receiver, side].items():
                if k >= r:
                    a, b, fn = gates[k]
                    put(dest, z, old[a], old[b] if b >= 0 else t, fn)
                elif receiver == "C" or sender == "C" or side == int(sender in right):
                    put(dest, z, old[k])
                else:
                    pin = (f if side else g)[k]
                    full = reg[sender, 1-side]
                    put(dest, z, act[sender], full[pin],
                        lambda a,b: a & (b ^ sh[pin]))

    for a, b in zip(path, path[1:]):
        transfer(S, a, b)
        transfer(P, b, a)

    checks = []

    def forbid(a, b, fn):
        checks.append((a, b, fn))
        z, u, v = alloc(), alloc(), alloc()
        for dest in S, P:
            put(dest, z, a, b, fn)
            put(dest, u, z, v, ANDNOT)
            put(dest, v, u)

    for a, b in combinations(act.values(), 2):
        forbid(a, b, AND)
    forbid(marker, C, ANDNOT)
    forbid(U, colour, AND)
    for (s, k), fields in reg.items():
        for z in fields.values():
            forbid(z, act[s], ANDNOT)
    for s in path[:-1]:
        full = reg[s, int(s in right)]
        forbid(full[bad], zero, COPY)
        if s != "C":
            flag = i if s in right else o
            forbid(act[s], full[flag], lambda a,b: a & (1-b ^ sh[flag]))
            forbid(rail[s], act[s], ANDNOT)
            forbid(full[0], colour, ANDNOT)
            forbid(rail[s], colour, AND)

    # Require at least one active location, while preserving P(U)=U.
    ordinary = path[:-1]
    T = len(ordinary)
    cover = [[alloc() for _ in range(T)] for _ in range(T)]
    mask = {U}
    for distance, layer in enumerate(cover):
        for start, bit in enumerate(layer):
            at_root = int(start + distance >= T-1)
            if at_root:
                mask.add(bit)
            if distance == 0:
                loc = act[ordinary[start-1]]
                if start == 0:
                    put(S, bit, loc, U, OR)
                else:
                    put(S, bit, loc)
            else:
                put(S, bit, cover[0][start-1], cover[distance-1][start], OR)
            put(P, bit, layer[(start+1) % T], U, OR if at_root else ANDNOT)
    forbid(cover[-1][0], zero, lambda x, y: 1-x)
    # Conjugate all source ones and serialize every two-name record.
    n = len(S)
    width = (n-1).bit_length()

    def print_tables(parameter):
        image = []
        for dest in S, P:
            for z, (a, b, table) in enumerate(dest):
                if dest is S and z == t:
                    table = (parameter, 0, 0, 0)
                image.extend(bits(a, width) + bits(b, width))
                for u, v in product(range(2), repeat=2):
                    image.append(table[2*(u ^ (a in mask)) + (v ^ (b in mask))] ^ (z in mask))
        return bytes(image)

    codes = [print_tables(t0) for t0 in (0, 1)]
    assert sum(a != b for a,b in zip(*codes)) == 1
    assert len(codes[0]) == 2*n*(2*width+4)
    for param, ((edges, invalid), code) in enumerate(zip(fixtures, codes)):
        def number(word):
            return int("".join(map(str, word)), 2)

        def parse(start):
            records = []
            for z in range(start, start+n):
                j = z*(2*width+4)
                a = number(code[j:j+width])
                b = number(code[j+width:j+2*width])
                assert a < n and b < n and a != b
                records.append((a, b, code[j+2*width:j+2*width+4]))
            return records

        fw, bw = parse(0), parse(n)

        def at(row, x):
            a, b, table = row
            return table[2*x[a]+x[b]]

        def apply(rows, x):
            return bytes(table[2*x[a]+x[b]] for a, b, table in rows)

        def blank(s):
            x = bytearray(n)
            if s is not None:
                x[act[s]] = 1
            for z in mask:
                x[z] ^= 1
            return x

        root = bytes(n)
        assert apply(bw, root) == root != apply(fw, root)
        assert apply(bw, apply(fw, root)) == root

        # Enumerate possible active slots using only activity and marker rules.
        # Dummies and guard triples must vanish. On the remaining coordinates,
        # enumerate free primaries and force every gate from the opposite word.
        actual = set()
        tried = 0
        for src, dst in product(slots + [None], repeat=2):
            if (src, dst) not in [("U", "C"), (None, None), *zip(path, path[1:])]:
                continue
            prim = [(k, z) for k, s in enumerate((src, dst)) for side in (0, 1)
                    for j, z in reg.get((s, side), {}).items() if j < r]
            work = sorted((dep[j], k, z) for k, s in enumerate((src, dst)) for side in (0, 1)
                          for j, z in reg.get((s, side), {}).items() if j >= r)
            # Inactive C leaves the marker zero. For an active C try both bits.
            if src == "C":
                prim.append((0, marker))
            if dst == "C":
                prim.append((1, marker))
            # Reconstruct each level from the actual rows, including when
            # both locations are empty. The clock is independent of data.
            base = (blank(src), blank(dst))
            for layer in cover:
                for z in layer:
                    base[1][z] = at(fw[z], base[0])
                for z in layer:
                    base[0][z] = at(bw[z], base[1])
            for values in product(range(2), repeat=len(prim)):
                tried += 1
                pair = tuple(v.copy() for v in base)
                x, y = pair
                for (k, z), value in zip(prim, values):
                    pair[k][z] = value
                y[t] = at(fw[t], x)
                x[t] = at(bw[t], y)
                for _, k, z in work:
                    pair[k][z] = at((bw, fw)[k][z], pair[1-k])
                if src in rail:
                    x[rail[src]] = at(bw[rail[src]], y)
                if dst in rail:
                    y[rail[dst]] = at(fw[rail[dst]], x)
                if any(y[z] != at(fw[z], x) or x[z] != at(bw[z], y)
                       for _, z in [*prim, (0, marker)]):
                    continue
                for cx, cy in product(range(2), repeat=2):
                    x[colour], y[colour] = cx, cy
                    if apply(fw, x) == y and apply(bw, y) == x:
                        actual.add((bytes(x), bytes(y)))

        # Independent intended list with single-trace evaluation at each label.
        def word(s, a, b=None):
            v = blank(s)
            v[t] = param
            v[marker] = int(s == "C" and a == 0)
            for side, index in enumerate((a, b)):
                fields = reg[s, side]
                if not fields:
                    continue
                trace = list(bits(index, r))
                for u, j, fn in gates.values():
                    trace.append(fn(trace[u], trace[j] if j >= 0 else param))
                for j, pos in fields.items():
                    v[pos] = trace[j]
            v[colour] = (b if s in right else a) >> (r-1)
            if s in rail:
                v[rail[s]] = 1-v[colour]
            position = ordinary.index(s)
            for distance, layer in enumerate(cover):
                for start, bit in enumerate(layer):
                    v[bit] ^= int((position - start) % T <= distance)
            return bytes(v)

        expected = {(root, word("C", 0))}
        for a, b in edges:
            assert a not in invalid and b not in invalid
            seq = [word("C", a), *(word(s, a, b) for s in left+right), word("C", b)]
            expected.update(zip(seq, seq[1:]))
        assert actual == expected, (len(actual-expected), len(expected-actual))
        crossings = [(x,y) for x,y in actual if x[0] != y[0]]
        assert len({x for e in crossings for x in e}) == 2*len(crossings)
        assert sum(x[0] for x,y in crossings) == sum(a >= 2**(r-1) > b for a,b in edges)
        assert sum(y[0] for x,y in crossings) == sum(a < 2**(r-1) <= b for a,b in edges)
        print(r, param, "width", n, "depth", d, "assignments", tried,
              "edges", len(actual), "crossings", len(crossings), "complete edge list OK")


if __name__ == "__main__":
    # The first two interfaces differ at one printed position. A bad label
    # advertises two ports, but every trace referring to it must fail.
    experiment(2, [([(0, 1)], [3]), ([(0, 1), (1, 2)], [3])])
    experiment(3, [([(0, 1), (2, 3), (3, 4), (4, 5), (5, 2), (6, 6)], [7]),
                   ([(0, 1), (1, 4), (4, 2), (5, 6)], [7])])
